"""D214. Geometric simplicity and the determinant obstruction to CM."""
from math import gcd, lcm
from sage.all import GF, PolynomialRing, matrix
from cartier213 import DEST as SOURCE, digits, read_certificate
from trace187 import save_once

DEST = SOURCE.parent/'theta_d214'


def units(p):
    data = read_certificate(p)
    R = PolynomialRing(GF(p),'x')
    h = R(data['h'])
    assert matrix(GF(p),data['cartier']).charpoly().list() == h.list()
    assert h.degree() == 48 and h.is_monic() and h[0] and h.is_squarefree()
    return h


def separation(h):
    x = h.parent().gen()
    n = gcd(lcm(*range(1,18241)),31**32-1)
    y = pow(x,n,h)
    v = h.parent().one()
    rows = []
    for _ in range(48):
        rows.append(v.padded_list(48))
        v = v*y % h
    assert matrix(GF(31),rows).rank() == 48
    return dict(exponent=n, power=digits(y), rank=48)


def obstruction(f,s,b,invert=False):
    """Power of the ratio of the products from opposite labels on a cycle."""
    d = int(f.degree())
    assert not s%2 and not d%s
    e = (31**d-1)//(31**s-1)
    x = f.parent().quotient(f,'w').gen()
    z = x**(e*(31**(s//2)-1)*b)
    return digits((~z if invert else z).minpoly())


def cm_test(f,g,r):
    b = (2*r) & (-2*r)
    if 16%r == 0:
        # Some relative phase must make the two ratios inverse.
        s,t = r,r
        u = obstruction(f,s,b)
        v = obstruction(g,t,b,True)
        assert u != v
    else:
        # Each cycle must give 1 independently.
        s,t = r//3,2*r//3
        u = obstruction(f,s,b)
        v = obstruction(g,t,b)
        assert v != [30,1]
    return dict(r=r,b=b,periods=[s,t],polynomials=[u,v])


def report():
    h,q = units(31),units(97)
    f,g = sorted([a for a,_ in h.factor()],key=lambda a:a.degree())
    assert (f.degree(),g.degree()) == (16,32)
    assert [a.degree() for a,_ in q.factor()] == [6]*8
    test = separation(h)
    tests = [cm_test(f,g,r) for r in range(2,49,2) if 48%r==0]
    return dict(h31=digits(h),h97=digits(q), separation=test,cm=tests)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    DEST.mkdir(exist_ok=True)
    obj = report()
    save_once(DEST/'field.json',obj)
    print(obj['separation']['exponent'])
    for a in obj['cm']:
        print(a['r'],a['b'],a['periods'],[len(v)-1 for v in a['polynomials']])
