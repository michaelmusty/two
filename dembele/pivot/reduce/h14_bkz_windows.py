"""Block reduction (BKZ) of a lattice basis of large dimension by local windows.

Input: an LLL-reduced basis, the rows of an integer matrix A (fplll's text format).  For a window of consecutive basis
vectors, the lattice they span, projected orthogonally to the earlier vectors, has the lower triangular basis
mu[i][j] * |b*_j|, taken from a Gram-Schmidt computation of the whole basis in multiprecision.  This small lattice is
BKZ-reduced in floating point (fplll), and the unimodular transformation found is applied to those vectors of the
big basis.  The windows of a tiling are independent of each other; tilings alternate between offset 0 and offset w/2.
The whole basis is size-reduced (multiprecision) when the entries have grown by 24 bits, and LLL-reduced at the end.
All operations on A are exact integer row operations, and U accumulates them:  (current basis) = U * (input basis).

The state [A, U] is written after every sweep (FILE.ckA, FILE.ckU; U also as FILE.U.gp for PARI/GP) and read back at
the start if present.  A few random rows of U * (input basis) = (current basis) are checked exactly after every sweep.
The windows of a tiling are reduced in JOBS processes.
FLOAT is fplll's floating-point type for the local blocks: d (double) or ld (long double, for wide windows).
Usage: sage -python -B h14_bkz_windows.py FILE BETA WINDOW SWEEPS [PRECISION=260] [JOBS=1] [FLOAT=d]
"""
import multiprocessing, os, random, sys, time
from math import log2, sqrt
from fpylll import IntegerMatrix, GSO, LLL, BKZ, FPLLL
from fpylll.algorithms.bkz2 import BKZReduction as BKZ2

def profile(A, prec):
    FPLLL.set_precision(prec)
    M = GSO.Mat(A, float_type="mpfr")
    M.update_gso()
    return M

def stats(A, prec, label, t0):
    n = A.nrows
    M = profile(A, prec)
    lr = [0.5 * log2(M.get_r(i, i)) for i in range(n)]
    lv = sum(lr) / n
    norms = sorted(0.5 * log2(sum(int(x) ** 2 for x in A[i])) for i in range(n))
    mx = (n - 1) / 2.0
    slope = sum((i - mx) * (lr[i] - lv) for i in range(n)) / sum((i - mx) ** 2 for i in range(n))
    print("%s: log2|b*_1| = %.3f, log2 det^(1/n) = %.3f, root Hermite factor %.5f, slope %.5f bits per index; shortest basis vectors (log2): %s; %d s"
          % (label, lr[0], lv, 2 ** ((lr[0] - lv) / n), slope, " ".join("%.2f" % x for x in norms[:6]), time.time() - t0), flush=True)

def local_block(M, a, w):
    """integer basis of the projected lattice of the window [a, a+w), scaled so that the smallest |b*| is about 2^30"""
    r = [M.get_r(a + i, a + i) for i in range(w)]
    sc = 2.0 ** 30 / sqrt(min(r))
    C = IntegerMatrix(w, w)
    for i in range(w):
        for j in range(i):
            C[i, j] = int(round(M.get_mu(a + i, a + j) * sqrt(r[j]) * sc))
        C[i, i] = int(round(sqrt(r[i]) * sc))
    return [[int(C[i, j]) for j in range(w)] for i in range(w)]

def reduce_block(args):
    """BKZ of one local block (given as a list of rows); returns the transformation as a list of rows"""
    rows, beta, loops, ft = args
    w = len(rows)
    C = IntegerMatrix.from_matrix(rows)
    Uw = IntegerMatrix.identity(w)
    Mw = GSO.Mat(C, U=Uw, float_type=ft)
    Mw.update_gso()
    LLL.Reduction(Mw, delta=0.99, eta=0.501)()
    if w > 2:
        par = BKZ.Param(block_size=min(beta, w), strategies=BKZ.DEFAULT_STRATEGY, flags=BKZ.AUTO_ABORT | BKZ.MAX_LOOPS, max_loops=loops)
        BKZ2(Mw)(par)
    return [[int(Uw[i, j]) for j in range(w)] for i in range(w)]

def tiling(n, w, off):
    """windows [a, b) covering [off, n): width w, the last one between w/2 and 3w/2"""
    cuts = list(range(off, n, w))
    if len(cuts) > 1 and n - cuts[-1] < w // 2:
        cuts.pop()
    cuts.append(n)
    return [(cuts[i], cuts[i + 1]) for i in range(len(cuts) - 1)]

def check(A0, A, U, rows=6):
    """U * A0 = A on a few random rows (exact)"""
    n = A.nrows
    for i in random.sample(range(n), rows):
        u = [int(U[i, k]) for k in range(n)]
        nz = [k for k in range(n) if u[k]]
        for j in range(n):
            if sum(u[k] * int(A0[k, j]) for k in nz) != int(A[i, j]):
                raise RuntimeError("bookkeeping: U * (input basis) differs from the current basis")

def maxbits(A):
    return max(int(x).bit_length() for i in range(A.nrows) for x in A[i])

def write_atomic(path, M):
    with open(path + ".tmp", "w") as fh:
        fh.write(str(M))
    os.replace(path + ".tmp", path)

def run(path, beta, w, sweeps, prec, loops, jobs, ft="d"):
    t0 = time.time()
    pool = multiprocessing.Pool(jobs) if jobs > 1 else None
    if os.path.exists(path + ".ckA") and os.path.exists(path + ".ckU"):
        A = IntegerMatrix.from_file(path + ".ckA"); U = IntegerMatrix.from_file(path + ".ckU")
        print("resuming from the saved state", flush=True)
    else:
        A = IntegerMatrix.from_file(path); U = IntegerMatrix.identity(A.nrows)
    n = A.nrows
    A0 = IntegerMatrix.from_file(path)
    check(A0, A, U)
    stats(A, prec, "start", t0)
    bits0 = maxbits(A)
    for s in range(sweeps):
        tm = [0.0, 0.0, 0.0]
        for off in (0, w // 2):
            t1 = time.time()
            M = profile(A, prec)
            wins = tiling(n, w, off)
            blocks = [(local_block(M, a, b - a), beta, loops, ft) for a, b in wins]
            del M
            t2 = time.time()
            trans = pool.map(reduce_block, blocks, 1) if pool else [reduce_block(x) for x in blocks]
            t3 = time.time()
            for (a, b), rows in zip(wins, trans):
                Uw = IntegerMatrix.from_matrix(rows)
                A.apply_transform(Uw, a)
                U.apply_transform(Uw, a)
            tm[0] += t2 - t1; tm[1] += t3 - t2
            # Size reduction over the whole basis (row operations are applied to U as well; LLL.reduction(A, U)
            # would reset U).  The local transformations leave the vectors unreduced against the vectors before
            # their window.  That does not matter for the next windows, and this pass is only needed to keep the
            # numbers small; a full LLL pass (several times more expensive) is made at the end of the run only.
            last = (s == sweeps - 1 and off != 0)
            if last or maxbits(A) > bits0 + 24:
                t4 = time.time()
                FPLLL.set_precision(prec)
                M = GSO.Mat(A, U=U, float_type="mpfr")
                M.update_gso()
                L = LLL.Reduction(M, delta=0.99, eta=0.501)
                if last:
                    L()
                else:
                    L.size_reduction(0, n)
                del L, M
                bits0 = min(bits0, maxbits(A))
                tm[2] += time.time() - t4
        check(A0, A, U)
        write_atomic(path + ".ckU", U); write_atomic(path + ".ckA", A)
        with open(path + ".U.gp.tmp", "w") as fh:          # the same U for PARI/GP (h14b_import.gp)
            fh.write("BKZU = [" + ";".join(",".join(str(U[i, j]) for j in range(n)) for i in range(n)) + "];\n")
        os.replace(path + ".U.gp.tmp", path + ".U.gp")
        stats(A, prec, "sweep %d (block size %d, window %d; Gram-Schmidt %d s, windows %d s, size reduction %d s; entries up to %d bits)" % (s + 1, beta, w, tm[0], tm[1], tm[2], maxbits(A)), t0)

if __name__ == "__main__":
    run(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]) if len(sys.argv) > 5 else 260, 8,
        int(sys.argv[6]) if len(sys.argv) > 6 else 1, sys.argv[7] if len(sys.argv) > 7 else "d")
