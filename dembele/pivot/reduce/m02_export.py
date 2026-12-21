"""Export f, B, C of the D196 proof input (exact, over Z[sqrt2]) in a gp-readable form.
B = Gram matrix Tr(l_i l_j) and C = Tr((theta/4) l_i l_j) for l = (1, theta/4, (s/4)^2 h_b), by basis195.coefficients().
Usage: python3 -B m02_export.py OUTDIR"""
import struct, sys, os
N = 257
here = os.path.dirname(os.path.abspath(__file__))
raw = open(os.path.join(here, '../results/theta_d196/cache/input.bin'), 'rb').read()
pos = 0
def nxt():
    global pos
    (k,) = struct.unpack_from('<i', raw, pos); pos += 4
    v = int.from_bytes(raw[pos:pos + abs(k)], 'little'); pos += abs(k)
    return -v if k < 0 else v
tri = N * (N + 1) // 2
fz = [(nxt(), nxt()) for _ in range(N + 1)]
Bu = [(nxt(), nxt()) for _ in range(tri)]
Cu = [(nxt(), nxt()) for _ in range(tri)]
out = sys.argv[1]
with open(os.path.join(out, 'BC.gp'), 'w') as fh:
    for name, data in (('Bx', [x for x, y in Bu]), ('By', [y for x, y in Bu]), ('Cx', [x for x, y in Cu]), ('Cy', [y for x, y in Cu])):
        fh.write(name + '=[' + ','.join(map(str, data)) + '];\n')
print('B entries: max bits', max(max(abs(x).bit_length(), abs(y).bit_length()) for x, y in Bu),
      ' C entries: max bits', max(max(abs(x).bit_length(), abs(y).bit_length()) for x, y in Cu))
print('B[0][0..3] =', Bu[0], Bu[1][0].bit_length(), Bu[2][0].bit_length(), Bu[3][0].bit_length())
# row degree pattern: bits of diagonal entries
k = 0; diag = []
for i in range(N):
    diag.append(max(abs(Bu[k][0]).bit_length(), abs(Bu[k][1]).bit_length())); k += N - i
print('bits of diagonal of B: first', diag[:4], ' min/max of the rest', min(diag[2:]), max(diag[2:]))
