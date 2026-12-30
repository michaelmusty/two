"""D220 numerical certificates for the degree-514 field. Standard Python only."""
from fractions import Fraction as Q
from math import comb, factorial


def value(p, t):
    result = 0
    for c in reversed(p):
        result = result*t + c
    return result


def product(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i+j] += x*y
    return result


def gegenbauer():
    # Increasing powers, C_j^(256)(t) normalized to take value 1 at t=1.
    p = [[Q(1)], [Q(0), Q(1)]]
    for j in range(1, 63):
        row = [Q(0)] + [(2*j+512)*c for c in p[j]]
        for i, c in enumerate(p[j-1]):
            row[i] -= j*c
        p.append([c/(j+512) for c in row])
    # Compare with coefficients of (1 - 2tx + x^2)^(-256) in x.
    for j, row in enumerate(p):
        expected = [0] * (j+1)
        for k in range(j//2+1):
            a = (-1)**k * comb(j-k+255, 255) * comb(j-k, k) * 2**(j-2*k)
            expected[j-2*k] = Q(a, comb(j+511, 511))
        assert row == expected and sum(row) == 1
    print("All 64 normalized polynomials agree with the generating series")
    return p


def packing():
    s = Q(41, 100)
    p = gegenbauer()
    kernel = [Q(0)] * 32
    for j in range(32):
        h = comb(513+j, j) - (comb(511+j, j-2) if j >= 2 else 0)
        a = h*value(p[j], s)
        for i, c in enumerate(p[j]):
            kernel[i] += a*c
    g = product([-s, 1], product(kernel, kernel))
    assert len(g) == 64 and value(g, s) == 0 and sum(g) > 0

    # Exact expansion by descending degree. The sign check includes degree 0.
    residual = g.copy()
    coeff = [0] * 64
    for j in range(63, -1, -1):
        coeff[j] = residual[j]/p[j][j]
        for i, c in enumerate(p[j]):
            residual[i] -= coeff[j]*c
    assert not any(residual) and min(coeff) >= 0 and coeff[0] > 0
    assert sum(coeff) == sum(g)

    # Independent spherical average via even moments in dimension 514.
    moment = Q(1)
    average = g[0]
    for j in range(1, 32):
        moment *= Q(2*j-1, 514+2*j-2)
        average += g[2*j]*moment
    assert average == coeff[0]
    print("Degree 63, nonnegative coefficients", len(coeff),
          "positive", sum(c > 0 for c in coeff))
    print("Spherical average agrees with coefficient 0")
    return ((1-s)/2)**257 * sum(g)/average


def check_cutoff():
    d = 2920
    pi_lower = Q(314159, 100000)
    assert d > 2*1028
    # The squared lower bound avoids an approximation to sqrt(3).
    vol = Q(2**1455, 257)
    a = (pi_lower*d/4)**257 / (factorial(257)*vol*d)
    upper = packing()
    ratio_sq = 4*a**2 / (3*upper**2)
    assert ratio_sq > 1
    print("Squared density ratio using pi lower bound, times 10^6, floor",
          int(ratio_sq*10**6))
    print("Minimum T2 below", d)

    # Constant Laurent coefficient in the bound for the defining polynomial.
    numerator = sum(comb(257, 2*j) * (514+d)**(257-2*j) *
                    256**(2*j) * comb(2*j, j) for j in range(129))
    bits = (numerator // 514**257).bit_length()
    assert bits == 752 and numerator < (514**257 << bits)
    print("Maximum coefficient bits at most", bits)

    # Apply the previous portable inverse-residual bound.
    assert d*(1+Q(23, 2**22-1))**2 < Q(292004, 100)
    print("Dyadic squared length in either certified basis below 2920.04")


def check_pairs():
    # Fix the pair {0, infinity}. Label nonzero points by exponents mod 255.
    # The involution z -> gamma^k / z acts as i -> k-i on those labels.
    seen = set()
    for k in range(255):
        pairs = {(i, (k-i) % 255) for i in range(255) if i < (k-i) % 255}
        assert len(pairs) == 127 and seen.isdisjoint(pairs)
        seen.update(pairs)
    assert len(seen) == comb(255, 2)
    print("For one fixed pair, all", len(seen), "disjoint pairs occur once")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check_cutoff()
    check_pairs()
