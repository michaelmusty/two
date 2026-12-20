"""Check the two modular lines in the branch module of D208."""
from unittest import TestCase

from sage.all import GF, PolynomialRing, matrix, vector

X = PolynomialRing(GF(3), 'x').gen()
K = GF(9, 'a', modulus=X**2+X-1)
A = K.gen()
POINTS = list(K)
ONE = vector(K, [1]*9)
ID = vector(K, POINTS)
CUBE = vector(K, [t**3 for t in POINTS])


def over_nine(rows):
    # Force arithmetic in the selected (non-Conway) polynomial model.
    return matrix(K, rows, implementation='generic')


def affine(a, b):
    """Pull a function back along the inverse of x -> ax + b."""
    return over_nine([[int(a*t+b == s) for t in POINTS] for s in POINTS])


class ModuleTests(TestCase):
    def test_subspaces(self):
        self.assertEqual(A.multiplicative_order(), 8)
        self.assertEqual(over_nine([ONE, ID, CUBE]).rank(), 3)
        self.assertTrue(all(sum(v) == 0 for v in [ONE, ID, CUBE]))
        for a in POINTS:
            if not a:
                continue
            for b in POINTS:
                g = affine(a, b)
                self.assertEqual(g*ONE, ONE)
                self.assertEqual(a*(g*ID), ID-b*ONE)
                self.assertEqual(a**3*(g*CUBE), CUBE-b**3*ONE)

    def test_fixed_lines(self):
        # Lines in Hom_F3(F9,F9) up to F9 scalars. Exactly two
        # are preserved by multiplication by the primitive element.
        fixed = []
        for v in [ID+c*CUBE for c in POINTS]+[CUBE]:
            w = affine(A, K(0))*v
            # Check the rank against all 2-by-2 minors independently.
            dependent = all(v[i]*w[j] == v[j]*w[i] for i in range(9) for j in range(i))
            self.assertEqual(over_nine([v,w]).rank() == 1, dependent)
            if dependent:
                fixed.append(v)
        self.assertEqual(fixed, [ID,CUBE])
        for v in fixed:
            self.assertEqual(len(set(v)), 9)
            self.assertEqual(affine(-K(1), K(0))*v, -v)

    def test_augmentation(self):
        # Monomials in translation differences acting on the regular module.
        I = affine(K(1), K(0))
        U = affine(K(1), K(1))-I
        V = affine(K(1), A)-I
        dims = []
        for d in range(6):
            m = matrix(K, 9, 0, implementation='generic')
            for i in range(d+1):
                m = m.augment(U**i * V**(d-i))
            dims.append(m.rank())
            if d == 3:
                self.assertEqual(m.augment(over_nine([ONE,ID,CUBE]).transpose()).rank(), 3)
        self.assertEqual(dims, [9,8,6,3,1,0])
