"""Review check 9: independent determination of Frobenius trace classes from the cubic pairing P of group-d196.md.
For a prime p = 1 mod 3 split in Q(sqrt2), a root r of 2 and a cube root of unity w mod p, with B invertible mod p:
  * build P(X,Y) = G(X)^t T G(Y) mod p from the proof input (my own parser and my own construction of G),
  * on the longest Frobenius cycle x_j = x_0^(p^j) of roots of f compute the colours
        R_j = P(x_0,x_j) P(x_1,x_{j+1}) / (P(x_0,x_{j+1}) P(x_1,x_j)),  2 <= j <= n-2   (all must be cube roots of 1),
  * in PGL_2(F_256) compute, for every trace t of an element g of the same order n, the colours
        chi(cr(y_0, y_1; y_j, y_{j+1})),  y_j = g^j y_0,  chi(z) = z^85,
    and list the t whose colour sequence equals the observed one (for either identification of the cube roots of unity).
The matching t are compared with the minimal polynomials of the Hecke eigenvalues in frobenius_order_scan_raw.txt.
Usage: sage -python -B r13_traces.py p1,p2,..."""
import struct, sys, os, hashlib, re, json, time
from sage.all import GF, PolynomialRing, matrix, vector, ZZ, Integer

N = 257
here = os.path.dirname(os.path.abspath(__file__))
raw = open(os.path.join(here, '../results/theta_d196/cache/input.bin'), 'rb').read()
pos = 0
def nxt():
    global pos
    (k,) = struct.unpack_from('<i', raw, pos); pos += 4
    v = int.from_bytes(raw[pos:pos + abs(k)], 'little'); pos += abs(k)
    return -v if k < 0 else v
tri = N * (N + 1) // 2
fz = [(nxt(), nxt()) for _ in range(N + 1)]
Bu = [(nxt(), nxt()) for _ in range(tri)]
Cu = [(nxt(), nxt()) for _ in range(tri)]
cv = [(nxt(), nxt(), nxt(), nxt()) for _ in range(N)]
Tu = [(nxt(), nxt(), nxt(), nxt()) for _ in range(tri)]
assert pos == len(raw)

# ---------------- model side: PGL_2(F_256) ----------------
k256 = GF(256, 'a'); a256 = k256.gen()
R2 = PolynomialRing(GF(2), 't')
zeta = a256 ** 85; assert zeta != 1 and zeta ** 3 == 1
def chi(z):
    c = z ** 85
    return 0 if c == 1 else (1 if c == zeta else 2)
def det2(u, v): return u[0] * v[1] + u[1] * v[0]
def model(n):
    """dict: colour sequence -> set of traces t of elements of order n."""
    out = {}
    for t in k256:
        if t == 0: continue
        g = matrix(k256, [[t, 1], [1, 0]])
        # order of g in PGL_2 = SL_2 (characteristic 2)
        y0 = vector(k256, [1, 0]); pts = [y0]; y = g * y0
        while not (y[0] * y0[1] == y[1] * y0[0]):
            pts.append(y); y = g * y
            if len(pts) > 257: break
        if len(pts) == 1:
            y0 = vector(k256, [1, 1]); pts = [y0]; y = g * y0
            while not (y[0] * y0[1] == y[1] * y0[0]):
                pts.append(y); y = g * y
        if len(pts) == 1:
            y0 = vector(k256, [0, 1]); pts = [y0]; y = g * y0
            while not (y[0] * y0[1] == y[1] * y0[0]):
                pts.append(y); y = g * y
        if len(pts) != n: continue
        assert g ** n == g.parent().one() * (g ** n)[0, 0]
        seq = []
        for j in range(2, n - 1):
            num = det2(pts[0], pts[j]) * det2(pts[1], pts[(j + 1) % n])
            den = det2(pts[0], pts[(j + 1) % n]) * det2(pts[1], pts[j])
            seq.append(chi(num / den))
        out.setdefault(tuple(seq), set()).add(t)
    return out
def mask(t):
    m = t.minpoly()
    return sum(1 << i for i, c in enumerate(m.list()) if c)
def mask_of_string(s):
    v = 0
    for term in s.replace(' ', '').split('+'):
        e = {'1': 0, 't': 1}.get(term)
        if e is None: e = int(term[2:])
        v |= 1 << e
    return v
survey = {31: (283, 357)}
for line in open(os.path.join(here, '../results/frobenius_order_scan_raw.txt')):
    if line.startswith('RESULT|'):
        v = dict(s.split('=', 1) for s in line.strip().split('|')[1:])
        survey[int(v['p'])] = (mask_of_string(v['min_a']), mask_of_string(v['min_b']))
theirs = {(r['p'], r['sqrt2']): r['trace_mask'] for r in json.load(open(os.path.join(here, '../results/theta_d198/traces.json')))['records']}
models = {}

# ---------------- observed side ----------------
def sym(U, emb, F):
    M = matrix(F, N, N); k = 0
    for i in range(N):
        for j in range(i, N):
            M[i, j] = M[j, i] = emb(U[k]); k += 1
    return M
def observed(p, r, w):
    F = GF(p); Rx = PolynomialRing(F, 'X'); X = Rx.gen()
    f = Rx([a + b * r for a, b in fz]); assert f.is_monic() and f.degree() == N
    B = sym(Bu, lambda z: z[0] + z[1] * r, F); C = sym(Cu, lambda z: z[0] + z[1] * r, F)
    T = sym(Tu, lambda z: z[0] + z[1] * r + (z[2] + z[3] * r) * w, F)
    if B.det() == 0: return None
    Fm = B.solve_right(4 * C)                      # F = B^{-1} 4C
    cols = [vector(F, [1] + [0] * (N - 1))]
    for j in range(1, N): cols.append(Fm * cols[-1])
    assert Fm * cols[-1] + sum(f[j] * cols[j] for j in range(N)) == 0, 'f(F) e0 != 0'
    K = matrix(F, cols).transpose()                # K[:, j] = F^j e0
    assert K.det() != 0                            # e0 is cyclic, so charpoly(F) = f
    Hm = matrix(F, N, N, lambda k, j: f[k + j + 1] if k + j + 1 <= N else 0)   # G_k = sum_j f_{k+1+j} F^j e0
    G = K * Hm.transpose()                         # column k = coefficient vector of X^k in g(X) = adj(X - F) e0
    Q = G.transpose() * T * G                      # P(X,Y) = sum Q[k,l] X^k Y^l (up to the constant factor d^2)
    fac = sorted([g for g, e in f.factor()], key=lambda g: (-g.degree(), g.list()))
    g = fac[0]; n = g.degree()
    S = Rx.quotient(g, 'x'); x0 = S.gen()
    Wc = [S(Rx(Q.column(l).list())) for l in range(N)]     # W(Y) = sum_l Wc[l] Y^l = P(x0, Y)
    xs = [x0]
    for j in range(1, n): xs.append(xs[-1] ** p)
    assert xs[-1] ** p == x0 and len(set(xs)) == n
    def ev(y):
        acc = S(0)
        for l in range(N - 1, -1, -1): acc = acc * y + Wc[l]
        return acc
    s = [None] + [ev(xs[j]) for j in range(1, n)]
    assert all(v != 0 for v in s[1:])
    one, w1, w2 = S(1), S(w), S(w * w)
    seq = []
    for j in range(2, n - 1):
        num = s[j] * s[j] ** p; den = s[j + 1] * s[j - 1] ** p
        ratio = num / den
        assert ratio in (one, w1, w2), 'colour is not a cube root of unity'
        seq.append(0 if ratio == one else (1 if ratio == w1 else 2))
    return n, tuple(seq), [gg.degree() for gg in fac]

primes = [int(v) for v in sys.argv[1].split(',')]
allok = True
for p in primes:
    assert p % 3 == 1
    F = GF(p); rr = int(F(2).sqrt()); ww = int(F(1).nth_root(3, all=True)[1])
    ws = sorted(int(z) for z in F(1).nth_root(3, all=True) if z != 1)
    res = {}
    for r in sorted([rr, p - rr]):
        got = []
        for w in ws:
            t0 = time.time()
            ob = observed(p, r, w)
            if ob is None:
                print('p=%d sqrt2=%d: B singular mod p, skipped' % (p, r), flush=True); got = None; break
            n, seq, degs = ob
            if n not in models: models[n] = model(n)
            md = models[n]
            direct = md.get(seq, set()); flipped = md.get(tuple((3 - c) % 3 for c in seq), set())
            ms = sorted(set(mask(t) for t in direct | flipped))
            got.append((w, n, len(direct), len(flipped), ms, sum(1 for c in seq if c), len(seq)))
            print('p=%d sqrt2=%d omega=%d: cycle %d, %d colours (%d nontrivial); traces matching: %d (omega=zeta) + %d (omega=zeta^2); minimal polynomial masks %s; %.0fs'
                  % (p, r, w, n, len(seq), got[-1][5], len(direct), len(flipped), ms, time.time() - t0), flush=True)
        res[r] = got
    for r, got in res.items():
        if got is None: continue
        masks = set(tuple(g[4]) for g in got)
        ok = len(masks) == 1 and len(got[0][4]) == 1
        m = got[0][4][0] if ok else None
        inq = m in survey[p]
        same = theirs.get((p, r)) == m
        print('  => p=%d sqrt2=%d: unique trace polynomial mask %s; in Hecke survey pair %s: %s; equals the other session\'s value: %s' % (p, r, m, survey[p], inq, same))
        allok &= ok and inq and same
    done = [res[r][0][4][0] for r in res if res[r]]
    if len(done) == 2:
        print('  => p=%d: the two places give the two Hecke polynomials (as a multiset): %s' % (p, sorted(done) == sorted(survey[p])))
        allok &= sorted(done) == sorted(survey[p])
print('ALL OK:', allok)
