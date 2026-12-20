"""Cross-check D203 using independent reductions and group ring arithmetic."""
from math import gcd
import json
from unittest import TestCase
from sage.all import GF, matrix

from irreducible203 import DEST, P, octic, report


class CompanionIrreducibilityTests(TestCase):
    def test_record(self):
        self.assertEqual(report(), json.loads((DEST/'check89.json').read_bytes()))

    def test_cyclotomic_units(self):
        # Generate beta via roots of unity without factoring the real octic.
        K = GF(P**4, 'w')
        z = K.multiplicative_generator()**((P**4-1)//32)
        self.assertEqual(z.multiplicative_order(), 32)
        f = octic().change_ring(K)
        b = [z**j+z**(-j) for j in range(1, 16, 2)]
        self.assertEqual(len(set(b)), 8)
        self.assertTrue(all(f(t) == 0 for t in b))
        values = [K.one()]
        for t in b:
            values += [x*(1+t) for x in values]
        self.assertEqual([i for i, x in enumerate(values) if x in [1, -1]], [0, 255])

    def test_annihilator(self):
        data = json.loads((DEST/'check89.json').read_bytes())['annihilator']
        m = 32*P
        # Use Galois elements themselves as indices, then apply the
        # inverse cyclotomic character only after integral division.
        theta = {a: pow(a, -1, m) for a in range(1, m) if gcd(a, m) == 1}
        coeff = [0]*8
        for a in theta:
            c, r = divmod(3*theta[a]-theta[a*pow(3, -1, m) % m], m)
            self.assertEqual(r, 0)
            i = next(i for i in range(8) if a*pow(3, -i, 32) % 32 in (1, 31))
            coeff[i] += c*pow(a, -1, P)
        self.assertEqual([c % P for c in coeff], data['coefficients'])
        action = matrix(GF(P), 8, 8, lambda i, j: coeff[(i-j) % 8])
        self.assertEqual(action.rank(), 8)
