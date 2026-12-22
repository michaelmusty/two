"""Quadratic correlations inside the D188 lines. Use Sage's Python with gmpy2."""

import gzip
import json
import sys
from hashlib import sha256
from pathlib import Path

from gmpy2 import mpz

from mixed_coordinates import AA_DIGEST, AA_FILE, RESULTS, S

sys.path.insert(0, str(RESULTS.parent / "theta"))
from correlations188 import MUL, trace_row
from trace187 import FROB, GAMMA, P, frobenius, label, mul, trace
from verify188 import generator

N = 213
MOD = P**N
TRAIN = 192
RHO = generator(N)[2]


def inputs():
    assert sha256(AA_FILE.read_bytes()).hexdigest() == AA_DIGEST
    values = {}
    with gzip.open(AA_FILE, "rt") as stream:
        for row in stream:
            k, i, a, b, z = json.loads(row)
            assert [a, b] == label(k, i) and len(z) == 17
            for j, c in enumerate(FROB):
                key = MUL[c][a], MUL[c][b]
                assert key not in values
                values[key] = j, z
    assert len(values) == 65535
    offsets = json.loads((RESULTS / "theta_d188/offsets.json").read_text())
    assert offsets["sha256"] == AA_DIGEST and offsets["slopes"] == [132, 203]
    return values, offsets["values"]


def weights(direction):
    # At beta = 69 the action of sigma^2 is fourth powering (D202).
    b = 69
    e = 1
    while e < N:
        e = min(2 * e, N)
        m = P**e
        b = (b - (b**4 - 4 * b**2 + 2 - RHO) * pow(4 * b**3 - 8 * b, -1, m)) % m
    roots = []
    for _ in range(4):
        assert (b**4 - 4 * b**2 + 2 - RHO) % MOD == 0
        roots.append(b)
        for _ in range(2):
            b = (3 * b - b**3) % MOD
    assert b == roots[0] and len({x % P for x in roots}) == 4
    seen, groups, out = set(), [], []
    for start in range(128):
        if start in seen:
            continue
        j, orbit = start, []
        while j not in seen:
            seen.add(j)
            orbit.append(j)
            j = min((4 * j) % 255, (-4 * j) % 255)
        d = len(orbit)
        assert j == start and d in (1, 2, 4)
        groups.append(orbit)
        conjugates = [roots[(direction * i) % 4] for i in range(d)]
        if d == 2:
            conjugates = [(x**2 - 2) % MOD for x in conjugates]
        assert len({x % P for x in conjugates}) == d
        for power in range(d):
            out.append([(j, pow(x, power, MOD)) for j, x in zip(orbit, conjugates)])
    assert [sum(len(g) == n for g in groups) for n in (1, 2, 4)] == [4, 6, 28]
    assert len(out) == 128
    return out


def trace_hits(coeffs, offsets):
    # Independently test both orientations on the D188 scalar traces.
    a, b, _ = generator(TRAIN)
    d = a**2 - 2 * b**2
    m = abs(d)
    limit = 2**890
    assert m == P**TRAIN and 2 * limit * (abs(a) + 2 * abs(b)) < m
    hits = 0
    for col in coeffs:
        v = 2 * S**2 * sum(t * offsets[j] for j, t in col) % MOD
        i, j = ((u * (d // m) + m // 2) // m for u in (a * v, -b * v))
        x, y = v - a * i - 2 * b * j, -b * i - a * j
        if max(abs(x), abs(y)) < limit and (x + RHO * y - v) % MOD == 0:
            hits += 1
    return hits


def correlations(line):
    # Kronecker substitution for cyclic correlation. One product, 33 slots
    # per offset. No carry even before reducing X^17 = -X - 131.
    width = 512
    assert 255 * 17 * MOD**2 < 1 << (8 * width)
    size = 33 * width
    blocks = [b"".join(x.to_bytes(width, "little") for x in z).ljust(size, b"\0") for z in line]
    x = mpz(int.from_bytes(b"".join(blocks), "little"))
    y = mpz(int.from_bytes(b"".join(reversed(blocks)), "little"))
    data = int(x * y).to_bytes(509 * size, "little")

    def block(i):
        base = i * size
        return [
            int.from_bytes(data[j : j + width], "little") for j in range(base, base + size, width)
        ]

    out = []
    for j in range(255):
        v = block(254 + j)
        if j:
            v = [a + b for a, b in zip(v, block(j - 1))]
        for k in range(32, 16, -1):
            v[k - 16] -= v[k]
            v[k - 17] -= 131 * v[k]
        out.append([x % MOD for x in v[:17]])
    assert out[1:] == out[:0:-1]
    return out


def representative_lines(table):
    f = frobenius(N)
    base = [[int(i == j) for i in range(17)] for j in range(17)]
    maps = []
    for _ in FROB:
        maps.append(list(zip(*base)))
        base = [f(row) for row in base]

    def get(x, y):
        rot, v = table[x ^ y, MUL[132][x] ^ MUL[203][y]]
        return [sum(a * b for a, b in zip(row, v)) % MOD for row in maps[rot]]

    yield [get(x, 0) for x in GAMMA]
    yield [get(0, GAMMA[(16 * j) % 255]) for j in range(255)]
    for r in range(15):
        yield [get(x, GAMMA[(16 * j + r) % 255]) for j, x in enumerate(GAMMA)]


def run():
    points, offsets = inputs()
    coeffs = weights(1)
    matches = [trace_hits(c, offsets) for c in (coeffs, weights(-1))]
    print("D188 trace matches for forward and inverse orientations", matches)
    assert matches == [128, 72]
    total = [0] * 255
    trace_tests = [[] for _ in range(257)]
    matrix = []
    for i, line in enumerate(representative_lines(points)):
        sums = [sum(z) % MOD for z in zip(*line)]
        theta = [(S * a) % MOD for a in sums]
        c = correlations(line)
        assert [sum(z) % MOD for z in zip(*c)] == mul(sums, sums, MOD)
        if i < 2:
            assert not any(theta[1:]) and all(not any(z[1:]) for z in c)
        for j, vec in enumerate(c):
            total[j] += vec[0] if i < 2 else trace(vec)
        # Columns are theta and s^2 times the weighted correlations.
        for k in range(1 if i < 2 else 17):
            matrix.append(
                [theta[k]] + [S**2 * sum(c[j][k] * t for j, t in col) % MOD for col in coeffs]
            )
        power = [1] + [0] * 16
        for row in trace_tests:
            row.extend([power[0]] if i < 2 else [a % MOD for a in trace_row(power)])
            power = mul(power, theta, MOD)
    assert [x % MOD for x in total] == offsets
    print("Checked 255 D188 offsets and the line squares through 213 digits")
    assert len(matrix) == 257 and all(len(z) == 257 for z in trace_tests)
    for file, rows in [("traces.gp", trace_tests), ("values.gp", matrix)]:
        with Path(file).open("x") as stream:
            for z in rows:
                print(z, file=stream)
    a, b, r = generator(TRAIN)
    assert RHO % P**TRAIN == r
    relation = [0]
    for col in coeffs:
        relation.append((1 if col[0][0] == 0 else 2) if all(t == 1 for _, t in col) else 0)
    with Path("prime.gp").open("x") as stream:
        print(f"precN={N};rho={RHO};training={[a, b, TRAIN]};square={relation};", file=stream)


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Assertions required")
    run()
