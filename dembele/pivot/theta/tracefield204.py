"""Small trace fields and the simultaneous odd-prime unit test in D204."""
from collections import Counter
from itertools import product
from math import gcd, isqrt
from pathlib import Path

from sage.all import GF, PolynomialRing, ZZ
from irreducible203 import octic
from trace187 import save_once

DEST = Path(__file__).resolve().parent.parent/'results/theta_d204'
R = PolynomialRing(ZZ, 'x')
X = R.gen()


def integers(f):
    return [int(c) for c in f]


def contents():
    """The gcd in the integral power basis detects divisibility at ALL primes over p."""
    f = octic()
    b = X
    values = [R.one()]
    for _ in range(8):
        values += [a*(1+b) % f for a in values]
        b = (3*b-b**3) % f
    assert len(set(values)) == 256 and b == X and values[-1] == -1
    c = [gcd(*integers((a**2-1) % f)) for a in values[1:-1]]
    assert Counter(c) == {1: 216, 2: 38}
    return dict(tested=len(c), content_one=c.count(1), content_two=c.count(2))


def bounded(g):
    """All roots of a real monic quadratic or cubic in the open Weil interval."""
    d = g.degree()
    assert d in (2, 3)
    if g.discriminant() <= 0:
        return False
    # With all roots real, translate by sqrt(8). All coefficients
    # of g(x+sqrt(8)) and (-1)^d g(-x-sqrt(8)) must be positive.
    # Equivalently test derivatives at both endpoints.
    for j in range(d):
        w = g % (X**2-8)
        for s in (-1, 1):
            a, b = w[0]*s**(d-j), w[1]*s**(d-j+1)
            if b >= 0:
                if a <= 0 and a*a >= 8*b*b:
                    return False
            elif a <= 0 or a*a <= 8*b*b:
                return False
        g = g.derivative()
    return True


def candidates():
    # Positive trace for quadratics and positive constant for cubics
    # select one sign. The binary factor excludes zero quadratic trace.
    for a, b in product(range(1, 6, 2), range(-8, 9)):
        g = X**2-a*X+b
        if b % 2 and bounded(g) and g.is_irreducible():
            yield g
    for a, b, c in product(range(-8, 9), range(-24, 25), range(1, 23)):
        if (a-c-1) % 2 or (b-c-1) % 2:
            continue
        g = X**3+a*X**2+b*X+c
        if bounded(g) and g.is_irreducible():
            yield g


def field_check(g):
    """Certify the maximal order, class number, and the local witness."""
    d = int(g.degree())
    disc = int(g.discriminant())
    # For each prime dividing the polynomial discriminant twice,
    # Eisenstein after translation proves local maximality.
    eisenstein = {}
    for p, v in ZZ(disc).factor():
        if v >= 2:
            a = next(i for i in range(p) if g(i) % p**2
                     and all(g(X+i)[j] % p == 0 for j in range(d)))
            eisenstein[str(p)] = a
    limit = isqrt(4*disc)//9 if d == 3 else isqrt(disc)//2
    assert limit < 8
    checks = []
    small = [R(c) for c in product(range(-8, 9), repeat=d) if any(c)]
    small.sort(key=lambda u: sum(abs(t) for t in u))
    for p in (2, 3, 5, 7):
        factors = list(g.change_ring(GF(p)).factor())
        if p == 2:
            assert sorted(int(h.degree()) for h, e in factors) == ([2] if d == 2 else [1, 2])
        if p == 3:
            # Any degree >= 2 residue field above 3 has a nonzero image of alpha.
            assert all(h.degree() == 1 or h[0] for h, e in factors)
        for h, e in factors:
            norm = int(p**h.degree())
            if norm <= limit:
                a = next(u for u in small if u.change_ring(GF(p)) % h == 0
                         and abs(g.resultant(u)) == norm)
                checks.append(dict(p=p, factor=integers(h), generator=integers(a)))
    info = dict(polynomial=integers(g), disc=disc, eisenstein=eisenstein,
                minkowski_floor=limit, principal=checks)
    if d == 3:
        [b] = [b for b in range(8) if g(b) % 8 == 0]
        u = next(u for u in small if u(b) % 8 in (3, 5) and abs(g.resultant(u)) == 1)
        info.update(root_mod_8=b, unit=integers(u), value_mod_8=int(u(b) % 8))
    return info


def report():
    fields = [field_check(g) for g in candidates()]
    assert Counter(len(x['polynomial']) for x in fields) == {3: 4, 4: 8}
    return dict(unit_test=contents(), fields=fields)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    data = report()
    DEST.mkdir(exist_ok=True)
    save_once(DEST/'small.json', data)
    print(data['unit_test'])
    for a in data['fields']:
        print(a['polynomial'], a['disc'], a.get('unit'))
