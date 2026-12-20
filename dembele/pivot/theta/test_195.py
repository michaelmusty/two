"""Controls for character sums, Hensel lifts and the cubic identity on root pairs."""
from hashlib import sha256
import json
from unittest import TestCase

import numpy as np
from sage.all import GF,PolynomialRing

from basis195 import lift,evaluate
from check195 import identity
from cubic195 import DEST,GAMMA,INF,N,P,detexp,omega


class PairTests(TestCase):
    def test_character(self):
        self.assertEqual(omega(N)%P,255)
        for n in (1,2,37,512,576):
            z=omega(n)
            self.assertEqual((z*z+z+1)%P**n,0)
        for x in GAMMA:
            self.assertEqual((detexp(0,x)+detexp(INF,1)-detexp(0,1)-detexp(INF,x))%3,
                             GAMMA.index(x)%3)
        self.assertEqual(detexp(0,156),1)

    def test_lift(self):
        t=7+P**513
        a=lift([7]+[0]*16,[-t*t,0,1],576)
        self.assertEqual(a,[t]+[0]*16)
        with self.assertRaises(AssertionError):
            lift([8]+[0]*16,[-t*t,0,1],576)

    def test_direct_identity(self):
        # On four distinct roots prescribe symmetric products, with
        # one edge multiplied by a nontrivial cube root of unity.
        p=31
        R=PolynomialRing(GF(p),'x')
        x=R.gen()
        f=(x-1)*(x-2)*(x-3)*(x-4)
        V=np.array([[j**i%p for i in range(4)] for j in range(1,5)],dtype=float)
        from check195 import inv
        U=inv(V,p)
        v=np.array([1,2,3,4],dtype=float)
        q=np.outer(v,v)
        np.fill_diagonal(q,0)
        q[1,2]=q[2,1]=q[1,2]*5%p
        a=U@(v**3%p)%p
        mod=np.array(list(map(int,f.list())),dtype=float)
        self.assertTrue(identity(a,U@q@U.T%p,mod,p))
        q[1,2]=q[2,1]=(q[1,2]+1)%p
        self.assertFalse(identity(a,U@q@U.T%p,mod,p))

    def test_data(self):
        data=json.loads((DEST/'pairs.json').read_bytes())
        self.assertEqual(data['count'],257*129)
        self.assertEqual(data['max_bits'],2423)
        self.assertEqual(sha256((DEST/'pairs.bin').read_bytes()).hexdigest(),data['sha256'])
        checks=json.loads((DEST/'checks.json').read_bytes())['checks']
        self.assertEqual(len({(x['p'],x['r'],x['omega']) for x in checks}),20)
        self.assertEqual({x['witness']['ratio'] for x in checks if 'witness' in x},{255,417})
