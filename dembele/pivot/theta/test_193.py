"""Independent small determinants and checks on the exact field certificate."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import subprocess
from unittest import TestCase

from sage.all import QuadraticField, ZZ, matrix

import discriminant193 as disc
from dyadic193 import ONE,ZERO,expand,times,pi
from eisenstein193 import polygon
from frobenius193 import ray_bound,power


def minor(f,j):
    # Rows of the Sylvester matrix, descending coefficients.
    n=len(f)-1
    d=[i*f[i] for i in range(1,n+1)]
    rows=[]
    for h,l in ((f,n-1-j),(d,n-j)):
        for k in reversed(range(l)):
            rows.append([h[i-k] if 0<=i-k<len(h) else 0
                         for i in reversed(range(j,2*n-1-j))])
    return matrix(rows).det()


class ExactTests(TestCase):
    def test_small_sylvester(self):
        K=QuadraticField(2,'s')
        with TemporaryDirectory() as tmp:
            exe=Path(tmp)/'worker'
            disc.build(exe)
            for n in (2,3,4,5,8,9):
                poly=[(j**3-17,3*j+1) for j in range(n)]+[(1,0)]
                f=[a+b*K.gen() for a,b in poly]
                expected=[v for j in (0,1) for v in minor(f,j).list()]
                raw=subprocess.check_output([str(exe),str(disc.FIRST),'5'],input=disc.encode(poly))
                primes=[list(map(int,line.split())) for line in raw.splitlines()]
                self.assertEqual(len(primes),5)
                for p,*data in primes:
                    self.assertTrue(ZZ(p).is_prime(proof=True))
                    self.assertEqual(data,[int(c)%p for c in expected])

    def test_double_and_triple_collisions(self):
        for f in ([0,0,1,1],[0,0,0,1],[1,0,-2,0,1]):
            self.assertEqual(minor(f,0),0)
            self.assertEqual(minor(f,1)!=0,f==[0,0,1,1])

    def test_crt_negative(self):
        m,v,n,_=disc.combine([(p,1,p-1,p-3,5) for p in [7,11,13,17,19]])
        self.assertEqual((m,n),(323323,5))
        self.assertEqual(v,(1,-1,-3,5))

    def test_discriminant_square(self):
        s=disc.check_invariants([3,2,1,2])
        self.assertEqual(s['odd_part'],1)
        with self.assertRaises(AssertionError):
            disc.check_invariants([4,1,1,2])

    def test_dyadic(self):
        phi=[pi(3),ZERO,ONE]
        self.assertEqual(expand(times(phi,phi),phi),[[ZERO,ZERO],[ZERO,ZERO],[ONE]])
        data=json.loads((disc.DEST/'eisenstein.json').read_bytes())
        self.assertEqual(polygon(data['coefficients']),
                         [(1,2142),(4,1848),(16,1440),(64,768),(256,0)])
        self.assertEqual(data['recipe_sha256'],sha256((disc.DEST/'dyadic.json').read_bytes()).hexdigest())

    def test_action(self):
        self.assertEqual(ray_bound()['index'],4)
        self.assertEqual(power({2:1,17:1,34:7},2),{1:2,17:15})
        self.assertEqual(power({1:1,8:32},4),{1:1,2:128})

    def test_field_receipts(self):
        r=json.loads((disc.DEST/'norm.json').read_bytes())
        self.assertEqual(r['source'],disc.DIGEST)
        self.assertEqual(r['polynomial_sha256'],sha256((disc.DEST/'polynomial514.json').read_bytes()).hexdigest())
        r=json.loads((disc.DEST/'independent.json').read_bytes())
        self.assertGreater(r['lower_bound_exponent'],1+r['coordinate_bound_exponent'])
        d=json.loads((disc.DEST/'discriminant.json').read_bytes())
        self.assertEqual(d['norm_gcd_power_of_two'],44847)
        self.assertEqual(d['scale'],disc.integral()[0])
