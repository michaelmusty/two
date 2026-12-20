"""Review check 6: the 2-adic claims of field-d193.md section 5, by a method different from dyadic193.py and
eisenstein193.py.  The saved steps in dyadic.json are used only as a recipe for one polynomial b of degree 247.
For beta = b(x) in O_K[X]/(f) I compute the power sums Tr(beta^k), k <= 257, modulo 2^m exactly, then the
characteristic polynomial chi of beta by Newton's identities, and read everything off its Newton polygon:
  * chi = (Z - b(r)) * Q(Z); all 256 roots of Q have valuation 166 + 1/256, so Q is irreducible, K_2(x) is totally
    ramified of degree 256 over K_2 and t = beta / pi^166 is a uniformizer;
  * the different exponent is min_j (256 v(j q_j) + j - 1) for the Eisenstein polynomial of t.
Usage: sage -python -B r11_dyadic.py FAB_JSON"""
import json, sys, time, os
from sage.all import ZZ, PolynomialRing, binomial

t00 = time.time()
here = os.path.dirname(os.path.abspath(__file__))
fab = json.load(open(sys.argv[1]))
A = [ZZ(int(v, 16)) for v in fab['A']]; B = [ZZ(int(v, 16)) for v in fab['B']]
n = 257
m = 23000
M = ZZ(1) << m
R = PolynomialRing(ZZ, 'x')

# ---------------- scalar pair arithmetic: (a, b) = a + b*pi, pi^2 = 2 ----------------
def v2(a): return a.valuation(2) if a else 10**9
def val(z): return min(2 * v2(z[0]), 2 * v2(z[1]) + 1)
def smul(z, w, mod): return ((z[0] * w[0] + 2 * z[1] * w[1]) % mod, (z[0] * w[1] + z[1] * w[0]) % mod)
def sadd(z, w, mod): return ((z[0] + w[0]) % mod, (z[1] + w[1]) % mod)
def ssub(z, w, mod): return ((z[0] - w[0]) % mod, (z[1] - w[1]) % mod)
def shift(z, v):
    """z / pi^v for z divisible by pi^v (as integers; caller keeps track of precision)."""
    a, b = z
    if v % 2 == 0:
        h = v // 2; assert a % (1 << h) == 0 and b % (1 << h) == 0
        return (a >> h, b >> h)
    h = (v - 1) // 2; assert a % (1 << (h + 1)) == 0 and b % (1 << h) == 0
    return (b >> h, a >> (h + 1))
def sdiv(z, w, prec):
    """z / w modulo 2^(prec - ceil(v/2) - 1), v = val(w); z, w known modulo 2^prec, z divisible by pi^v."""
    v = val(w); assert v < 2 * prec - 4
    newp = prec - (v + 1) // 2 - 1; mod = ZZ(1) << newp
    u = shift((w[0] % (ZZ(1) << prec), w[1] % (ZZ(1) << prec)), v)
    assert u[0] % 2 == 1
    nrm = (u[0] * u[0] - 2 * u[1] * u[1]) % mod
    ni = nrm.inverse_mod(mod)
    ui = ((u[0] * ni) % mod, (-u[1] * ni) % mod)
    zz = shift((z[0] % (ZZ(1) << prec), z[1] % (ZZ(1) << prec)), v)
    return smul(zz, ui, mod), newp

# ---------------- the polynomial b from the saved recipe (coefficients reduced modulo 2^384 as in the recipe) -----
BITS = 384; MB = ZZ(1) << BITS
steps = json.load(open(os.path.join(here, '../results/theta_d193/dyadic.json')))['steps']
def ptimes(f, g):
    out = [(ZZ(0), ZZ(0))] * (len(f) + len(g) - 1)
    for i, c in enumerate(f):
        if c != (0, 0):
            for j, d in enumerate(g):
                if d != (0, 0): out[i + j] = sadd(out[i + j], smul(c, d, MB), MB)
    return out
def pipow(k): return (ZZ(0), ZZ(1) << (k // 2)) if k % 2 else (ZZ(1) << (k // 2), ZZ(0))
ONE = (ZZ(1), ZZ(0)); ZERO = (ZZ(0), ZZ(0))
phi = [ZERO, ONE]; basis = [[ONE]]
for row in steps:
    i, k, e = row['index'], row['power'], row['step']
    assert row['degree'] == len(basis) and len(phi) == len(basis) + 1
    t = [ONE]; new = []
    for j in range(e):
        new.extend(ptimes(t, g) for g in basis)
        t = ptimes(t, phi)
    if len(new) == 256: break
    for j, c in enumerate(basis[i]): t[j] = ssub(t[j], smul(pipow(k), c, MB), MB)
    phi = t; basis = new
bpoly = new[247]
assert len(new) == 256 and len(bpoly) == 248 and bpoly[-1] == ONE
print('recipe polynomial b: degree %d, monic; %.0fs' % (len(bpoly) - 1, time.time() - t00), flush=True)

# ---------------- polynomial pair arithmetic modulo 2^m ----------------
def red(p): return R([c % M for c in p.list()])
def pmul(u, v):
    a = u[0] * v[0]; c = u[1] * v[1]; mid = (u[0] + u[1]) * (v[0] + v[1]) - a - c
    return (red(a + 2 * c), red(mid))
def rev(p, d):
    l = p.list(); l = l + [0] * (d + 1 - len(l)); assert len(l) == d + 1
    return R(l[::-1])
f = (R([a % M for a in A]), R([b % M for b in B]))
rf = (rev(f[0], n), rev(f[1], n))
inv = (R(1), R(0)); k = 1
while k < 247:
    k = min(2 * k, 247)
    tt = pmul((rf[0].truncate(k), rf[1].truncate(k)), inv)
    tt = ((2 - tt[0]).truncate(k), (-tt[1]).truncate(k))
    inv = pmul(inv, tt); inv = (inv[0].truncate(k), inv[1].truncate(k))
chk = pmul((rf[0].truncate(247), rf[1].truncate(247)), inv)
assert chk[0].truncate(247) == 1 and chk[1].truncate(247) == 0
def modf(g):
    d = max(g[0].degree(), g[1].degree())
    if d < n: return g
    kq = d - n + 1
    q = pmul((rev(g[0], d).truncate(kq), rev(g[1], d).truncate(kq)), (inv[0].truncate(kq), inv[1].truncate(kq)))
    q = (rev(q[0].truncate(kq), kq - 1), rev(q[1].truncate(kq), kq - 1))
    qf = pmul(q, f)
    r = (red(g[0] - qf[0]), red(g[1] - qf[1]))
    assert r[0].degree() < n and r[1].degree() < n
    return r
bb = (R([c[0] for c in bpoly]), R([c[1] for c in bpoly]))

# power sums of the roots of f (no divisions): s_k = -(k f_{n-k} + sum_{i<k} f_{n-i} s_{k-i})
fc = [(A[j] % M, B[j] % M) for j in range(n + 1)]
s = [(ZZ(n), ZZ(0))]
for k in range(1, n):
    acc = ((k * fc[n - k][0]) % M, (k * fc[n - k][1]) % M)
    for i in range(1, k): acc = sadd(acc, smul(fc[n - i], s[k - i], M), M)
    s.append(((-acc[0]) % M, (-acc[1]) % M))
print('power sums of f done; %.0fs' % (time.time() - t00), flush=True)

# Tr(beta^k), k = 1..257
import pickle
cache = os.path.join(os.path.dirname(sys.argv[1]), 'traces_m%d.pickle' % m)
P = [None]; cur = (R(1), R(0))
if os.path.exists(cache):
    P = [None] + [(ZZ(a), ZZ(b)) for a, b in pickle.load(open(cache, 'rb'))]
    print('loaded cached traces', flush=True)
for k in range(1, n + 1) if len(P) == 1 else []:
    cur = modf(pmul(cur, bb))
    c0 = cur[0].list(); c1 = cur[1].list()
    c0 += [ZZ(0)] * (n - len(c0)); c1 += [ZZ(0)] * (n - len(c1))
    acc = (ZZ(0), ZZ(0))
    for j in range(n):
        if c0[j] or c1[j]: acc = sadd(acc, smul((c0[j], c1[j]), s[j], M), M)
    P.append(acc)
    if k % 32 == 0: print('  traces of beta^k: k = %d; %.0fs' % (k, time.time() - t00), flush=True)

if not os.path.exists(cache): pickle.dump([(int(a), int(b)) for a, b in P[1:]], open(cache, 'wb'))
# Newton: k e_k = sum_{i=1..k} (-1)^(i-1) e_{k-i} P_i
pr = m; e = [(ZZ(1), ZZ(0))]
for k in range(1, n + 1):
    mod = ZZ(1) << pr
    acc = (ZZ(0), ZZ(0))
    for i in range(1, k + 1):
        term = smul(e[k - i], P[i], mod)
        acc = sadd(acc, term, mod) if i % 2 == 1 else ssub(acc, term, mod)
    a = ZZ(k).valuation(2); odd = ZZ(k) >> a
    assert acc[0] % (1 << a) == 0 and acc[1] % (1 << a) == 0, 'Newton identity not divisible'
    pr -= a; mod = ZZ(1) << pr
    oi = odd.inverse_mod(mod)
    e.append((((acc[0] >> a) * oi) % mod, ((acc[1] >> a) * oi) % mod))
modc = ZZ(1) << pr
# chi(Z) = sum_j c_j Z^j, c_j = (-1)^(n-j) e_{n-j}
c = [((e[n - j][0] if (n - j) % 2 == 0 else -e[n - j][0]) % modc, (e[n - j][1] if (n - j) % 2 == 0 else -e[n - j][1]) % modc) for j in range(n + 1)]
print('characteristic polynomial of beta known modulo 2^%d (pi^%d); %.0fs' % (pr, 2 * pr, time.time() - t00), flush=True)
vc = [val(z) for z in c]
assert all(v < 2 * pr - 2 for v in vc), 'a coefficient vanishes to the working precision'
print('v(c_257) = %d, v(c_1) = %d (claim 256*166+1 = 42497), v(c_0) = %d' % (vc[257], vc[1], vc[0]))
ok = vc[257] == 0 and vc[1] == 42497 and all(256 * vc[j] > 42497 * (257 - j) for j in range(2, 257)) and 256 * vc[0] > 42497 * 257
gap = min(256 * vc[j] - 42497 * (257 - j) for j in range(2, 257))
print('Newton polygon of chi has the single edge from (1,42497) to (257,0) [slope -(166+1/256), length 256], all other points strictly above: %s (smallest margin %d/256)' % (ok, gap))
print('  => 256 roots of valuation 42497/256: the degree-256 factor is irreducible and totally ramified; t = beta/pi^166 is a uniformizer')

# the root r of f in K_2 and rho0 = b(r)
def horner(poly, z, mod):
    acc = (ZZ(0), ZZ(0))
    for cc in reversed(poly): acc = sadd(smul(acc, z, mod), (cc[0] % mod, cc[1] % mod), mod)
    return acc
fder = [((j * fc[j][0]) % M, (j * fc[j][1]) % M) for j in range(1, n + 1)]
q0, p0 = sdiv(((-fc[0][0]) % M, (-fc[0][1]) % M), fc[1], m)
r = q0
pr_r = m - 41; Mr = ZZ(1) << pr_r             # each quotient by f'(r) (valuation 80) is known modulo 2^(m-41)
for it in range(60):
    fr = horner(fc, r, M); dfr = horner(fder, r, M)
    if val(fr) >= 2 * m - 2: break                # r agrees with the true root modulo pi^(2m-82)
    assert val(dfr) == 80 and val(fr) > 160
    stp, pstep = sdiv(fr, dfr, m); assert pstep == pr_r
    r = ssub(r, stp, M)
assert val(horner(fc, r, M)) >= 2 * m - 2 and val(r) == 44
r = (r[0] % Mr, r[1] % Mr)
print('root r of f in K_2: v(r) = %d, v(f\'(r)) = %d, v(f(r)) >= %d after %d Newton steps' % (val(r), val(horner(fder, r, M)), 2 * m - 2, it))
mod2 = ZZ(1) << min(pr, pr_r); prq = min(pr, pr_r)
rho0 = horner(bpoly, (r[0] % mod2, r[1] % mod2), mod2)
print('v(b(r)) = %d  (must exceed 166 + 1/256); chi(b(r)) = 0 to working precision: %s' % (val(rho0), horner(c, rho0, mod2) == (0, 0)))
# Q = chi / (Z - rho0): q_256 = 1, q_{j-1} = c_j + rho0 q_j
q = [None] * 257; q[256] = (ZZ(1), ZZ(0))
for j in range(256, 0, -1): q[j - 1] = sadd((c[j][0] % mod2, c[j][1] % mod2), smul(rho0, q[j], mod2), mod2)
assert sadd((c[0][0] % mod2, c[0][1] % mod2), smul(rho0, q[0], mod2), mod2) == (0, 0)
# Eisenstein polynomial of t = beta/pi^166: qt_j = q_j / pi^(166 (256 - j))
qt = []; qprec = []
for j in range(257):
    sh = 166 * (256 - j)
    assert val(q[j]) >= sh + (1 if j < 256 else 0) and val(q[j]) < 2 * prq - 2, j
    qt.append(shift(q[j], sh)); qprec.append(2 * prq - sh - 2)
vq = [val(z) for z in qt]
print('Eisenstein: v(qt_0) = %d, min v(qt_j) for 0 < j < 256 = %d, qt_256 = 1; every qt_j known to at least pi^%d' % (vq[0], min(vq[1:256]), min(qprec)))
assert vq[0] == 1 and all(v >= 1 for v in vq[:256]) and qt[256] == (1, 0)
def vint(k): return 2 * ZZ(k).valuation(2)
terms = [(256 * (vq[j] + vint(j)) + j - 1, j) for j in range(1, 257)]
d, jmin = min(terms)
assert len(set(tt[0] % 256 for tt in terms)) == 256
print('different exponent v_T(Q\'(t)) = min_j (256 v(j qt_j) + j - 1) = %d, attained at j = %d (v(qt_j) = %d)' % (d, jmin, vq[jmin]))
print('  => relative discriminant exponent of T/K_2 = %d; absolute discriminant exponent of the degree-514 field = 3*257 + %d = %d' % (d, d, 3 * 257 + d))
# ramification polygon: w_j = min_{k>=j} (256 v(binom(k,j) qt_k) + k - j)
w = {}
for j in range(1, 257):
    w[j] = min(256 * (vq[k] + vint(binomial(k, j))) + k - j for k in range(j, 257))
hull = []
for j in range(1, 257):
    while len(hull) > 1:
        (x1, y1), (x2, y2) = hull[-2], hull[-1]
        if (w[j] - y2) * (x2 - x1) > (y2 - y1) * (j - x2): break
        hull.pop()
    hull.append((j, w[j]))
print('ramification polygon vertices:', hull)
# comparison with the saved Eisenstein polynomial (28 digits in pi)
sv = json.load(open(os.path.join(here, '../results/theta_d193/eisenstein.json')))
same = all((qt[j][0] - sv['coefficients'][j][0]) % (1 << 14) == 0 and (qt[j][1] - sv['coefficients'][j][1]) % (1 << 14) == 0 for j in range(257))
print('my Eisenstein polynomial agrees with the saved one modulo 2^14 in all 257 coefficients:', same)
# independent recomputation of the index: v(disc h) = v(disc f) - 2 v(h(r)), index = (v(disc h) - d)/2
print('consistency: v_pi(disc f) = 45184 (checked in r07), v(h(r)) = v(f\'(r)) = 80, so v(disc h) = %d and the index of O_K2[x] in O_T is (%d - %d)/2 = %s (saved: 21441)' % (45184 - 160, 45184 - 160, d, (45184 - 160 - d) / 2))
print('total time %.0fs' % (time.time() - t00))
