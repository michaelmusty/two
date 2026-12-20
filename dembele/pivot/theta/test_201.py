"""Arithmetic for the auxiliary coefficient prime."""
import json
from unittest import TestCase
from sage.all import NumberField, PolynomialRing, ZZ
from companion201 import DEST, report


class CompanionTests(TestCase):
    def test_place(self):
        record = json.loads((DEST/'prime89.json').read_bytes())
        self.assertEqual(record, report())
        g = PolynomialRing(ZZ, 'z')(record['coefficient_polynomial'])
        K = NumberField(g, 'a')
        primes = K.primes_above(89)
        self.assertEqual(sorted((P.ramification_index(), P.residue_class_degree())
                                for P in primes), [(1, 8), (8, 1)])
        [P] = [P for P in primes if P.residue_class_degree() == 1]
        self.assertIn(K.gen()-54, P)
        self.assertEqual(len(K.automorphisms()), 8)
