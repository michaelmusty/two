"""Independent checks on the sextic matrices at the ordinary prime 31."""
import json
import unittest
from sage.all import matrix
from lift215 import DEST, SOURCE, R, S, k, read_certificate, report


class TestLiftTarget(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.obj = json.loads((DEST/'target.json').read_bytes())
        cls.A = matrix(k,cls.obj['a'])
        cls.H = matrix(k,read_certificate(31)['cartier'])

    def test_replay(self):
        self.assertEqual(self.obj,report())

    def test_octic_in_matrices(self):
        rows = json.loads((SOURCE/'octics.json').read_bytes())['31']
        A,H = self.A,self.H
        self.assertEqual(A*H,H*A)
        self.assertTrue(R(S.list())(A).is_zero())
        self.assertTrue(sum(R(t)(A)*H**i for i,t in enumerate(rows)).is_zero())

    def test_relative_trace(self):
        # On a 16- or 32-cycle sum the eighths with the same sextic label.
        H,A = self.H,self.A
        for f,_ in H.charpoly().factor():
            n = int(f.degree())//8
            V = f(H).left_kernel_matrix()
            self.assertEqual(V.nrows(),8*n)
            self.assertEqual(V*(A**(31**n)-A),0*V)
            self.assertEqual((V*(A**(31**(n//2))-A)).rank(),8*n)
            T = sum(H**(31**(j*n)) for j in range(8))
            self.assertEqual(V*T,V*matrix(k,self.obj['s31']['matrix']))


if __name__ == '__main__':
    unittest.main()
