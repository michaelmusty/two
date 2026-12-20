"""D206. Repeat the classical calculation with PARI and direct residues."""
import json
from unittest import TestCase

from sage.all import GF, PolynomialRing, pari
from eisenstein206 import DEST, report
from switch205 import Z, input_polynomial


class EisensteinTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.obj = json.loads((DEST/'congruence.json').read_bytes())
        cls.record = cls.obj['classical']

    def test_replay(self):
        self.assertEqual(report(), self.obj)

    def test_pari(self):
        for n, a, d in zip(self.record['levels'], [1, 1, 5, 5, 5], self.record['dimensions']):
            c = '1' if n == 1 else f'Mod({a},{n})'
            S = pari(f'mfinit([{n},2,{c}],1)')
            self.assertEqual(int(S.mfdim()), d)
            if n == 16:
                self.assertEqual(int(S.mfheckemat(31)[0, 0]), -8)
        # PARI uses Conrey labels and a basis of translates of the trace form.
        self.assertEqual(pari('chareval(znstar(32,1),znconreylog(znstar(32,1),5),5)'), pari('1/8'))
        T = S.mfheckemat(31).charpoly()
        self.assertEqual(T, pari('x^3+(4*t^3-4*t-4)*x^2-8*x-64*t^3+64*t+96'))
        col = pari('my(a=mfcoefs(mfinit([32,2,Mod(5,32)],1),128));a*(a[2..4,]^-1)*[1,1,1]~')
        self.assertEqual(col[0], 0)
        for j, w in enumerate(self.record['cusp_q1_to_q128'], 1):
            self.assertEqual([int(col[j].lift().polcoef(i)) for i in range(4)], w)

    def test_direct_eisenstein(self):
        x = PolynomialRing(GF(3), 'x').gen()
        k = GF(9, 'a', modulus=x*x+x-1)
        a = k.gen()
        chi = {s*pow(5, i, 32) % 32: a**i for s in (1, -1) for i in range(8)}
        self.assertEqual(len(chi), 16)
        # The linear and constant Bernoulli terms cancel by parity and nontriviality.
        self.assertEqual(sum(v*r*r for r,v in chi.items()), 0)
        for j, w in enumerate(self.record['cusp_q1_to_q128'], 1):
            eis = sum(d*chi[d % 32] for d in range(1, j+1, 2) if j % d == 0)
            self.assertEqual(sum(c*a**i for i,c in enumerate(w)), eis)

    def test_relative_inertia(self):
        # The other edges cannot give primes of residue degree 1 or 2.
        h = input_polynomial(31)[0]
        self.assertEqual(sorted((int(u.degree()), int(n)) for u, n in h.change_ring(GF(3)).factor()),
                         [(1, 32), (4, 1), (4, 1), (8, 1)])
        g = h(Z-1)
        self.assertTrue(all(i+2*c.valuation(3) >= 20 for i, c in enumerate(g.list())))
        x = PolynomialRing(GF(3), 'x').gen()
        residual = sum((g[2*j]//3**(10-j))*x**j for j in range(9))
        quartic = x**4+2*x**3+x**2+x+2
        self.assertTrue(quartic.is_irreducible())
        self.assertEqual(residual, quartic**2)
        # With a cyclic action of order 8, a slope-1/8 prime lies in
        # an orbit using at most 16 dimensions. Tame inertia divides 3^f0-1.
        cases = []
        for d in (1, 2, 4, 8):
            for i in (1, 2, 4, 8):
                if d % i:
                    continue
                for e in (8, 16):
                    for f in (1, 2):
                        if 8//d*e*f > 16 or e % i or f % (d//i):
                            continue
                        if (3**(f//(d//i))-1) % i == 0:
                            cases.append((d, i, e, f))
        self.assertEqual(cases, [(8, 8, 8, 2)])
