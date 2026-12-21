"""Check the K-linear span of the saved generators using their exact D193 maps.

Prerequisite for each input folder: the field map has passed h09 and h11.
The input root approximations are checked independently here.
"""
from itertools import combinations
from math import gcd
from pathlib import Path
import sys

from sage.all import ComplexField, ComplexIntervalField, RealIntervalField, ZZ, matrix
from affine import N, norm
from affine_reduced import load_map

R = RealIntervalField(2048)
C = ComplexIntervalField(2048)
F = ComplexField(1024)
rho = R(2).sqrt()
eps = R(2)**-512


def horner(a, x):
    v = a[-1]
    for b in reversed(a[:-1]):
        v = v*x+b
    return v


def places(g, psi, path, sign):
    # Use high precision only to propose better centers. The interval
    # inequality |g'/g| > N/eps and disjointness prove all 257 enclosures.
    def coeff(f):
        return [a + sign*b*rho for a, b in f]
    h = coeff(g)
    dh = [i*c for i, c in enumerate(h) if i]
    q = coeff(psi)
    h0, d0 = [F(c.center()) for c in h], [F(c.center()) for c in dh]
    pairs = []
    for row in path.read_text().splitlines():
        x, y = map(int, row.split())
        z = F(x, y)/2**120
        for _ in range(4):
            z -= horner(h0, z)/horner(d0, z)
        c = C(z)
        assert N*abs(horner(h, c)) < eps*abs(horner(dh, c))
        v = c + C(R(-eps, eps), R(-eps, eps))
        # Match via theta = Psi/g', sorting the conjugate pairs by Re(theta).
        w = horner(q, v)/horner(dh, v)
        if y == 0:
            assert z.imag() == 0 and w.imag().contains_zero()
        else:
            assert v.imag() > 0 and not w.imag().contains_zero()
            if w.imag() < 0:
                v = v.conjugate()
        pairs.append((w.real(), v))
    assert len(pairs) == 129
    assert sum(v.imag().contains_zero() for _, v in pairs) == 1
    pairs.sort(key=lambda r: r[0].center())
    assert all(a[0] < b[0] for a, b in zip(pairs, pairs[1:]))
    # Disjoint image intervals separate the 129 pairs. The sign of the
    # imaginary part separates conjugates. The lone real center stays real.
    roots = []
    for _, v in pairs:
        roots.append(v)
        if not v.imag().contains_zero():
            roots.append(v.conjugate())
    assert len(roots) == N
    return roots


def integer(a):
    value = ZZ(a.center().round())
    assert value in a and a.absolute_diameter() < 1
    return int(value)


def trace(values):
    # Every input is an algebraic integer. The relative trace belongs to
    # Z[sqrt(2)], so isolating the two integers proves them exactly.
    x, y = [sum(block) for block in values]
    assert x.imag().contains_zero() and y.imag().contains_zero()
    return integer((x.real()+y.real())/2), integer((x.real()-y.real())/(2*rho))


def test_odd(columns):
    # Pair 1 and the three generators with the integral test elements 1,
    # alpha_i, alpha_i^2, alpha_i^3. A denominator at a prime of K forces
    # all full minors of this trace matrix to vanish at that prime.
    one = [[C(1)]*N for _ in range(2)]
    rows = []
    for exponent in range(4):
        for col in (columns if exponent else [one]):
            row = []
            for other in [one]+columns:
                row.append(trace([[x**exponent*y for x, y in zip(block, b)]
                                  for block, b in zip(col, other)]))
            rows.append(row)
    # Multiplication by a+b*sqrt(2) has matrix [[a,2b],[b,a]].
    # The determinant after restriction of scalars is the norm.
    d = 0
    for idx in combinations(range(len(rows)), len(columns)+1):
        sub = []
        for i in idx:
            sub.append([v for a, b in rows[i] for v in (a, 2*b)])
            sub.append([v for a, b in rows[i] for v in (b, a)])
        d = gcd(d, int(matrix(ZZ, sub).det()))
    print("GCD of norms of full trace minors", d)
    assert d > 0 and d & (d-1) == 0


def test_two(columns):
    # If any combination with a denominator at sqrt(2) is integral, some
    # nonempty subset sum minus its trace residue is divisible by sqrt(2).
    for mask in range(1, 1 << len(columns)):
        chosen = [col for j, col in enumerate(columns) if mask & (1 << j)]
        sums = [[sum(xs) for xs in zip(*blocks)] for blocks in zip(*chosen)]
        c = trace(sums)[0] % 2
        for j in range(2, 33):
            a, b = trace([[(x-c)**j for x in block] for block in sums])
            m = abs(norm((a, b)))
            if m % (1 << j):
                print("Subset", mask, "residue", c, "power", j,
                      "v2 of trace norm", (m & -m).bit_length()-1)
                break
        else:
            raise ArithmeticError("no dyadic obstruction proved")


def geometry(columns):
    for e in range(2):
        centered = []
        for col in columns:
            z = col[e]
            mu = sum(z)/N
            centered.append([x-mu for x in z])
        gram = [[sum((x*y.conjugate()).real() for x, y in zip(a, b))
                 for b in centered] for a in centered]
        bounds = []
        for i, row in enumerate(gram):
            lower = row[i]-sum(abs(x) for j, x in enumerate(row) if i != j)
            bounds.append(int(lower.lower().floor()))
        print("Embedding", e+1, "lower bounds after cross terms", bounds)
        assert 4*min(bounds) > 10175661


def main(folders):
    assert len(folders) == 3
    columns = []
    for folder in folders:
        g, psi = load_map(folder/"reduced_poly.gp")
        col = [places(g, psi, folder/f"centers{e}.txt", sign)
               for e, sign in enumerate((1, -1), 1)]
        assert trace(col) == (-g[-2][0], -g[-2][1])
        print("All root enclosures and relative trace checked", trace(col))
        columns.append(col)
    test_odd(columns)
    test_two(columns)
    geometry(columns)
    print("Linear span checks passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main([Path(arg) for arg in sys.argv[1:]])
