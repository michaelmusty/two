"""Review check 8: parse the D196 proof input (format as described in group-d196.md section 2),
compare its f with the f rebuilt from polynomial257.json, and write residues of f, B, C, c, T
modulo chosen primes for the independent PARI check r06_cubic.gp.
Usage: python3 -B r05_reduce.py OUTDIR [n_random] [seed_hex]"""
import json, struct, sys, os, hashlib, random
from math import gcd

N = 257
out = sys.argv[1]
nrand = int(sys.argv[2]) if len(sys.argv) > 2 else 3
here = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(here, '../results/theta_d196/cache/input.bin')
raw = open(path, 'rb').read()
print('sha256(input.bin) =', hashlib.sha256(raw).hexdigest(), len(raw), 'bytes')
pos = 0
def nxt():
    global pos
    (k,) = struct.unpack_from('<i', raw, pos); pos += 4
    v = int.from_bytes(raw[pos:pos + abs(k)], 'little'); pos += abs(k)
    return -v if k < 0 else v
tri = N * (N + 1) // 2
f = [(nxt(), nxt()) for _ in range(N + 1)]
Bu = [(nxt(), nxt()) for _ in range(tri)]
Cu = [(nxt(), nxt()) for _ in range(tri)]
cv = [(nxt(), nxt(), nxt(), nxt()) for _ in range(N)]   # c has coordinates in Z[sqrt2, omega]
Tu = [(nxt(), nxt(), nxt(), nxt()) for _ in range(tri)]
assert pos == len(raw), ('trailing bytes', pos, len(raw))
print('parsed: f', len(f), 'B', len(Bu), 'C', len(Cu), 'c', len(cv), 'T', len(Tu))
print('max bits: f %d, B %d, C %d, c %d, T %d' % tuple(max(abs(x).bit_length() for t in L for x in t) for L in (f, Bu, Cu, cv, Tu)))

# compare f with the polynomial rebuilt from polynomial257.json (r02_export.py output)
ref = json.load(open(os.path.join(out, 'fAB.json')))
A = [int(x, 16) for x in ref['A']]; Bc = [int(x, 16) for x in ref['B']]
print('f in input.bin equals f = s^257 P(X/s):', f == list(zip(A, Bc)))

def full(U, emb):
    M = [[0] * N for _ in range(N)]
    k = 0
    for i in range(N):
        for j in range(i, N):
            M[i][j] = M[j][i] = emb(U[k]); k += 1
    return M

def sqrt_mod(a, p):
    # Tonelli-Shanks
    a %= p
    assert pow(a, (p - 1) // 2, p) == 1
    q, s = p - 1, 0
    while q % 2 == 0: q //= 2; s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1: z += 1
    m, c, t, r = s, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1: t2 = t2 * t2 % p; i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c, t, r = i, b * b % p, t * b * b % p, r * b % p
    assert r * r % p == a
    return r

def is_prime(n):
    if n < 2: return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0: return n == q
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):   # deterministic below 3.3e24
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

def write_case(tag, p, r, w):
    assert (r * r - 2) % p == 0 and (w * w + w + 1) % p == 0
    e2 = lambda t: (t[0] + r * t[1]) % p
    e4 = lambda t: (t[0] + r * t[1] + w * t[2] + r * w % p * t[3]) % p
    Bm, Cm, Tm = full(Bu, e2), full(Cu, e2), full(Tu, e4)
    fn = os.path.join(out, 'case_%s.gp' % tag)
    mat = lambda M: '[' + ';'.join(','.join(map(str, row)) for row in M) + ']'
    with open(fn, 'w') as fh:
        fh.write('p=%d; r2=%d; om=%d;\n' % (p, r, w))
        fh.write('fv=[' + ','.join(str(e2(t)) for t in f) + '];\n')
        fh.write('cv=[' + ','.join(str(e4(t)) for t in cv) + '];\n')
        fh.write('Bm=' + mat(Bm) + ';\nCm=' + mat(Cm) + ';\nTm=' + mat(Tm) + ';\n')
    return fn

cases = []
# (a) the witness prime of the proof
cases.append(('w673', 673, 283, 255))
# (b) fresh random 63-bit primes, p = 1 or 7 mod 8 and 1 mod 3, seeded from os.urandom (seed recorded)
seed = sys.argv[3] if len(sys.argv) > 3 else os.urandom(16).hex()
print('random seed', seed)
rng = random.Random(int(seed, 16))
fresh = []
while len(fresh) < nrand:
    p = rng.randrange(2**62, 2**63) | 1
    if p % 3 == 1 and p % 8 in (1, 7) and is_prime(p): fresh.append(p)
theirs = [int(x) for x in open(os.path.join(here, '../results/theta_d196/primes.txt')).read().split()]
assert len(theirs) == len(set(theirs)) == 52160
pick = [theirs[0], theirs[rng.randrange(len(theirs))], theirs[-1]]
for kind, plist in (('fresh', fresh), ('list', pick)):
    for idx, p in enumerate(plist):
        r = sqrt_mod(2, p); w = (sqrt_mod(p - 3, p) - 1) * pow(2, -1, p) % p
        embs = [(r, w), (p - r, w), (r, (w * w) % p), (p - r, (w * w) % p)]
        for e, (rr, ww) in enumerate(embs):
            if kind == 'list' and idx > 0 and e > 1: continue   # fewer embeddings for the extra list primes
            cases.append(('%s%d_e%d' % (kind, idx, e), p, rr, ww))
for tag, p, r, w in cases:
    print('case', tag, p, r, w, write_case(tag, p, r, w))
json.dump({'seed': seed, 'cases': cases}, open(os.path.join(out, 'cases.json'), 'w'))
