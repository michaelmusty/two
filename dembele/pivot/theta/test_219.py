"""Check D219 on a different base fibre, keeping the cubic variable formal."""
import json
import unittest
from sage.all import GF, identity_matrix, matrix
from rigidity219 import DEST, PAIRS, branch, constraints, inputs, eval_monomial, row


def alternate(p):
    # Degrees 8, 10, 12 on C. All three coefficients are determined by
    # 361 Taylor terms since the largest degree as a divisor is 360.
    n = 361
    k = GF(p)
    B, x, _, M, ops = inputs(p, 0, n)
    V, U = [matrix(k, [row(eval_monomial(x, key, n), n) for key in B[d]])
            for d in ('4', '6')]
    R = x[0].parent()
    def poly(L):
        return [R(list(c)) for c in L.rows()]
    u = poly(M[:, 105:]*U)
    v = poly(M[:, :105]*V)
    for name, op in ops.items():
        w = poly((op*M[:, 105:])*U)
        t = poly((op*M[:, :105])*V)
        def product(i, j):
            return (row(u[i]*w[j] - u[j]*w[i], n)
                    + row(u[i]*t[j] + v[i]*w[j] - u[j]*t[i] - v[j]*w[i], n)
                    + row(v[i]*t[j] - v[j]*t[i], n))
        saved = json.loads((DEST / f'rank{p}.json').read_bytes())[name]
        # The same 189 rows should work on the new fibre, with new columns.
        Z = matrix(k, [product(*PAIRS[r]) for r in saved['rows']])
        assert Z.rank() == 189


class TestRigidity(unittest.TestCase):
    def test_other_base_point_31(self):
        alternate(31)

    def test_other_base_point_97(self):
        alternate(97)

    def test_scalar_and_translation(self):
        D, ops = branch(31)
        I = identity_matrix(GF(31), 48)
        self.assertTrue(constraints(D, I).is_zero())
        H = ops['cartier']
        self.assertEqual(constraints(D, H + I), constraints(D, H))


if __name__ == '__main__':
    unittest.main()
