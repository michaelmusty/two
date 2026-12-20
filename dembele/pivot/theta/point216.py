"""D216. A one-point test on the special cubic for maximal endomorphism degree."""
from sage.all import GF, PowerSeriesRing, matrix, vector, prod
from cartier213 import (DEST as SOURCE, bases, chart, digits, forms_on_branch, jets,
                        model, read_certificate, wronskian)
from trace187 import save_once

DEST = SOURCE.parent/'theta_d216'
k = GF(31)
POINT = [17,1,12,19,30,24,9,5,0,16,18,1,30,12,26,1]


def expansion(data,n=31):
    """Trace-free forms at the simple ramification, t=z-18."""
    _,quad,forms,_,pairs,rows,_ = model(k)
    chart(quad,POINT)
    x = jets(205,31,pairs,rows,POINT)
    B = bases(x)
    w = wronskian(x,B[3],n+1)
    ell,a,b = forms_on_branch(x,forms,n+1)
    assert (ell[0],a[0],b[0]) == (5,3,16)
    assert (a[1],b[1],w[0]) == (14,13,1)
    T = PowerSeriesRing(k,'t',default_prec=n)
    t = T.gen().add_bigoh(n)
    z = 18+t
    s = T(0).add_bigoh(n)
    assert 6*z[0]**2 + 3*a[0] == 0 and 3*a[1]*z[0]+b[1] == 25
    for _ in range(n.bit_length()):
        s -= (2*z**3+3*a(s)*z+b(s))/(3*a.derivative()(s)*z+b.derivative()(s))
    assert s.valuation() == 2 and (2*z**3+3*a(s)*z+b(s)).valuation() >= n
    scale = -1/(ell(s)*w(s)*(3*a.derivative()(s)*z+b.derivative()(s)))
    y = [g.truncate(n)(s) for g in x]
    L = []
    for d,j in [('4',z),('6',1)]:
        for key in data['basis'][d]:
            r = j*prod(y[i] for i in key)*scale
            assert r.prec() >= n
            L.append([r[i] for i in range(n)])
    return matrix(k,data['regular'])*matrix(k,L)


def fixed(h):
    """Rows are coefficients of a basis fixed by the 31^16-power map."""
    x = h.parent().gen()
    y = pow(x,31**16,h)
    A = matrix(k,[(pow(y,i,h)-x**i).padded_list(48) for i in range(48)])
    U = A.left_kernel_matrix()
    assert U.nrows() == 32
    return U


def orbit(H,v):
    out = []
    for _ in range(48):
        out.append(v)
        v = H*v
    T = matrix(k,out)
    assert T.rank() == 48
    return T


def report():
    data = read_certificate(31)
    H = matrix(k,data['cartier'])
    D = expansion(data)
    v = D.column(0)
    assert D.column(30) == H*v
    T = orbit(H,v)
    U = fixed(H.charpoly())
    W = U*T
    assert W.rank() == 32
    G = W.stack(D[:,:17].transpose())
    assert G.rank() == 47
    u, = G.right_kernel_matrix().rows()
    u = u/(u*H*v)
    assert u*H*v == 1 and not W*u
    coeff = u*D
    assert not any(coeff[:17]) and coeff[17] == 25 and coeff[30] == 1
    return dict(base=POINT,z=18,evaluation=digits(v),omega=digits(u),
                expansion=digits(coeff),functional=digits(T*u))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    DEST.mkdir(exist_ok=True)
    record = report()
    save_once(DEST/'point.json',record)
    print('t^17 through t^30',record['expansion'][17:])
