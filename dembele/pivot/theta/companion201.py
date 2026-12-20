"""D201. The degree-one prime above 89 in the level-one coefficient field."""
from hashlib import sha256
import re

from sage.all import GF, PolynomialRing, ZZ
from dyadic200 import DATA, DEST as D200
from trace187 import save_once

DEST = D200.parent/'theta_d201'


def report():
    raw = (DATA/'levelraise_p2k_charpolys.m').read_bytes()
    first = raw.decode().splitlines()[2].rstrip(' ,')
    assert re.fullmatch(r'[0-9 z*^+\-]+', first)
    R = PolynomialRing(ZZ, 'z')
    z = R.gen()
    cusp, r = R(first).quo_rem(z-32)
    assert not r and cusp.degree() == 57
    factors = list(cusp.factor())
    [g] = [f for f, n in factors if f.degree() == 16 and n == 1]
    [other] = [f for f, n in factors if f.degree() == 32 and n == 1]
    assert g.is_irreducible() and other.is_irreducible()
    assert sorted((int(f.degree()), int(n)) for f, n in g.change_ring(GF(2)).factor()) == [(8, 1)]*2

    p = 89
    F = GF(p)
    reduced = g.change_ring(F)
    [(t, e)] = reduced.roots()
    assert int(t) == 54 and e == 8
    h, r = reduced.quo_rem((reduced.parent().gen()-t)**8)
    assert r == 0 and h.is_irreducible() and h.degree() == 8
    y = g(z+int(t))
    assert all(a % p == 0 for a in y[:8].list())
    assert y[8] % p != 0 and y[0] % p**2 == 38*p
    disc = t*t-4*31
    assert disc == 33 and not disc.is_square() and not F(31).is_square()
    return dict(sha256=sha256(raw).hexdigest(),
                coefficient_polynomial=[int(a) for a in g],
                linear_root=int(t), multiplicity=int(e), other_factor=[int(a) for a in h],
                shifted_mod_89_squared=[int(a % p**2) for a in y],
                trace_discriminant=int(disc), euler_checks=[int(x**44) for x in (disc, F(31))])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    DEST.mkdir(exist_ok=True)
    obj = report()
    save_once(DEST/'prime89.json', obj)
    print(obj)
