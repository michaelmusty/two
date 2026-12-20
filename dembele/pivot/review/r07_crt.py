"""Review check 3b: CRT of my own residues for D = disc(f) and J = S_1 over Z[sqrt2], then the tests
used in D193 section 2. Usage: sage -python -B r07_crt.py RESDIR"""
import sys, glob, hashlib, json, time
import gmpy2 as g
from gmpy2 import mpz

resdir = sys.argv[1]
B = 407 * 257 * 256 + 18 * 513          # bound of D193 section 3: w(D), w(J) <= 2^B
rows = []
for fn in sorted(glob.glob(resdir + '/chunk_*.txt')):
    for line in open(fn):
        t = line.split()
        assert len(t) == 6
        rows.append(tuple(int(x) for x in t))
ps = [r[0] for r in rows]
assert len(set(ps)) == len(ps)
assert all(2**62 < p < 2**63 and p % 8 in (1, 7) for p in ps)
t0 = time.time()
assert all(g.is_prime(p, 30) for p in ps)       # second primality test (GMP), in addition to PARI's forprime
assert all((r[1] * r[1] - 2) % r[0] == 0 for r in rows)
print('primes', len(ps), ' range', min(ps), max(ps), ' primality recheck %.0fs' % (time.time() - t0))

def tree(items):
    # items: list of (modulus, [residues]); balanced product-tree CRT
    while len(items) > 1:
        nxt = []
        for i in range(0, len(items) - 1, 2):
            (m, u), (n, v) = items[i], items[i + 1]
            s = g.invert(m, n)
            nxt.append((m * n, [a + m * ((b - a) * s % n) for a, b in zip(u, v)]))
        if len(items) % 2: nxt.append(items[-1])
        items = nxt
    return items[0]

t0 = time.time()
M, vals = tree([(mpz(r[0]), [mpz(x) for x in r[2:]]) for r in rows])
vals = [v if 2 * v <= M else v - M for v in vals]
print('CRT done %.0fs; modulus bits %d; need > B+1 = %d: %s' % (time.time() - t0, M.bit_length(), B + 1, M.bit_length() > B + 2))
aD, bD, aJ, bJ = vals
bits = [abs(v).bit_length() for v in vals]
print('coordinate bits (aD, bD, aJ, bJ):', bits)
print('all coordinates below 2^B, margin to modulus bits:', all(b <= B for b in bits), M.bit_length() - max(bits))
assert M.bit_length() > B + 2
# sanity: a second, independent residue check on a held-out subset is done in r08 (their primes).

def dg(x): return hashlib.sha256(hex(x).encode('ascii')).hexdigest()
mine = [dg(int(v)) for v in vals]
rec = json.load(open('../results/theta_d193/discriminant.json'))
print('recorded coordinate bits        :', rec['coordinate_bits'])
print('sha256(hex) equal to recorded   :', [a == b for a, b in zip(mine, rec['coordinate_sha256'])])

# D nonzero and a square in Z[sqrt2]
assert aD != 0 or bD != 0
nD = aD * aD - 2 * bD * bD
nJ = aJ * aJ - 2 * bJ * bJ
print('N(D) sign', g.sign(nD), ' N(J) sign', g.sign(nJ))
m = g.isqrt(abs(nD))
print('N(D) is a perfect square:', nD > 0 and m * m == nD)
found = None
for sgn in (1, -1):
    z = aD + sgn * m
    if z > 0 and z % 2 == 0 and g.is_square(z // 2):
        u = g.isqrt(z // 2)
        if u != 0 and bD % (2 * u) == 0:
            v = bD // (2 * u)
            if u * u + 2 * v * v == aD and 2 * u * v == bD:
                found = (u, v)
print('D = (u + v sqrt2)^2 with integers u, v:', found is not None)
if found:
    u, v = found
    print('  bits of u, v:', u.bit_length(), abs(v).bit_length(), ' sha256 match recorded:', [dg(int(u)) == rec['square_root_sha256'][0], dg(int(v)) == rec['square_root_sha256'][1]],
          ' (or with signs flipped:', [dg(int(-u)) == rec['square_root_sha256'][0], dg(int(-v)) == rec['square_root_sha256'][1]], ')')
v2 = lambda x: int(g.bit_scan1(abs(x)))
print('v2(N D) =', v2(nD), ' v2(N J) =', v2(nJ), ' (claimed 45184, 44847)')
t0 = time.time()
c = g.gcd(nD, nJ)
print('gcd(|N D|, |N J|) = 2^%d exactly: %s   (%.0fs)' % (c.bit_length() - 1, c == mpz(1) << (c.bit_length() - 1), time.time() - t0))
oddD = abs(nD) >> v2(nD)
print('odd part of |N D| has %d bits; is it 1? %s' % (oddD.bit_length(), oddD == 1))
import pickle
pickle.dump([int(x) for x in (aD, bD, aJ, bJ)], open(resdir + '/../DJ.pickle', 'wb'))
