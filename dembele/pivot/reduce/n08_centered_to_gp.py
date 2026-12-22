"""Writes the relative coefficients of one of the other session's centred equations in the form read by
n06_odd_order.gp and n07_odd_order_check.py: gU, gV with g = sum (gU[i] + gV[i]*pi) X^i, pi^2 = 2.

Input: a file centered.json of ../height (keys u, v: g constant term first; coefficients: N(g) = g*conj(g)).
The script checks that g is monic of degree 257 and that u^2 - 2 v^2 equals the saved absolute coefficients.
Usage: python3 -B n08_centered_to_gp.py CENTERED_JSON OUTPUT_GP"""
import hashlib, json, os, sys

sys.set_int_max_str_digits(0)
src, out = sys.argv[1], sys.argv[2]
raw = open(src, 'rb').read()
d = json.loads(raw)
u, v, c = [int(x) for x in d['u']], [int(x) for x in d['v']], [int(x) for x in d['coefficients']]
assert len(u) == len(v) == 258 and u[-1] == 1 and v[-1] == 0 and len(c) == 515
N = [0] * 515
for i in range(258):
    for j in range(258):
        N[i + j] += u[i] * u[j] - 2 * v[i] * v[j]
assert N == c
with open(out, 'w') as f:
    full = os.path.realpath(src)
    name = full[full.find('dembele/'):] if 'dembele/' in full else os.path.basename(src)
    f.write('\\\\ gU, gV of %s (sha256 %s), written by n08_centered_to_gp.py\n' % (name, hashlib.sha256(raw).hexdigest()))
    f.write('gU = [%s];\ngV = [%s];\n' % (', '.join(map(str, u)), ', '.join(map(str, v))))
print('g monic of degree 257, coefficients up to %d bits; N(g) equals the saved coefficients (up to %d bits); written %s'
      % (max(abs(x).bit_length() for x in u + v), max(abs(x).bit_length() for x in c), out))
