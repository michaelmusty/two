"""Checks of the two-field comparison and the dyadic conductor filtration."""
from fractions import Fraction
import json
from unittest import TestCase

from binary194 import GAMMA, INV, MUL, minimal
from compare199 import DEST, report
from signature197 import projective


class ComparisonTests(TestCase):
    def test_trace_classes(self):
        record = json.loads((DEST / 'comparison.json').read_bytes())
        self.assertEqual(report(), record)
        # Independent class sizes from the two maximal tori. The trace-zero
        # fiber consists of the identity and all nontrivial unipotents.
        q = 256
        split = {x ^ INV[x] for x in GAMMA if x != 1}
        self.assertEqual(len(split), 127)
        counts = {}
        for t in range(q):
            size = q * q if t == 0 else q * (q + 1 if t in split else q - 1)
            h = str(minimal(t))
            counts[h] = counts.get(h, 0) + size
        self.assertEqual(counts, record['trace_mask_counts'])
        self.assertEqual(sum(counts.values()), q * (q*q - 1))
        ratio = Fraction(sum(v*v for v in counts.values()), sum(counts.values())**2)
        self.assertEqual(ratio**2, Fraction(*record['both_factors']))

    def test_conductors(self):
        exponents = []
        for m in range(9):
            exponent = Fraction(31, 8) + sum(
                Fraction(2*j*3*4**(j-1), 8*4**m) for j in range(1, m+1))
            self.assertEqual(exponent, Fraction(31, 8) + Fraction(m, 4)
                             - (1-Fraction(1, 4**m))/12)
            exponents.append(exponent)
        self.assertEqual(exponents[-2], Fraction(363179, 65536))
        self.assertEqual(exponents[-1] * projective()['order'], projective()['abs_exponent'])
        self.assertTrue(all(a < b for a, b in zip(exponents, exponents[1:])))

    def test_semilinear_action(self):
        # On the full translation space each order-four semilinear map
        # with field part of order four has one Jordan block over F4.
        for step in (4, 64):
            for j in range(0, 255, 3):
                T = [0] + [MUL[GAMMA[j]][GAMMA[(i*step) % 255]] for i in range(255)]
                table = dict(zip([0] + list(GAMMA), T))
                values = set(range(256))
                for k in (3, 2, 1, 0):
                    values = {x ^ table[x] for x in values}
                    self.assertEqual(len(values), 4**k)
