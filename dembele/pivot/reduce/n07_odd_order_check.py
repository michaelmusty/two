"""Second, independent check of the certificate written by n06_odd_order.gp (no PARI).

Reads DIR/reduced_poly.gp (g = sum (gU[i] + gV[i]*pi) X^i, pi^2 = 2) and the certificate with the integers r, s
(DIR/odd_order.json unless another path is given). Forms N = N(g) = a^2 - 2 b^2 in Z[X], compares it with
DIR/reduced_norm_poly.json when that file exists, and checks

  1. disc N = +-2^e M^2 with M odd; the discriminant is +-Res(N, N'), computed by FLINT (through Sage), and M is its
     odd square root,
  2. N(r) = 0 mod M; U = N/(X - r) mod M is formed by synthetic division (monic, degree deg N - 1),
  3. U^2 = s M U modulo (M^2, N).

Then gamma = U(alpha)/M satisfies (alpha - r) gamma in Z[alpha] and gamma^2 in s gamma + Z[alpha], so
Z[alpha] + Z gamma is a ring of index M over Z[alpha] and of discriminant +-2^e: the field of N is unramified at every
odd prime. The product U^2 is one product of integers (coefficients packed in base 2^w); the reduction modulo the
monic N is synthetic division from the top. Both are compared with schoolbook arithmetic on a random example first.
Usage: sage -python -B n07_odd_order_check.py DIR [CERTIFICATE]"""
import json, os, random, re, sys, time
import gmpy2
from gmpy2 import mpz
from sage.all import PolynomialRing, ZZ

sys.set_int_max_str_digits(0)


def square_mod(u, Nc, m2):
    """Coefficients (constant term first) of u^2 modulo the monic polynomial Nc and modulo the integer m2."""
    n = len(Nc) - 1
    w = 2 * max(int(x).bit_length() for x in u) + len(u).bit_length() + 2
    v = gmpy2.unpack(gmpy2.pack(u, w) ** 2, w)
    v = v + [mpz(0)] * (2 * len(u) - 1 - len(v))
    for k in range(len(v) - 1, n - 1, -1):
        c = v[k] % m2
        if c:
            for j in range(n):
                v[k - n + j] -= c * Nc[j]
    return [x % m2 for x in v[:n]]


def self_test():
    rnd = random.Random(1)
    n, m2 = 7, mpz(10 ** 40 + 9)
    Nc = [mpz(rnd.randrange(-10 ** 9, 10 ** 9)) for _ in range(n)] + [mpz(1)]
    u = [mpz(rnd.randrange(10 ** 20)) for _ in range(n)]
    v = [mpz(0)] * (2 * n - 1)
    for i in range(n):
        for j in range(n):
            v[i + j] += u[i] * u[j]
    for k in range(2 * n - 2, n - 1, -1):
        c = v[k]
        for j in range(n + 1):
            v[k - n + j] -= c * Nc[j]
    assert all(x == 0 for x in v[n:]) and [x % m2 for x in v[:n]] == square_mod(u, Nc, m2)


self_test()
d = sys.argv[1]
t0 = time.time()
P = dict((name, [mpz(t) for t in body.split(',') if t.strip()])
         for name, body in re.findall(r'(\w+)\s*=\s*\[([^\]]*)\]', open(d + '/reduced_poly.gp').read()))
gU, gV = P['gU'], P['gV']
assert len(gU) == len(gV) and gU[-1] == 1 and gV[-1] == 0
Nc = [mpz(0)] * (2 * len(gU) - 1)
for i in range(len(gU)):
    for j in range(len(gU)):
        Nc[i + j] += gU[i] * gU[j] - 2 * gV[i] * gV[j]
cert = json.load(open(sys.argv[2] if len(sys.argv) > 2 else d + '/odd_order.json'))
r, s = mpz(cert['r']), mpz(cert['s'])
n = len(Nc) - 1
assert Nc[n] == 1 and n == cert['degree']
print('N = N(g) of degree %d, coefficients up to %d bits' % (n, max(abs(c).bit_length() for c in Nc)))
if os.path.exists(d + '/reduced_norm_poly.json'):
    saved = [mpz(c) for c in json.load(open(d + '/reduced_norm_poly.json'))['coefficients']]
    print('   equal to the saved reduced_norm_poly.json: %s' % (saved == Nc))
    assert saved == Nc

# Sage's discriminant() of an integer polynomial calls NTL, which stops at this size; the resultant is FLINT's.
NP = PolynomialRing(ZZ, 'x')([int(c) for c in Nc])
D = mpz((-1) ** (n * (n - 1) // 2) * NP.resultant(NP.derivative()))
sign = 1 if D > 0 else -1
e = gmpy2.bit_scan1(abs(D))
od = abs(D) >> e
M, exact = gmpy2.iroot(od, 2)
ok1 = bool(exact) and M % 2 == 1 and sign * (mpz(1) << e) * M * M == D
ok1 = ok1 and e == cert['disc_two_exponent'] and sign == cert['disc_sign'] and M.bit_length() == cert['M_bits']
print('1. disc N = %s2^%d M^2 with M odd of %d bits, as in the certificate: %s  (%.0f s)' % ('-' if sign < 0 else '', e, M.bit_length(), ok1, time.time() - t0))

t0 = time.time()
u = [mpz(0)] * n
u[n - 1] = mpz(1)
for k in range(n - 1, 0, -1):
    u[k - 1] = (Nc[k] + r * u[k]) % M
ok2 = 0 <= r < M and (Nc[0] + r * u[0]) % M == 0
print('2. r of %d bits with N(r) = 0 mod M; U monic of degree %d: %s' % (r.bit_length(), n - 1, ok2))

M2 = M * M
S = square_mod(u, Nc, M2)
ok3 = 0 <= s < M and all(x % M == 0 for x in S) and all((x // M - s * y) % M == 0 for x, y in zip(S, u))
print('3. s of %d bits with U^2 = s M U modulo (M^2, N): %s  (%.0f s)' % (s.bit_length(), ok3, time.time() - t0))
if ok1 and ok2 and ok3:
    print('PASS: Z[alpha] + Z U(alpha)/M is a ring of index M over Z[alpha]; its discriminant is %s2^%d' % ('-' if sign < 0 else '', e))
else:
    print('FAIL')
    sys.exit(1)
