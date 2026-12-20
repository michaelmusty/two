"""Check the sextic witnesses by norms, traces and independent order arithmetic."""
import json
from unittest import TestCase

from sage.all import GF, QQ, ZZ, matrix, vector
from sextic211 import DEST, K, S, check, input_polynomial, report


class SexticTests(TestCase):
    def setUp(self):
        self.w = json.loads((DEST/'octics.json').read_bytes())

    def test_replay(self):
        self.assertEqual(report(self.w), json.loads((DEST/'traces.json').read_bytes()))

    def test_norm(self):
        for p in [31,673]:
            f,_ = input_polynomial(p)
            rows = self.w[str(p)]
            # Equal polynomials in x of degree at most 48, checked by evaluation.
            for x in range(49):
                val = sum(S.parent()(row)*x**i for i,row in enumerate(rows))
                self.assertEqual(S.resultant(val), 3**6*f(x))

    def test_order(self):
        traces = [-check(input_polynomial(p)[0],self.w[str(p)])[7] for p in [31,673]]
        x,y = traces
        cols = [x**i*y**j for i in range(6) for j in range(6)]
        M = matrix(QQ,[vector(u) for u in cols])
        A = (M*M.denominator()).change_ring(ZZ).row_module().basis_matrix()
        D = A.det()**2*S.discriminant()/M.denominator()**12
        self.assertEqual(D, 165888**2*K.discriminant())
        self.assertEqual(len(K.automorphisms()), 1)
        for c in traces:
            self.assertEqual(c.minpoly().change_ring(GF(2)).radical().degree(), 2)

    def test_corruption(self):
        self.w['31'][2][1] += 3
        with self.assertRaises(AssertionError):
            report(self.w)
