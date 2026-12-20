"""D207. Verify the degree-nine branch field and its normal closure."""
from hashlib import sha256
import json
from math import lcm
from pathlib import Path
import re

from sage.all import GF, NumberField, PolynomialRing, QQ, ZZ, matrix, pari, vector
from dyadic200 import DATA
from trace187 import save_once

PIVOT = Path(__file__).resolve().parent.parent
DEST = PIVOT/'results/theta_d207'
R = PolynomialRing(QQ, 'x')
X = R.gen()
G = X**9-4*X**8+8*X**7-32*X**5+80*X**4-104*X**3+80*X**2-34*X+8
T = X**8+24*X**6+180*X**4+432*X**2+162


def branch_input():
    raw = (DATA/'cm_frame_nonic_polynomial.txt').read_bytes()
    lists = (PIVOT/'exact_lists.m').read_text()
    line = re.search(r'^fiber_nonic_coefficients := (\[[^\]]+\]);', lists, re.M)[1]

    def read(s):
        return R([QQ(c.strip()) for c in s.strip()[1:-1].split(',')])
    f = read(raw.decode())
    assert read(line) == f and f.degree() == 9 and f.is_monic()
    return f, sha256(raw).hexdigest()


def discover():
    """Optional reconstruction. Only the exact identities in check() are needed."""
    f, _ = branch_input()
    a = ZZ(f.denominator())
    Z = PolynomialRing(ZZ, 'x')
    h = Z(a**9*f(X/a))
    primes = [2, 3, 5, 13, 17, 139, 311, 137126333]
    g, change = pari(f'polredbest([{h},{primes}],1)')
    assert R(list(reversed(g.Vec()))) == G
    coords = [QQ(change.lift().polcoef(i))/a for i in range(9)]
    b = g.subst('x','y').polcompositum(pari(T).subst('x','y'), 1)[0]
    field = pari(f'nfinit([{b[0]},[2,3]])')
    u, t = b[1], b[2]
    other = next(w for w in field.nfroots(g) if w != u)

    def powers(w):
        return vector(QQ, [w.lift().polcoef(i) for i in range(72)])
    basis = matrix(QQ, [powers(u**i*t**j) for j in range(8) for i in range(9)])
    c = basis.solve_left(powers(other))

    def rows(v):
        d = lcm(*(int(t.denominator()) for t in v))
        z = [int(x*d) for x in v]
        return dict(denominator=d, rows=[z[i:i+9] for i in range(0, len(z), 9)])
    return dict(coordinate=rows(coords), conjugate=rows(c))


def check(proof):
    f, digest = branch_input()
    assert G.is_irreducible() and G.number_of_real_roots() == 1
    assert G.discriminant() == 2**33*3**4*79**2
    K = NumberField(G, 'u')
    u = K.gen()
    c = proof['coordinate']
    v = R(c['rows'][0])(u)/ZZ(c['denominator'])
    assert f(v) == 0 and v.minpoly('x') == f

    # An integral lattice of discriminant 2^31 * 3^4. The last
    # coordinate 1/158 gives the index directly.
    r = (X**8+68*X**7+6*X**6-42*X**5-54*X**4-16*X**3+8*X**2+24*X-44)/158
    m = r(u).minpoly('x')
    assert m.degree() == 9 and m.denominator() == 1
    assert G.discriminant()/158**2 == 2**31*3**4

    # The compositum is a field by coprimality of degrees.
    assert T.is_irreducible()
    B = PolynomialRing(K, 'z')
    C = B.quotient(B(T.list()), 't')
    t = C.gen()
    y = t
    q = proof['conjugate']
    assert len(q['rows']) == 8 and all(len(a) == 9 for a in q['rows'])
    w = B([R(a)(u)/ZZ(q['denominator']) for a in q['rows']])
    roots = [C(u)]
    for _ in range(8):
        roots.append(w(y))
        y = 3*y+y**3/3
    assert y == t and all(a not in roots[:i] for i, a in enumerate(roots))
    assert all(G(a) == 0 for a in roots)

    # Local checks at 3 and the distinction between the two octic fields.
    x = PolynomialRing(GF(3), 'x').gen()
    h = x**4+x**2+x+1
    assert h.is_irreducible() and G.change_ring(GF(3)) == (x-1)*h**2
    beta = X**8-8*X**6+20*X**4-16*X**2+2
    assert T == 81*sum(beta[2*j]*X**(2*j)/ZZ(-3)**j for j in range(5))
    return dict(source_sha256=digest, nonic=list(map(int, G)), octic=list(map(int, T)),
                integral_polynomial=list(map(int, m)), lattice_disc=2**31*3**4,
                conjugate_count=len(roots), quartic_mod_3=list(map(int, h)))


def report():
    return check(json.loads((DEST/'witness.json').read_bytes()))


if __name__ == '__main__':
    import sys
    if not __debug__:
        raise SystemExit('Assertions required')
    obj = report()
    if sys.argv[1:] == ['--discover']:
        assert check(discover()) == obj
    elif sys.argv[1:]:
        raise SystemExit('Optional argument is --discover')
    save_once(DEST/'field.json', obj)
    print(obj)
