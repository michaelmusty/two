"""D206. Weight two at the possible conductors of the mod-three descent."""
from sage.all import (CuspForms, DirichletGroup, Gamma1, PolynomialRing,
                      ZZ, divisors, matrix)
from switch205 import DEST as D205, check_prime
from trace187 import save_once

DEST = D205.parent/'theta_d206'


def primitive(N):
    space = DirichletGroup(N)
    chars = [c for c in space if c(-1) == 1 and c.conductor() == N]
    if N == 32:
        z = space.base_ring().gen()
        [chi] = [c for c in chars if c(5) == z]
    else:
        chi = chars[0]
    assert all(c in chi.galois_orbit() for c in chars)
    return chi


def coeffs(u):
    return [int(ZZ(c)) for c in u.list()]


def classical():
    assert CuspForms(1, 2).dimension() == CuspForms(2, 2).dimension() == 0
    assert CuspForms(primitive(8), 2).dimension() == 0
    S16 = CuspForms(primitive(16), 2)
    assert S16.dimension() == 1 and S16.hecke_matrix(31)[0, 0] == -8

    chi = primitive(32)
    K = chi.base_ring()
    t = K.gen()
    assert t**4 == -1 and chi(-1) == 1 and chi(5) == t
    [P] = [v for v in K.primes_above(3) if t**2+t-1 in v]
    assert P.norm() == 9 and t**(-2)+t**(-1)-1 not in P
    S = CuspForms(chi, 2)
    m = int(Gamma1(32).sturm_bound(2))
    assert S.dimension() == 3 and m == 128
    bas = S.q_echelon_basis(m+1)
    assert [[b[n] for n in range(1, 4)] for b in bas] == [[1,0,0], [0,1,0], [0,0,1]]
    # Rows of T31 in this basis use a_31, a_62 and a_93.
    T = matrix(K, [[b[31*n] for n in range(1, 4)] for b in bas])
    x = PolynomialRing(K, 'x').gen()
    h = x**3+(4*t**3-4*t-4)*x**2-8*x-64*t**3+64*t+96
    assert T.charpoly('x') == h and S.hecke_matrix(31).charpoly('x') == h
    assert h(-1) in P and h.derivative()(-1) not in P

    f = sum(bas)
    e = [-chi.bernoulli(2)/4]+[sum(d*chi(d) for d in divisors(n)) for n in range(1, m+1)]
    assert all(b[n].is_integral() for b in bas for n in range(m+1))
    assert min((f[n]-e[n]).valuation(P) for n in range(m+1)) == 1
    return dict(levels=[1, 2, 8, 16, 32], dimensions=[0, 0, 0, 1, 3],
                T31_at_16=-8, T31_at_32=[coeffs(c) for c in h.list()],
                matrix_at_32=[[coeffs(c) for c in row] for row in T.rows()],
                sturm=m, twice_constant=coeffs(2*e[0]),
                cusp_q1_to_q128=[coeffs(f[i]) for i in range(1, m+1)])


def report():
    level = check_prime(31)
    return dict(source_sha256=level['sha256'], classical=classical())


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    obj = report()
    DEST.mkdir(exist_ok=True)
    save_once(DEST/'congruence.json', obj)
    print(obj['classical']['dimensions'], obj['classical']['T31_at_32'])
    print("Sturm bound", obj['classical']['sturm'])
