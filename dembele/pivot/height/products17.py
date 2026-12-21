"""Minimize T2 on the six reconstructed two-point functions in degree 17."""
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys

from sage.all import ComplexIntervalField, NumberField, PolynomialRing, QQ, ZZ, matrix, vector

from roots17 import H, RESULTS, interval, packed


def element(K, record):
    a = record["generator"]
    return K(a["numerator_low_to_high"])/a["denominator"]


def bound(h, embeddings, ceiling, mult):
    """Enclose the diagonal of the inverse projected Gram matrix by minors."""
    vals = [[a.polynomial()(s) - a.trace()/17 for s in embeddings] for a in h]
    G = [[sum((x.conjugate()*y).real() for x, y in zip(v, w)) for v in vals] for w in vals]
    ids = tuple(range(len(h)))

    @lru_cache(None)
    def det(rows, cols):
        if not rows:
            return 1
        return sum((-1)**i * G[rows[0]][c] * det(rows[1:], cols[:i]+cols[i+1:])
                   for i, c in enumerate(cols))

    d = det(ids, ids)
    assert d.lower() > 0
    limits = []
    for i in ids:
        sub = ids[:i]+ids[i+1:]
        b = (mult**2*ceiling*det(sub, sub)/d).upper().exact_rational()
        limits.append(int(ZZ(b.floor()).isqrt()))
    return limits


def main():
    path = RESULTS / "height/functions17"
    records = json.loads((path / "bases.json").read_text())
    records["AA"] = json.loads((path / "roots.json").read_text())["comparison"]["raw"]
    K = NumberField(PolynomialRing(QQ, "x")(H), "t")
    nf = K.pari_nf()
    assert list(nf.nfalgtobasis(K(1))) == [1]+[0]*16
    names = ["AA", "AC", "CC", "AB", "BC", "BB"]
    h = [element(K, records[k]) for k in names]
    full = matrix(ZZ, [list(nf.nfalgtobasis(a)) for a in h])
    ed = full[:, 1:].elementary_divisors()
    assert ed == [1, 1, 1, 1, 8, 16]
    m = int(ed[-1])
    print("Order of coefficients", *names)
    print("Elementary divisors modulo 1", *ed)
    embeddings = K.defining_polynomial().roots(ComplexIntervalField(512), multiplicities=False)
    assert len(embeddings) == 17
    upper = interval(h[1], embeddings)[1]
    limits = bound(h, embeddings, upper, m)
    print("Bounds on the six numerators over", m, *limits)
    assert limits[3:] == [0, 0, 0]
    candidates = []
    for coeff in product(*(range(-b, b+1) for b in limits)):
        if next((t for t in coeff if t), 0) <= 0:
            continue
        c = vector(ZZ, coeff)*full
        if any(int(t) % m for t in c[1:]):
            continue
        y = (sum(i*a for i, a in zip(coeff, h)) - c[0])/m
        y -= round(y.trace()/17)
        assert y.is_integral() and abs(y.trace()) <= 8
        candidates.append((interval(y, embeddings), coeff, y))
    candidates.sort()
    bounds, best, y = candidates[0]
    assert all(bounds[1] < t[0] for t, _, _ in candidates[1:])
    assert bounds[1] <= upper
    assert 8*y == h[0]-h[1]-1 and y.trace() == -2
    f = y.minpoly()
    assert f.degree() == 17 and f.is_irreducible()
    bits = max(abs(ZZ(x)).nbits() for x in f.list())
    print("Integral directions in the box up to sign", len(candidates))
    print("Winning numerator vector", *best)
    print("T2 endpoints", *bounds)
    print("Largest coefficient in bits", bits)
    if len(sys.argv) > 1:
        with open(sys.argv[1], "x") as out:
            json.dump(dict(columns=names, multipliers=best, divisor=m,
                           generator=packed(y), T2=bounds, coefficient_bits=bits,
                           polynomial_low_to_high=[int(ZZ(x)) for x in f.list()]),
                      out, indent=2)
            out.write("\n")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    main()
