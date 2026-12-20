"""Additional checks of the branch field, including a bad change of variable."""
from unittest import TestCase
import json

from sage.all import QQ, pari
from branch207 import DEST, G, T, branch_input, check, report


class BranchTests(TestCase):
    def test_replay(self):
        self.assertEqual(report(), json.loads((DEST/'field.json').read_bytes()))

    def test_pari(self):
        # Compute the maximal orders directly from the two small polynomials.
        for f in [G, T]:
            nf = pari(f).nfinit()
            self.assertEqual(nf[2], 2**31 * 3**4)
        nf = pari(G).nfinit()
        for p, pairs in [(2, [(1, 1), (8, 1)]), (3, [(1, 1), (2, 4)])]:
            self.assertEqual(sorted((int(P[2]), int(P[3])) for P in nf.idealprimedec(p)), pairs)
        self.assertEqual(list(pari(G).polgalois())[:3], [72, -1, 15])

    def test_resultant(self):
        # Recover the given nonic as the norm of X minus the coordinate.
        raw = json.loads((DEST/'witness.json').read_text())['coordinate']
        coord = G.parent()(raw['rows'][0])/QQ(raw['denominator'])
        # Both sides have degree at most nine in t. Ten specializations
        # avoid the nested polynomial ring's expensive resultant algorithm.
        f, _ = branch_input()
        for t in range(10):
            self.assertEqual(G.resultant(t-coord), f(t))

    def test_corruption(self):
        for item in ('coordinate', 'conjugate'):
            proof = json.loads((DEST/'witness.json').read_text())
            proof[item]['rows'][0][0] += 1
            with self.assertRaises(AssertionError):
                check(proof)
