"""Check the eigenlines, their scalar action and the mod-eight calculation."""
import json
from unittest import TestCase
from sage.all import GF, Integers, matrix, vector
from pairing import gram, isotropic, mul, times, vector as join
from tate212 import DEST, G, R, Z, input_polynomial, logs, read, report


class TateTests(TestCase):
    def test_replay(self):
        self.assertEqual(report(), json.loads((DEST/'pairing.json').read_bytes()))

    def test_direct(self):
        W,T = read(logs(False))
        pair = gram()
        rays = []
        def bits(v):
            return vector(GF(2), [(v >> j) & 1 for j in range(16)])
        for m in range(257):
            v = join(1,m) if m < 256 else join(0,1)
            target = T*bits(v)
            # Test projected Kummer images directly without inverting W.
            cols = [W*bits(times(1 << j, v)) for j in range(8)]
            M = matrix(cols).transpose()
            if target in M.column_space():
                row = M.solve_right(target)
                rays.append((m, sum(int(vj) << j for j,vj in enumerate(row))))
        self.assertEqual(rays, [(132,93), (203,47)])
        self.assertTrue({a for a,b in rays} <= set(isotropic()))
        basis = [(i,times(1 << j,join(1,a))) for i,(a,b) in enumerate(rays)
                 for j in range(8)]
        exponents = []
        for e in range(8):
            def act(i,v):
                t = 2
                for _ in range(e if i else 0):
                    t = mul(t,t)
                return times(t,v)
            if all(pair(act(i,v),w) == pair(v,act(j,w))
                   for i,v in basis for j,w in basis):
                exponents.append(e)
        self.assertEqual(exponents,[4])

    def test_mod_eight(self):
        h,_ = input_polynomial(673)
        f = sum(a*Z**(48-i)*(Z**2+673)**i for i,a in enumerate(h))
        A = R.change_ring(Integers(8))
        B = A.quotient(A(G),'w')
        w = B.gen()**256
        roots = []
        for n in range(256):
            v = B(A([(n >> j) & 1 for j in range(8)]))
            if not f(w*(1+2*v)):
                roots.append(n)
        self.assertEqual(roots, [47,93])

    def test_corruption(self):
        rows = logs(False)
        idx = next(i for i,r in enumerate(rows) if r.startswith('D212|0|0|'))
        prefix, vals = rows[idx].rsplit('|',1)
        bits = json.loads(vals)
        bits[-1] ^= 1
        rows[idx] = prefix+'|'+json.dumps(bits)
        with self.assertRaises(AssertionError):
            read(rows)
