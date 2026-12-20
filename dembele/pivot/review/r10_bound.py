"""Review check 8b: recompute the height bound of group-d196.md section 3 from the proof input with my own
parser, check the prime list and the 815 receipts. Usage: python3 -B r10_bound.py [SCRATCH_DIR]"""
import json, struct, os, hashlib, subprocess, sys, tempfile
SCRATCH = sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp()
N = 257
here = os.path.dirname(os.path.abspath(__file__))
D196 = os.path.join(here, '../results/theta_d196')
raw = open(os.path.join(D196, 'cache/input.bin'), 'rb').read()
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
cv = [tuple(nxt() for _ in range(4)) for _ in range(N)]
Tu = [tuple(nxt() for _ in range(4)) for _ in range(tri)]
assert pos == len(raw)
w2 = lambda t: abs(t[0]) + 2 * abs(t[1])
w4 = lambda t: abs(t[0]) + 2 * abs(t[1]) + 2 * abs(t[2]) + 4 * abs(t[3])
M = 1 << 408
# hypotheses on f
assert f[N] == (1, 0) and all(w2(f[N - j]) <= 1 << (407 * j) for j in range(1, N + 1))
assert sum(w2(f[i]) * M**i for i in range(N)) < M**N
def full(U, wt):
    A = [[0] * N for _ in range(N)]; k = 0
    for i in range(N):
        for j in range(i, N):
            A[i][j] = A[j][i] = wt(U[k]); k += 1
    return A
wB, wC = full(Bu, w2), full(Cu, w2)
H = 1
for i in range(N):
    H *= M * wB[i][0] + sum(M * wB[i][j] + 4 * wC[i][j] for j in range(N))
Dd = H // M**N
A = N * (H // M)
Wf = sum(i * w2(f[i]) * M**(i - 1) for i in range(1, N + 1))
U = A * A * max(map(w4, Tu))
V = Dd * Dd * Wf * Wf * A * max(map(w4, cv))
bound = 2 * M * (U**3 + V**2)
rec = json.load(open(os.path.join(D196, 'bound.json')))
print('my bound: bits(H)=%d bits(D)=%d bits(A)=%d bits(U)=%d bits(V)=%d  bound < 2^%d' % (H.bit_length(), Dd.bit_length(), A.bit_length(), U.bit_length(), V.bit_length(), bound.bit_length()))
print('recorded: pencil %d det %d adjugate %d pair %d single %d bound %d' % (rec['pencil_bits'], rec['det_bits'], rec['adjugate_bits'], rec['pair_bits'], rec['single_bits'], rec['bound_bits']))
# primes
txt = open(os.path.join(D196, 'primes.txt'), 'rb').read()
print('primes.txt sha256 matches bound.json:', hashlib.sha256(txt).hexdigest() == rec['primes_sha256'])
primes = [int(x) for x in txt.split()]
assert len(primes) == 52160 and all(a < b for a, b in zip(primes, primes[1:]))
assert all((1 << 60) < p < (1 << 61) and p % 3072 == 1 for p in primes)
prodbits = 1
import math
P = math.prod(primes)
print('primes: %d distinct increasing, all in (2^60, 2^61), all = 1 mod 3072; product has %d bits; exceeds bound: %s' % (len(primes), P.bit_length(), P > bound))
plfile = os.path.join(SCRATCH, 'primes196.gp')
open(plfile, 'w').write('pl=[' + ','.join(map(str, primes)) + '];\n')
out = subprocess.run(['gp', '-q', '-s', '1G'], input='read("%s"); print(sum(i=1,#pl,isprime(pl[i])));' % plfile, capture_output=True, text=True).stdout.strip()
print('PARI isprime (proved) true for', out, 'of', len(primes))
# receipts
ver = json.load(open(os.path.join(D196, 'verified.json')))
rel = hashlib.sha256(open(os.path.join(D196, 'release.json'), 'rb').read()).hexdigest()
rel_cache = hashlib.sha256(open(os.path.join(D196, 'cache/release.json'), 'rb').read()).hexdigest()
print('release binding in verified.json equals sha256(release.json):', ver['release'] == rel == rel_cache)
relj = json.load(open(os.path.join(D196, 'release.json')))
for name, h in relj.items():
    p = os.path.join(D196, 'cache', name)
    print('   release file', name, 'hash ok:', hashlib.sha256(open(p, 'rb').read()).hexdigest() == h)
print('   cubic196.c in theta/ equals released worker:', hashlib.sha256(open(os.path.join(here, '../theta/cubic196.c'), 'rb').read()).hexdigest() == relj['cubic196.c'])
seen = set(); ok = True
for row in ver['packets']:
    i = row['group']; part = primes[64 * i: 64 * i + 64]
    t = ''.join('%d\n' % p for p in part).encode()
    ok &= (i not in seen and row['count'] == 64 and row['first'] == part[0] and row['last'] == part[-1]
           and row['stdout_sha256'] == hashlib.sha256(t).hexdigest() and row['binding'] == rel)
    seen.add(i)
print('receipts in verified.json: %d packets, groups cover 0..814 exactly once: %s, all consistent with the prime list: %s' % (len(ver['packets']), seen == set(range(815)), ok))
rem = os.path.join(D196, 'cache/remote')
files = sorted(x for x in os.listdir(rem) if x.endswith('.json'))
same = all(json.load(open(os.path.join(rem, x))) == ver['packets'][int(x[:4])] for x in files) if len(files) == 815 else None
print('receipt files copied from Chatelet: %d, identical to verified.json entries: %s' % (len(files), same))
