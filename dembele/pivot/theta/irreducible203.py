"""The narrow class number, inertia patterns and Stickelberger test at 89."""
from math import factorial, gcd
from pathlib import Path

from sage.all import GF, PolynomialRing, ZZ, prime_range
from trace187 import save_once

P = 89
DEST = Path(__file__).resolve().parent.parent/'results/theta_d203'
GEN = {31: [1, 2, 0, -4, 0, 1], 97: [1, -12, -4, 19, 1, -8, 0, 1]}


def octic():
    x = PolynomialRing(ZZ, 'x').gen()
    return x**8-8*x**6+20*x**4-16*x**2+2


def class_bound():
    f = octic()
    assert f.discriminant() == 2**31 and f(-1) == -1
    sq = factorial(8)**2 * 2**31
    assert 111**2 * 8**16 < sq < 112**2 * 8**16
    small = []
    for p in prime_range(3, 112):
        d = next(d for d in (1, 2, 4, 8) if pow(int(p), d, 32) in (1, 31))
        if p**d <= 111:
            small.append((int(p), d))
    assert small == [(31, 1), (97, 1)]
    norms = {str(p): int(f.resultant(f.parent()(g))) for p, g in GEN.items()}
    assert all(abs(norms[str(p)]) == p for p in GEN)
    assert f(0) == 2
    return dict(bound_floor=111, odd_generator_norms=norms, unit_norm=-1)


def unit_patterns():
    f = octic().change_ring(GF(P))
    factors = list(f.factor())
    assert len(factors) == 2 and all(a.degree() == 4 and n == 1 for a, n in factors)
    K = GF(P**4, 'a', modulus=factors[0][0])
    B = f.change_ring(K).roots(multiplicities=False)
    assert len(set(B)) == 8
    products = [K.one()]
    for b in B:
        products += [v*(1+b)**2 for v in products]
    good = [i for i, v in enumerate(products) if v == 1]
    assert len(products) == 256 and good == [0, 255]
    return dict(tested=len(products), allowed_masks=good)


def stickelberger():
    # (3 - sigma_3) theta_m = sum floor(3a/m) sigma_a^(-1).
    # On the inverse cyclotomic quotient sigma_a^(-1) contributes a at 89.
    m = 32*P
    idx = {s*pow(3, i, 32) % 32: i for s in (-1, 1) for i in range(8)}
    assert len(idx) == 16
    coeff = [0]*8
    for a in range(1, m):
        if gcd(a, m) == 1:
            coeff[-idx[a % 32] % 8] += (3*a//m)*a
    coeff = [c % P for c in coeff]
    R = PolynomialRing(GF(P), 'z')
    B = R(coeff)
    C = R.gen()**8-1
    assert B.gcd(C) == 1
    values = [[int(a), int(B(a))] for a in C.roots(multiplicities=False)]
    assert len(values) == 8 and all(v for a, v in values)
    return dict(conductor=m, multiplier=3, coefficients=coeff, evaluations=sorted(values))


def report():
    return dict(class_number=class_bound(), inertia=unit_patterns(), annihilator=stickelberger())


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    DEST.mkdir(exist_ok=True)
    data = report()
    save_once(DEST/'check89.json', data)
    print(data)
