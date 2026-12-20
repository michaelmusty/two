"""Review check 5b: the released worker must reject a corrupted proof input.
Flip one bit in two records of each block (f, B, C, c, T) of input.bin and run the worker on the first two primes of
the list.  A run counts as rejected when the exit status is nonzero or the output is not the two primes.
Usage: python3 -B r08_negative.py WORKER_BINARY SCRATCH_DIR [seed]"""
import struct, sys, os, random, subprocess, hashlib
N = 257
worker, scratch = sys.argv[1], sys.argv[2]
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 196
here = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(here, '../results/theta_d196')
raw = open(os.path.join(D, 'cache/input.bin'), 'rb').read()
primes = open(os.path.join(D, 'primes.txt')).read().split()[:2]
pos = 0; spans = []
def rec():
    global pos
    (k,) = struct.unpack_from('<i', raw, pos); start = pos + 4; pos = start + abs(k)
    return (start, pos)
tri = N * (N + 1) // 2
blocks = {}
for name, count in (('polyf', 2 * (N + 1)), ('matb', 2 * tri), ('matc', 2 * tri), ('vecc', 4 * N), ('matt', 4 * tri)):
    blocks[name] = [rec() for _ in range(count)]
assert pos == len(raw)
def run(path):
    with open(path, 'rb') as fh:
        r = subprocess.run([worker] + primes, stdin=fh, capture_output=True)
    return r.returncode, r.stdout.decode().split()
rc, out = run(os.path.join(D, 'cache/input.bin'))
print('clean input: exit %d, output equals the two primes: %s' % (rc, out == primes))
assert rc == 0 and out == primes
rng = random.Random(seed); rejected = 0; total = 0
for name, recs in blocks.items():
    for trial in range(2):
        while True:
            a, b = rng.choice(recs)
            if b > a: break
        byte = rng.randrange(a, b); bit = rng.randrange(8)
        bad = bytearray(raw); bad[byte] ^= 1 << bit
        path = os.path.join(scratch, 'neg_%s_%d.bin' % (name, trial))
        open(path, 'wb').write(bad)
        rc, out = run(path); os.remove(path)
        ok = rc != 0 or out != primes
        total += 1; rejected += ok
        print('%s trial %d: flipped bit %d of byte %d -> exit %d, primes printed %d: %s' % (name, trial, bit, byte, rc, len(out), 'REJECTED' if ok else 'ACCEPTED (!)'))
print('rejected %d of %d corrupted inputs' % (rejected, total))
