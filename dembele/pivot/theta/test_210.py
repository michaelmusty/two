"""Independent tests of the geometric descent criteria."""
from unittest import TestCase
from math import lcm
import json

from sage.all import AlternatingGroup, GF, SymmetricGroup, matrix

from geometric210 import DEST, model, prediction, report


class DescentTests(TestCase):
    def test_replay(self):
        self.assertEqual(report(), json.loads((DEST/'descent.json').read_bytes()))

    def test_powers(self):
        f = prediction(model()[-1]).change_ring(GF(29))
        x = f.parent().gen()
        # Take a larger common multiple using phi(p^j) >= p^j/2.
        N = lcm(*range(1, 2*96*95+1))
        g = pow(x, N % (29**96-1), f)
        rows = [f.parent().one()]
        for _ in range(95):
            rows.append(rows[-1]*g % f)
        self.assertEqual(matrix(GF(29), [a.padded_list(96) for a in rows]).rank(), 96)

    def test_exceptions(self):
        # Conjugation action on Sylow 3-subgroups and on ordered pairs.
        for H, degree in [(AlternatingGroup(4), 12), (SymmetricGroup(4), 12),
                          (AlternatingGroup(5), 10)]:
            sylow = {frozenset((g, g**2)) for g in H if g.order() == 3}
            seed = list(sylow)[:1 if degree == 10 else 2]
            orbit = {tuple(frozenset(g*a*g**-1 for a in s) for s in seed) for g in H}
            self.assertEqual(len(orbit), degree)
            self.assertEqual(degree, len(sylow) if degree == 10 else len(sylow)*(len(sylow)-1))

    def test_cyclotomic(self):
        for k in range(6, 13):
            m = 2**k
            old = {pow(31, i, m) for i in range(m//32)}
            self.assertNotIn(97 % m, old)
            lifts = {a for a in range(m) if a % 32 in (1, 31)}
            new = {pow(97, i, m)*b % m for i in range(m//32) for b in (1,31)}
            self.assertEqual(new, lifts)
