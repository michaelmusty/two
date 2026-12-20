"""D210. A second split prime and a test for collisions of Frobenius powers."""
from collections import Counter
from math import gcd

from sage.all import GF, PolynomialRing, ZZ, prime_range
from prym209 import PIVOT, local, model, pencil, save_once

DEST = PIVOT/'results/theta_d210'


def count97(quad, forms, points):
    R = quad[0].parent()
    k = R.base_ring()
    assert k.order() == 97
    # The pencil is base point free even on the scheme of the 91 quadrics.
    I = R.ideal(quad+list(R.gens()[-2:]))
    assert I.dimension() == 0 and len(I.normal_basis()) == 30
    pts = sorted(tuple(map(k, p)) for p in points)
    assert len(set(pts)) == len(pts) == 90
    hist, exceptions = Counter(), []
    for p in pts:
        assert next(a for a in p if a) == 1
        assert all(q(*p) == 0 for q in quad)
        e, a, b = (g(*p) for g in forms)
        if not e or not 2*a**3*e**2+b**2:
            row = local(p, quad, forms)
            n = row[-1]
            exceptions.append(dict(point=list(map(int, p)), scaled=not a and not b and bool(e),
                                   coefficients=row))
        else:
            n = sum(2*t**3+3*a*t+b/e == 0 for t in k)
        hist[n] += 1
    assert hist == {0: 4, 1: 58, 2: 2, 3: 26}
    total = sum(n*m for n, m in hist.items())
    assert total == 140
    return dict(base=len(pts), cover=total, trace=len(pts)-total,
                fibres=[hist[i] for i in range(4)], exceptions=exceptions,
                coordinates=[list(map(int, p)) for p in pts])


def prediction(levels):
    R = PolynomialRing(ZZ, 'z')
    z = R.gen()
    h = R(levels.splitlines()[4].strip().rstrip(','))
    assert h.degree() == 48
    return sum(a*z**(48-i)*(z**2+31)**i for i, a in enumerate(h))


def powers(P):
    # If the ratio of two different roots were a root of unity,
    # its order would divide M, since its degree is at most 96*95.
    assert P.degree() == 96 and P.is_monic()
    n = 96*95
    M = ZZ(1)
    for p in prime_range(n+2):
        q = p
        while (p-1)*q <= n:
            q *= p
        M *= q
    f = P.change_ring(GF(29))
    assert f.is_irreducible()
    x = f.parent().gen()
    exponent = gcd(29**96-1, M)
    y = pow(x, exponent, f)
    assert pow(y, 29**96, f) == y
    assert all(pow(y, 29**d, f) != y for d in [32, 48])
    return dict(exponent=exponent, residue=list(map(int, y)), degree=96)


def report():
    hashes, quad, forms, *_, levels = model(GF(97))
    return dict(sha256=hashes, prime=count97(quad, forms, pencil(quad)),
                predicted_powers=powers(prediction(levels)))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    result = report()
    DEST.mkdir(exist_ok=True)
    save_once(DEST/'descent.json', result)
    print(result['prime']['trace'], result['predicted_powers']['exponent'])
