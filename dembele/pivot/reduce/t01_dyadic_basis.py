"""Local integral basis at pi = sqrt(2), from the other session's routine (dembele/pivot/theta/dyadic193.py, imported
read-only).  f = (X - r) * h over Z_2[pi], v(r) = 44; `solve` returns for the degree-256 factor h polynomials b_m of
degree m with valuations v_m (all different modulo 1), so that b_m(theta)/pi^floor(v_m) is an integral basis there.
Writes OUT/dyadic_basis.gp with everything modulo 2^384:  DR = root r, DH = h, DB = list of b_m, DV = list of v_m.
Usage: python3 -B t01_dyadic_basis.py OUTDIR"""
import sys, os, time
from fractions import Fraction as Q
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'theta'))
sys.dont_write_bytecode = True
import dyadic193 as dy
from discriminant193 import integral

t0 = time.time()
_, poly = integral()
f = [(int(a % dy.M), int(b % dy.M)) for a, b in poly]
h = dy.isolate(f)
assert len(h) == 257 and h[-1] == dy.ONE
r = dy.sub(h[255], f[256])                 # f = (X - r) h  =>  f_256 = h_255 - r
# check f = (X - r) h modulo 2^384
prod = [dy.ZERO] * 258
for i, c in enumerate(h):
    prod[i + 1] = dy.add(prod[i + 1], c)
    prod[i] = dy.sub(prod[i], dy.mul(r, c))
assert prod == f and dy.val(r) == 44
log, basis = dy.solve(h)
assert len(basis) == 256 and sorted(len(b) - 1 for b, v in basis) == list(range(256))
basis.sort(key=lambda bv: len(bv[0]))
assert all(b[-1] == dy.ONE for b, v in basis)
index = sum(int(v) for b, v in basis)
print('index', index, ' max floor(v)', max(int(v) for b, v in basis), ' steps', len(log), ' seconds', round(time.time() - t0, 1))
def pol(p): return '[' + ','.join('[%d,%d]' % c for c in p) + ']'
out = sys.argv[1]
with open(os.path.join(out, 'dyadic_basis.gp'), 'w') as fh:
    fh.write('DBITS=%d;\n' % dy.BITS)
    fh.write('DR=[%d,%d];\n' % r)
    fh.write('DH=' + pol(h) + ';\n')
    fh.write('DB=[' + ','.join(pol(b) for b, v in basis) + '];\n')
    fh.write('DV=[' + ','.join('%d/%d' % (v.numerator, v.denominator) for b, v in basis) + '];\n')
print('written', os.path.getsize(os.path.join(out, 'dyadic_basis.gp')), 'bytes')
