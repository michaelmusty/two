"""Independent checks of D205 with certified class group and local prime data."""
import json
from unittest import TestCase

from sage.all import Qp, pari
from irreducible203 import octic
from switch205 import DEST, R, Z, edge, input_polynomial, report


class SwitchTests(TestCase):
    def test_replay(self):
        self.assertEqual(report(), json.loads((DEST/'three.json').read_bytes()))

    def test_class_group(self):
        x = octic().parent().gen()
        [g] = pari(octic()).polcompositum(pari(x**2+x+1))
        b = g.bnfinit(1)
        self.assertEqual(int(b.bnfcertify()), 1)
        self.assertEqual(list(b.bnf_get_cyc()), [3, 3])

    def test_local_fields(self):
        for p in (31, 673):
            f = input_polynomial(p)[0]
            # Maximal order at 3 only. No need to factor the discriminant.
            nf = pari(f'nfinit([{f},[3]])')
            ef = sorted((int(P[2]), int(P[3])) for P in nf.idealprimedec(3))
            self.assertEqual(ef, [(1, 4), (1, 4), (1, 8), (2, 8), (8, 2)])
            self.assertTrue(R(Z**48*f(Z+p/Z)).is_irreducible())
            NP = f(Z-1).change_ring(Qp(3, prec=30)).newton_polygon()
            self.assertEqual(list(NP.vertices()), [(0, 10), (16, 2), (32, 0), (48, 0)])

    def test_lost_edge(self):
        f = input_polynomial(31)[0]
        for bad in (f+1, f-f(Z-1)[16]*(Z+1)**16):
            with self.assertRaises(AssertionError):
                edge(bad)
