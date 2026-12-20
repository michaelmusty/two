"""Independent points, direct extraction on Y and a comparison with T_31."""
import unittest

from sage.all import GF, matrix
from cartier213 import (POINTS, chart, eval_monomial, forms_on_branch,
                        jets, model, operator, read_certificate, report, row, wronskian)
from switch205 import input_polynomial


def direct(x, forms, p, c, C, B, length=64):
    """Lift an actual point of the cubic. Do not use either trace recurrence."""
    n = p*length
    R = x[0].parent()
    w = wronskian(x,B[3],n)
    ell,a,b = forms_on_branch(x,forms,n)
    z = R(c)
    precision = 1
    while precision < n:
        precision = min(n,2*precision)
        d = (6*z*z+3*a).inverse_series_trunc(precision)
        z = (z-d*(2*z**3+3*a*z+b)).truncate(precision)
    assert z[0] == c and (2*z**3+3*a*z+b).truncate(n) == 0
    u = ((6*z*z+3*a)*ell*w).inverse_series_trunc(n)
    lo,hi = [],[]
    for deg,t in [(4,(u*z).truncate(n)),(6,u)]:
        for key in B[deg]:
            y = t*eval_monomial(x,key,n)
            lo.append(row(y,length))
            hi.append([y[p*(i+1)-1] for i in range(length)])
    assert C*matrix(GF(p),lo) == matrix(GF(p),hi)


def alternate(p,c):
    m = 207
    _,quad,forms,_,pairs,rows,_ = model(GF(p))
    at = POINTS[p][1]
    chart(quad,at)
    x = jets(p*m,p,pairs,rows,at)
    C,C0,B = operator(x,forms,p,m)
    assert report(C,C0,B) == read_certificate(p)
    direct(x,forms,p,c,C,B)


class TestCartier(unittest.TestCase):
    def test_other_point_31(self):
        alternate(31,29)

    def test_other_point_97(self):
        alternate(97,78)

    def test_hecke_comparison(self):
        f,_ = input_polynomial(31)
        self.assertEqual([int(t)%31 for t in f],read_certificate(31)['h'])

    def test_bad_point(self):
        _,_,_,_,pairs,rows,_ = model(GF(31))
        with self.assertRaises(AssertionError):
            jets(10,31,pairs,rows,[0]*15+[1])


if __name__ == '__main__':
    unittest.main()
