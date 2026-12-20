"""Test the field certificate via a common splitting field and all phases."""
import json
import unittest
from math import prod

from sage.all import GF, prime_range
from endo214 import DEST, report, units


def conjugates(t,n):
    return [t**(31**i) for i in range(n)]


class TestGeometricField(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        h = units(31)
        (f,_),(g,_) = h.factor()
        K = GF((31,32),'w',modulus=g)
        cls.short = conjugates(f.roots(ring=K,multiplicities=False)[0],16)
        cls.long = conjugates(K.gen(),32)
        assert len(set(cls.short+cls.long)) == 48

    def test_record(self):
        self.assertEqual(report(),json.loads((DEST/'field.json').read_bytes()))

    def test_powers(self):
        e = 1
        for p in map(int,prime_range(9122)):
            q = 1
            while (p-1)*q <= 96*95:
                q *= p
            e *= q
        self.assertEqual(len({x**(e%(31**32-1)) for x in self.short+self.long}),48)

    def test_opposite_labels(self):
        def ratio(v,s):
            return prod(v[::s])/prod(v[s//2::s])
        for r in [2,4,6,8,12,16,24,48]:
            b = max(2**j for j in range(7) if 2*r%2**j == 0)
            if 16%r == 0:
                a = ratio(self.short,r)
                for c in conjugates(ratio(self.long,r),r):
                    self.assertNotEqual((a*c)**b,1)
            else:
                self.assertNotEqual(ratio(self.long,2*r//3)**b,1)

    def test_97(self):
        q = units(97)
        x = q.parent().gen()
        self.assertEqual(pow(x,97**6,q),x)
        for d in [2,3]:
            self.assertEqual(q.gcd(pow(x,97**d,q)-x),1)


if __name__ == '__main__':
    unittest.main()
