"""Review check 1-2: rebuild f and H from the saved degree-257 file; factor mod the primes of D193.
Written independently of the other session's scripts. Run: sage -python -B r01_polys.py"""
import json, hashlib, sys, time
from sage.all import ZZ, QQ, GF, PolynomialRing, factor, Integer, gcd, lcm, pari

R = '../results/'
raw = open(R + 'theta_d191/polynomial257.json', 'rb').read()
print('sha256(polynomial257.json) =', hashlib.sha256(raw).hexdigest())
d = json.loads(raw)
C = d['coefficients']
assert len(C) == 258
P = [(ZZ(int(a, 16)), ZZ(int(b, 16)), ZZ(int(den, 16))) for a, b, den in C]
assert P[257] == (1, 0, 1), 'not monic'
assert all(t[2] > 0 for t in P)

s = ZZ(2)**31 * ZZ(3)**24 * (ZZ(7) * 701 * 2459 * 14423 * 1783867 * 5620469)**4
print('s =', s)
print('s == 4*scale in file:', s == 4 * ZZ(d['scale']))
for q in (7, 701, 2459, 14423, 1783867, 5620469):
    assert ZZ(q).is_prime()

# f(X) = s^257 P(X/s): coefficient of X^j is s^(257-j) * P_j
A, B = [], []
for j, (a, b, den) in enumerate(P):
    m = s**(257 - j)
    assert m % den == 0, ('denominator does not divide', j)
    A.append(a * (m // den)); B.append(b * (m // den))
assert A[257] == 1 and B[257] == 0
degB = max(j for j in range(258) if B[j] != 0)
print('f = A + sqrt2*B integral, deg A = 257, deg B =', degB)
# weight bound w(f_{n-i}) <= 2^(407 i)
worst = max((abs(A[257 - i]) + 2 * abs(B[257 - i])).nbits() - 407 * i for i in range(1, 258))
print('max over i of bits(w(f_{n-i})) - 407 i =', worst, '(bound w <= 2^(407 i) holds iff w < 2^(407i)+1; need <= 0 or exact power)')
ok = all(abs(A[257 - i]) + 2 * abs(B[257 - i]) <= ZZ(2)**(407 * i) for i in range(1, 258))
print('w(f_{n-i}) <= 2^(407 i) for all i:', ok)
print('bits of largest |A_j|, |B_j|:', max(abs(x).nbits() for x in A), max(abs(x).nbits() for x in B))

Zx = PolynomialRing(ZZ, 'X')
fA, fB = Zx(A), Zx(B)
H = fA * fA - 2 * fB * fB
raw2 = open(R + 'theta_d193/polynomial514.json', 'rb').read()
print('sha256(polynomial514.json) =', hashlib.sha256(raw2).hexdigest())
d2 = json.loads(raw2)
H2 = Zx([ZZ(int(x, 16)) for x in d2['coefficients']])
print('H = A^2 - 2 B^2 equals saved degree-514 polynomial:', H == H2, '; monic:', H.is_monic(), '; degree', H.degree())
print('max coefficient bits of H:', max(abs(c).nbits() for c in H.list()))

def red(p, r):
    F = GF(p)
    return PolynomialRing(F, 'x')([F(a) + F(r) * F(b) for a, b in zip(A, B)])

def degs(fp):
    fac = fp.factor()
    return sorted([(g.degree(), e) for g, e in fac])

for p, r in [(31, 23), (31, 8), (97, 14), (97, 83), (673, 283), (673, 673 - 283)]:
    assert (r * r - 2) % p == 0
    t = time.time(); fp = red(p, r)
    dd = degs(fp)
    summary = {}
    for dg, e in dd:
        summary[(dg, e)] = summary.get((dg, e), 0) + 1
    print('p=%d sqrt2=%d  (degree,mult):count ->' % (p, r), summary, ' squarefree:', all(e == 1 for _, e in dd), ' %.1fs' % (time.time() - t))

# p = 3 inert: residue field F_9
F9 = GF(9, 'u', modulus=PolynomialRing(GF(3), 'y')([-2, 0, 1]))
u = F9.gen(); assert u * u == 2
f9 = PolynomialRing(F9, 'x')([F9(a) + u * F9(b) for a, b in zip(A, B)])
dd = degs(f9); summary = {}
for dg, e in dd:
    summary[(dg, e)] = summary.get((dg, e), 0) + 1
print('p=3 (F_9)  (degree,mult):count ->', summary, ' squarefree:', all(e == 1 for _, e in dd))

# second opinion with PARI factormod at the two primes above 31 and at 673
for p, r in [(31, 23), (31, 8), (673, 283)]:
    v = pari('Pol')( [ (a + r * b) % p for a, b in zip(A, B) ][::-1] )
    fm = pari.factormod(v, p)
    dl = sorted(int(pari.poldegree(fm[0][i])) for i in range(len(fm[0])))
    ex = sorted(set(int(fm[1][i]) for i in range(len(fm[1]))))
    cnt = {}
    for x in dl: cnt[x] = cnt.get(x, 0) + 1
    print('PARI factormod p=%d sqrt2=%d degrees:' % (p, r), cnt, 'exponents', ex)
