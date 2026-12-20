"""Check real intervals and the inertia calculation."""
import json
from unittest import TestCase
from fractions import Fraction
from signature197 import DEST,bisect,count,sign,projective


class LocalTests(TestCase):
    def test_subdivision(self):
        self.assertEqual(bisect([1,-2,1]),([4,-2,-2],[-2,-2,4]))
        self.assertEqual(count([1,-2,1],[0,0,0]),'(11)')
        self.assertEqual(sign(7,-5),-1)
        self.assertEqual(sign(-7,5),1)
        data=json.loads((DEST/'real.json').read_bytes())
        self.assertEqual(data['signature'],[2,256])
        self.assertEqual([r['tree'].count('1') for r in data['branches']],[1,1,0,0])

    def test_serre(self):
        data=projective()
        exp=Fraction(31,8)+2-Fraction(2,24)*(1-Fraction(1,4**8))
        self.assertEqual(exp*data['order'],data['abs_exponent'])
        self.assertEqual(data['above_two']*3*2**19,data['order'])
