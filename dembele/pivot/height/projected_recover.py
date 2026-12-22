"""Recover an equation and map by interval arithmetic on certified embeddings.

Run with Sage after the high-precision checks in replay_projected.sh.
The field elements have integral coordinates. All intervals must isolate
a unique integer, including the coefficients of the inverse map numerator.
"""
import json
from pathlib import Path
import sys

from sage.all import PolynomialRing, RealIntervalField, ZZ


R = RealIntervalField(3000)
X = PolynomialRing(R, "x").gen()
N = 257


def parts(row, bits):
    error = R(-1, 1) / (ZZ(1) << bits)
    return [R(t) / (ZZ(1) << 2816) + error for t in row]


def combine(a, t):
    # For a subset I, store both prod(X-a_i) and the polynomial
    # sum t_i prod_{j!=i} (X-a_j). Group conjugate pairs first.
    assert len(a) == len(t) == N
    nodes = [(X-a[0], X.parent()(t[0]))]
    for j in range(1, N, 2):
        u, v, r, s = a[j], a[j+1], t[j], t[j+1]
        nodes.append((X**2-2*u*X+(u*u+v*v), 2*r*X-2*(r*u+s*v)))
    while len(nodes) > 1:
        new = []
        for (p, d), (q, e) in zip(nodes[::2], nodes[1::2]):
            new.append((p*q, p*e+q*d))
        if len(nodes) % 2:
            new.append(nodes[-1])
        nodes = new
    return nodes[0]


def recover(path):
    column, vector, values, originals = map(json.loads, path.read_text().splitlines())
    assert 1 <= column <= 512 and len(vector) == len(values) == len(originals) == 2*N
    assert all(type(v) is int for v in vector + values + originals)
    blocks = [combine(parts(values[j:j+N], 2456), parts(originals[j:j+N], 2190))
              for j in (0, N)]
    rho = R(2).sqrt()
    boxes = []
    rows = []
    for i, n in enumerate((N, N-1)):
        plus, minus = [block[i] for block in blocks]
        assert plus.degree() == minus.degree() == n
        for f in ((plus+minus)/R(2), (plus-minus)/(2*rho)):
            row = []
            for j in range(n+1):
                lo, hi = f[j].lower().ceil(), f[j].upper().floor()
                assert lo == hi, (i, j)
                row.append(int(lo))
                boxes.append(f[j].absolute_diameter())
            rows.append(row)
    assert rows[0][-1] == 1 and rows[1][-1] == 0
    assert max(boxes) < (R(2)**-100).lower()
    print("Isolated", len(boxes), "integers, maximum interval width below 2^-100")
    return "".join(f"{k} = {v};\n" for k, v in zip(
        ("RJ", "RT", "gU", "gV", "psiU", "psiV"), (column, vector, *rows), strict=True))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    data = recover(Path("selected.txt"))
    if len(sys.argv) == 2:
        assert data == Path(sys.argv[1]).read_text()
        print("Equation and map match byte for byte")
    else:
        with Path("reduced_poly.gp").open("x") as handle:
            handle.write(data)
