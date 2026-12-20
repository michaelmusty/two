"""Write the integral coefficients A, B of f = A + sqrt2*B (constant first) as a gp-readable file.
Usage: sage -python -B r02_export.py OUTDIR"""
import json, sys
from sage.all import ZZ
out = sys.argv[1]
d = json.loads(open('../results/theta_d191/polynomial257.json', 'rb').read())
s = ZZ(2)**31 * ZZ(3)**24 * (ZZ(7) * 701 * 2459 * 14423 * 1783867 * 5620469)**4
A, B = [], []
for j, (a, b, den) in enumerate(d['coefficients']):
    a, b, den = ZZ(int(a, 16)), ZZ(int(b, 16)), ZZ(int(den, 16))
    m = s**(257 - j); assert m % den == 0
    A.append(a * (m // den)); B.append(b * (m // den))
with open(out + '/fAB.gp', 'w') as fh:
    fh.write('A=[' + ','.join(str(x) for x in A) + '];\n')
    fh.write('B=[' + ','.join(str(x) for x in B) + '];\n')
with open(out + '/fAB.json', 'w') as fh:
    json.dump({'A': [hex(int(x)) for x in A], 'B': [hex(int(x)) for x in B]}, fh)
print('wrote', out)
