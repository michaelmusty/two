"""Second, independent implementation of the exact verification in h09_verify.gp (Python integers via gmpy2, no PARI).

Reads fAB.gp (f = sum (A[i] + B[i]*pi) T^i) and reduced_poly.gp (g, Psi) from the directory given as argument and checks

        F(Psi, g') = sum_{k=0}^{n} f_k Psi^k g'^(n-k) = 0     in  Z[pi][X]/(g),     pi^2 = 2.

As in h09, the sum is evaluated by halving the range of k,
        E(a, c) = sum_{a <= k < c} f_k Psi^(k-a) g'^(c-1-k) = E(a, b) g'^(c-b) + Psi^(b-a) E(b, c),   F = E(0, n+1).
Elements are pairs of coefficient lists (a0, a1) for a0 + pi*a1.  A product of two polynomials is one product of
integers (the coefficients are packed as signed digits in base 2^s, s large enough for the coefficients of the product;
checked against the schoolbook product on random examples at the start).  The reduction modulo the monic g is
synthetic division from the top (h09 uses a table of X^k mod g instead).  Options: --horner evaluates the sum by
Horner's rule, --schoolbook uses schoolbook products throughout (the first version; both only practical for small
examples).
Usage: sage -python -B h11_verify_gmp.py DIR [--horner] [--schoolbook]"""
import random, re, sys, time
import gmpy2
from gmpy2 import mpz

def load(path):
    out = {}
    for name, body in re.findall(r'(\w+)\s*=\s*\[([^\]]*)\]', open(path).read()):
        out[name] = [mpz(t) for t in body.split(',') if t.strip()]
    return out

d = sys.argv[1]
F = load(d + '/fAB.gp'); P = load(d + '/reduced_poly.gp')
A, B = F['A'], F['B']
g0, g1 = P['gU'], P['gV']
n = len(g0) - 1
assert len(A) == n + 1 == len(B) == len(g1) and A[n] == 1 and B[n] == 0 and g0[n] == 1 and g1[n] == 0
assert len(P['psiU']) <= n and len(P['psiV']) <= n
Z = mpz(0)
psi = (P['psiU'] + [Z] * n)[:n], (P['psiV'] + [Z] * n)[:n]
gd = ([k * g0[k] for k in range(1, n + 1)] + [Z])[:n], ([k * g1[k] for k in range(1, n + 1)] + [Z])[:n]

def bits(r):
    return max(max(abs(x).bit_length() for x in r[0]), max(abs(x).bit_length() for x in r[1]))

def pack(c, s):
    """sum of c[i] * 2^(s*i), by halving"""
    m = len(c)
    if m <= 8:
        v = mpz(0)
        for i in range(m - 1, -1, -1):
            v = (v << s) + c[i]
        return v
    h = m // 2
    return pack(c[:h], s) + (pack(c[h:], s) << (s * h))

def unpack(v, m, s):
    """the m signed digits c[i], |c[i]| < 2^(s-1), of v = sum c[i] * 2^(s*i)"""
    if m == 1:
        assert abs(v).bit_length() < s
        return [v]
    h = m // 2
    hi, lo = gmpy2.f_divmod_2exp(v, s * h)          # v = hi * 2^(s*h) + lo, 0 <= lo < 2^(s*h)
    if lo.bit_length() == s * h:                    # lo >= 2^(s*h - 1): the lower digits sum to lo - 2^(s*h)
        lo -= mpz(1) << (s * h); hi += 1
    return unpack(lo, h, s) + unpack(hi, m - h, s)

def mul0_packed(a, b):
    """unreduced product of two elements given by coefficient lists of length n; lists of length 2n - 1"""
    a0, a1 = a; b0, b1 = b
    s = bits(a) + bits(b) + n.bit_length() + 4      # the digits below are < 2^(s-1) in absolute value
    A0, A1, B0, B1 = pack(a0, s), pack(a1, s), pack(b0, s), pack(b1, s)
    return unpack(A0 * B0 + 2 * (A1 * B1), 2 * n - 1, s), unpack(A0 * B1 + A1 * B0, 2 * n - 1, s)

def mul0_school(a, b):
    """the same by the schoolbook method"""
    a0, a1 = a; b0, b1 = b
    c0 = [Z] * (2 * n - 1); c1 = [Z] * (2 * n - 1)
    nzb = [j for j in range(n) if b0[j] != 0 or b1[j] != 0]
    for i in range(n):
        x0, x1 = a0[i], a1[i]
        if x0 == 0 and x1 == 0:
            continue
        x1d = 2 * x1
        for j in nzb:
            y0, y1 = b0[j], b1[j]
            c0[i + j] += x0 * y0 + x1d * y1
            c1[i + j] += x0 * y1 + x1 * y0
    return c0, c1

def red(c):
    """reduce lists of length 2n - 1 modulo g = X^n + (lower terms)"""
    c0, c1 = list(c[0]), list(c[1])
    for k in range(2 * n - 2, n - 1, -1):
        t0, t1 = c0[k], c1[k]
        if t0 == 0 and t1 == 0:
            continue
        t1d = 2 * t1
        base = k - n
        for i in range(n):
            u0, u1 = g0[i], g1[i]
            c0[base + i] -= t0 * u0 + t1d * u1
            c1[base + i] -= t0 * u1 + t1 * u0
    return c0[:n], c1[:n]

def mul(a, b):
    return red(mul0(a, b))

mul0 = mul0_school if '--schoolbook' in sys.argv else mul0_packed
rnd = random.Random(20261220)
for trial in range(20):
    def rpol():
        return [mpz(rnd.choice([0, 1, -1]) * rnd.getrandbits(rnd.choice([1, 7, 64, 200, 1000]))) for i in range(n)]
    a = (rpol(), rpol()); b = (rpol(), rpol())
    if trial == 0:
        a = ([mpz(-1)] * n, [mpz(-1)] * n); b = ([mpz(1)] * n, [mpz(-1)] * n)
    assert mul0_packed(a, b) == mul0_school(a, b), 'packed product differs from the schoolbook product'
print('packed products agree with schoolbook products on 20 random examples')

t0 = time.time()
if '--horner' in sys.argv:
    one = [mpz(1)] + [Z] * (n - 1)
    R = (one[:], [Z] * n); Gp = (one[:], [Z] * n)
    for k in range(n - 1, -1, -1):
        Gp = mul(Gp, gd)
        R = mul(R, psi)
        a, b = A[k], B[k]
        R = ([R[0][i] + a * Gp[0][i] + 2 * b * Gp[1][i] for i in range(n)], [R[1][i] + a * Gp[1][i] + b * Gp[0][i] for i in range(n)])
else:
    cache = {(1, 1): psi, (2, 1): gd}
    def pw(i, m):
        if (i, m) not in cache:
            cache[(i, m)] = mul(pw(i, m // 2), pw(i, m - m // 2))
        return cache[(i, m)]
    def E(a, c):
        if c == a + 1:
            return [A[a]] + [Z] * (n - 1), [B[a]] + [Z] * (n - 1)
        b = (a + c) // 2
        u = mul0(E(a, b), pw(2, c - b)); v = mul0(E(b, c), pw(1, b - a))
        r = red(([x + y for x, y in zip(u[0], v[0])], [x + y for x, y in zip(u[1], v[1])]))
        if c - a >= 32:
            print('   E(%d, %d): coefficients up to %d bits, %d s' % (a, c, bits(r), time.time() - t0), flush=True)
        return r
    R = E(0, n + 1)
ok = all(x == 0 for x in R[0]) and all(x == 0 for x in R[1])
print("F(Psi, g') mod g = 0:", ok)
print('done, %d s' % (time.time() - t0))
sys.exit(0 if ok else 1)
