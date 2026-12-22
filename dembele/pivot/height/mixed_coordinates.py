"""Line moments for the short lift at 673. Execute on Châtelet with Python 3."""

import argparse
import gzip
import json
import sys
from hashlib import sha256
from pathlib import Path

PIVOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PIVOT / "theta"))
from polynomial188 import representatives
from trace187 import P, label, mul, power, trace
from verify188 import generator
from worker187 import size

RESULTS = PIVOT / "results"
AA_FILE = RESULTS / "theta_d187/values.jsonl.gz"
TRIPLES_FILE = RESULTS / "height/mixed673/values.jsonl.gz"
AA_DIGEST = "597c6e92a63b67b5d571659868601fbab5f621f8372b1f20f13ebd5cc1513ca8"
TRIPLES_DIGEST = "0a7f6d787f40823c410a985e7ca4346743cfe2d6859f65dc2ccf62fbd5d72a67"
N = 112
QA = 7 * 701 * 1783867 * 2459 * 14423 * 5620469
QC = 7**2 * 29 * 3023 * 3821 * 415368206653591
S = 2**31 * 3**24 * QA**4
SCALES = (2**55 * 3**20 * (QA * QC) ** 2, 2**55 * 3**16 * QC**4)


def prime():
    tests = []
    for d in (104, 108, N):
        a, b, rho = generator(d)
        height = (P**d // (2 * (abs(a) + 2 * abs(b)))).bit_length() - 1
        assert 2 ** (height + 1) * (abs(a) + 2 * abs(b)) < P**d
        tests.append([a, b, d, height])
    with Path("prime.gp").open("x") as stream:
        print(f"precN={N};rho={rho};tests={tests};", file=stream)


def inputs():
    assert sha256(AA_FILE.read_bytes()).hexdigest() == AA_DIGEST
    assert sha256(TRIPLES_FILE.read_bytes()).hexdigest() == TRIPLES_DIGEST
    aa, residues = {}, {}
    with gzip.open(AA_FILE, "rt") as left, gzip.open(TRIPLES_FILE, "rt") as right:
        next(right)
        for k in range(16):
            for i in range(1, size(k) + 1):
                j, t, a, b, x = json.loads(next(left))
                l, s, u, v, vs = json.loads(next(right))
                assert [j, t, a, b] == [k, i, *label(k, i)] == [l, s, u, v]
                assert [c % P for c in x] == vs[0] and all(any(y) for y in vs)
                assert mul(vs[0], vs[1], P) == mul(vs[2], vs[2], P)
                aa[a, b] = [c % P**N for c in x]
                residues[a, b] = vs
        assert not left.read() and not right.read() and len(aa) == 3855
    return aa, residues


def product(aa, cc, ac0, n=N):
    """Lift the inverse square root from the known sign modulo 673."""
    target = mul(aa, cc, P**n)
    assert any(ac0) and mul(ac0, ac0, P) == [x % P for x in target]
    v = power(ac0, P**17 - 2, P)
    e = 1
    while e < n:
        e = min(n, e * 2)
        m = P**e
        delta = [-x for x in mul(target, mul(v, v, m), m)]
        delta[0] += 3
        v = [x // 2 if x % 2 == 0 else (x + m) // 2 for x in mul(v, delta, m)]
    ac = mul(target, v, P**n)
    assert mul(ac, ac, P**n) == target and [x % P for x in ac] == ac0
    return ac


def lift(archive, aa, residues):
    cc, ac = {}, {}
    with gzip.open(archive, "rt") as data:
        for k in range(16):
            for i in range(1, size(k) + 1):
                j, t, a, b, y = json.loads(next(data))
                assert [j, t, a, b] == [k, i, *label(k, i)]
                assert len(y) == 17 and all(type(x) is int and 0 <= x < P**N for x in y)
                vs = residues[a, b]
                assert [x % P for x in y] == vs[1]
                cc[a, b] = y
                ac[a, b] = product(aa[a, b], y, vs[2])
        assert not data.read() and len(cc) == len(ac) == 3855
    print("Verified all 3855 labels, signs and square identities")
    return ac, cc


def moments(columns):
    # In each of the fifteen degree-17 components, take the trace.
    mod = P**N
    roots = [representatives(values, 132, 203, N) for values in columns]
    theta = [[x * S % mod for x in z] for z in roots[0]]
    results = [[0] * 257 for _ in roots]
    for i, t in enumerate(theta):
        for data, row in zip(roots, results):
            z = data[i]
            for j in range(257):
                row[j] += z[0] if i < 2 else trace(z)
                if j < 256:
                    z = mul(z, t, mod)
    for name, col, row in zip(("AA", "AC", "CC"), columns, results):
        expected = sum(map(trace, col.values()))
        assert (row[0] - expected) % mod == 0
        print(name, "first moment modulo 673", row[0] % P)
    with Path("moments.gp").open("x") as stream:
        print(
            f"full={int(len(columns) == 3)};scaleAA={S};scaleAC={SCALES[0]};scaleCC={SCALES[1]};",
            file=stream,
        )
        for name, row in zip(("AA", "AC", "CC"), results):
            print(f"mom{name}={[x % mod for x in row]};", file=stream)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    ap = argparse.ArgumentParser()
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--prime", action="store_true")
    group.add_argument("--control", action="store_true")
    group.add_argument("--archive", type=Path)
    args = ap.parse_args()
    if args.prime:
        prime()
    else:
        aa, res = inputs()
        columns = [aa]
        if args.archive:
            columns.extend(lift(args.archive, aa, res))
        moments(columns)
