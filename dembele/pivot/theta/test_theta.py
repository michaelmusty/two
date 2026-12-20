"""Small offline checks. Run from this directory with python3 -B -m unittest."""
from fractions import Fraction
from random import Random
from unittest import TestCase

from build import ROOT
from lines import Unramified, scalar_coordinates
from recognize import P, load, sums, test as recognize


class ThetaTests(TestCase):
    def test_reconstruct(self):
        n = 32
        hold = 8
        m = P**n
        for z in (Fraction(0), Fraction(7, 3), Fraction(-299, 128),
                  Fraction(2**53 + 7, 2**52 - 1)):
            x = z.numerator * pow(z.denominator, -1, m) % m
            self.assertEqual(recognize(x, n, hold), z)
            self.assertIsNone(recognize(x + P**(n - hold), n, hold))

    def test_unramified(self):
        rng = Random(186)
        R = Unramified(16)
        a, b = [[rng.randrange(R.m) for _ in range(17)] for _ in range(2)]
        self.assertEqual(R.mul(R.frob(a), R.frob(b)), R.frob(R.mul(a,b)))
        self.assertEqual([v % P for v in R.power(a,P)],
                         [v % P for v in R.frob(a)])
        self.assertEqual(R.orbit(R.frob(a))[-1], a)

    def test_control(self):
        n, vals = load([ROOT / "results/weil_32_1_30.txt"])
        R = Unramified(n)
        self.assertEqual([scalar_coordinates(i)[0] for i in [1,2]], [8,16])
        # Independent small pilot, N=3, orbit (1,0).
        self.assertEqual([v % P**3 for v in vals[1,0]],
                         [11023,28329,4957,19738,872,20384,18408,21832,
                          15253,14801,16044,28030,8029,5015,19024,16244,21814])
        for i in [1,2]:
            pts = R.points(vals,i)
            lines = R.orbit(R.line(vals,i))
            self.assertEqual(len({tuple(c%P for c in row) for row in lines}),17)
            self.assertEqual(len({tuple(c%P for c in row)
                                  for z in pts for row in R.orbit(z)}),255)
            self.assertEqual(sum(w[0] for w in lines)%R.m, sums(vals,n,1)[0][i-1])
