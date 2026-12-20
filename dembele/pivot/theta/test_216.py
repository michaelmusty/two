"""Independent evaluation on the branch and tests on the whole fixed algebra."""
import json
import unittest

from sage.all import PolynomialRing, PowerSeriesRing, matrix, prod, vector
from point216 import (DEST, POINT, bases, forms_on_branch, jets, k, model,
                      read_certificate, report, wronskian)


class TestPoint(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.obj = json.loads((DEST/'point.json').read_bytes())
        cls.data = read_certificate(31)
        cls.H = matrix(k,cls.data['cartier'])
        cls.u = vector(k,cls.obj['omega'])
        cls.v = vector(k,cls.obj['evaluation'])

    def test_record(self):
        self.assertEqual(report(),self.obj)

    def test_fixed_by_trace(self):
        # Trace from the product algebra onto its fixed subalgebra is surjective.
        h = self.H.charpoly()
        x = h.parent().gen()
        rows = [(x**i+pow(x,i*31**16,h)).padded_list(48) for i in range(48)]
        traces = matrix(k,rows)
        self.assertEqual(traces.rank(),32)
        q = vector(k,[self.u*self.H**j*self.v for j in range(48)])
        self.assertEqual(q,vector(k,self.obj['functional']))
        self.assertTrue((traces*q).is_zero())
        self.assertEqual(q[1],1)

    def test_sextic(self):
        t = json.loads((DEST.parent/'theta_d215/target.json').read_bytes())
        A = matrix(k,t['a'])
        for M in [A**j for j in range(6)]+[matrix(k,t[s]['matrix']) for s in ('s31','s673')]:
            self.assertEqual(self.u*M*self.v,0)

    def test_direct_parameter(self):
        # Solve for s coefficient by coefficient. Retain the common vanishing
        # factor in ds/dt and f_z, then cancel by power series division.
        _,_,forms,pts,pairs,rows,_ = model(k)
        self.assertEqual(POINT,pts[0][43])
        x = jets(208,31,pairs,rows,POINT)
        ell,a,b = forms_on_branch(x,forms,36)
        w = wronskian(x,bases(x)[3],36)
        t = PolynomialRing(k,'t').gen()
        z = 18+t
        s = t.parent().zero()
        for j in range(1,35):
            residual = 2*z**3+3*a(s)*z+b(s)
            s -= residual[j]*t**j/k(25)
        self.assertFalse((2*z**3+3*a(s)*z+b(s)).truncate(35))
        T = PowerSeriesRing(k,'q',default_prec=34)
        s,z = T(s).add_bigoh(35),T(z)
        g = s.derivative()/(ell(s)*w(s)*(6*z*z+3*a(s)))
        self.assertGreaterEqual(g.prec(),31)
        y = [r.truncate(36)(s) for r in x]
        M = matrix(k,self.data['regular'])
        vals = [c*prod(y[i] for i in key)*g for d,c in [('4',z),('6',1)]
                for key in self.data['basis'][d]]
        D = M*matrix(k,[[a[i] for i in range(31)] for a in vals])
        self.assertEqual(D.column(0),self.v)
        self.assertEqual(D.column(30),self.H*self.v)
        self.assertEqual(self.u*D,vector(k,self.obj['expansion']))


if __name__ == '__main__':
    unittest.main()
