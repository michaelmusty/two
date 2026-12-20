"""D205. A small residue field above three in the sign-type Hecke orbit.

The inputs at 31 and 673 are Hecke polynomials, not point counts on Y.
"""
from hashlib import sha256
import re

from sage.all import GF, PolynomialRing, ZZ
from dyadic200 import DATA, DEST as D200
from trace187 import save_once

DEST = D200.parent/'theta_d205'
R = PolynomialRing(ZZ, 'z')
Z = R.gen()


def minus_class_number():
    # Sign at 3 times each of the eight even characters at 2.
    exponents = {s*pow(3, j, 32) % 32: j for j in range(8) for s in (-1, 1)}
    assert len(exponents) == 16
    a = [0]*8
    for m in range(1, 96, 2):
        if m % 3:
            a[exponents[m % 32]] += m*(1 if m % 3 == 1 else -1)
    f = R(a)
    assert f(1) == -64
    norm = int((Z**8-1).resultant(f))
    # The conductor-three character alone lacks the Euler factor at 2
    # in this sum. Restore its primitive B_1 by dividing by two.
    h, rem = divmod(6*norm, 2*192**8)
    assert (h, rem) == (9, 0)
    return dict(sums=a, norm=norm, class_number=h)


def input_polynomial(p):
    if p == 31:
        path = DATA/'levelraise_p2k_charpolys.m'
        raw = path.read_bytes()
        txt = raw.decode().splitlines()[4].strip().rstrip(',')
    else:
        assert p == 673
        path = DEST.parent/'hecke673_polys.m'
        raw = path.read_bytes()
        [txt] = re.findall(r'^hk_p48 := (.*);$', raw.decode(), flags=re.M)
    assert re.fullmatch(r'[0-9 z*^+\-]+', txt)
    return R(txt), sha256(raw).hexdigest()


def edge(f):
    # Supporting line y = (32-x)/8. The integer gaps avoid any
    # choice of precision for a 3-adic field or zero coefficient.
    g = f(Z-1)
    gaps = [i+8*int(c.valuation(3))-32 if c else None
            for i, c in enumerate(g.list())]
    assert all(t is None or t >= 0 for t in gaps)
    assert gaps[16] == gaps[32] == 0
    assert all(t is None or t > 0 for t in gaps[:16]+gaps[33:])
    return gaps


def check_prime(p):
    f, digest = input_polynomial(p)
    assert f.is_monic() and f.degree() == 48 and f.change_ring(GF(5)).is_irreducible()
    assert f.number_of_real_roots() == 48
    # All roots are strictly inside the Weil interval. The signs of
    # all derivatives at the endpoints suffice once all roots are real.
    g = f
    for j in range(49):
        h = g % (Z**2-4*p)
        assert h[0]**2 != 4*p*h[1]**2
        if j % 2:
            assert h[1] > 0 and 4*p*h[1]**2 > h[0]**2
        else:
            assert h[0] > 0 and 4*p*h[1]**2 < h[0]**2
        g = g.derivative()
    if p == 31:
        x = Z.change_ring(GF(2))
        assert f.change_ring(GF(2)) == x**32*(x**8+x**4+x**3+x+1)*(x**8+x**6+x**5+x**2+1)
    return dict(sha256=digest, polynomial=[int(c) for c in f], gaps=edge(f))


def report():
    return dict(cm=minus_class_number(), hecke={str(p): check_prime(p) for p in (31, 673)})


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    obj = report()
    DEST.mkdir(exist_ok=True)
    save_once(DEST/'three.json', obj)
    print(obj['cm'])
    for prime, data in obj['hecke'].items():
        print(prime, [i for i, n in enumerate(data['gaps']) if n == 0])
