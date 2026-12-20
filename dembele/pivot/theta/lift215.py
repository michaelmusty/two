"""D215. The characteristic-31 target for a rational sextic action."""
import json
from sage.all import GF, PolynomialRing, matrix
from cartier213 import digits, rows_of, read_certificate
from sextic211 import DEST as SOURCE, S, check, input_polynomial
from trace187 import save_once

DEST = SOURCE.parent/'theta_d215'
k = GF(31)
R = PolynomialRing(k,'X')
X = R.gen()


def residue(h, octic):
    # Recover the unique sextic coefficient belonging to each Hecke root.
    a = R.zero()
    for f,e in h.factor():
        assert e == 1
        L = k.extension(f,'w')
        T = PolynomialRing(L,'u')
        g = sum(T(row)*L.gen()**i for i,row in enumerate(octic))
        d = T(S.list()).gcd(g)
        assert d.degree() == 1
        v = R((-d[0]).polynomial().list())
        t = h//f
        a += v*t*t.inverse_mod(f)
    a %= h
    assert R(S.list())(a) % h == 0
    assert sum(R(row)(a)*X**i for i,row in enumerate(octic)) % h == 0
    return a


def report():
    data = read_certificate(31)
    H = matrix(k,data['cartier'])
    h = R(H.charpoly().list())
    f,_ = input_polynomial(31)
    assert h == R(f.list()) and h.is_squarefree()
    rows = json.loads((SOURCE/'octics.json').read_bytes())
    traces = json.loads((SOURCE/'traces.json').read_bytes())
    assert R(S.list()).is_squarefree()
    a = residue(h,rows['31'])
    A = a(H)
    assert R(A.charpoly().list()) == R(S.list())**8
    out = dict(a_in_H=digits(a), a=rows_of(A))
    for p in (31,673):
        b = check(input_polynomial(p)[0],rows[str(p)])
        data = traces[str(p)]
        assert (-3*b[7]).list() == data['triple_trace']
        s = (R(data['triple_trace'])(a)*k(3)**(-1)) % h
        M = s(H)
        assert R(M.charpoly().list()) == R(data['trace_minpoly'])**8
        out['s'+str(p)] = dict(in_H=digits(s), matrix=rows_of(M))
    return out


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    DEST.mkdir(exist_ok=True)
    obj = report()
    save_once(DEST/'target.json',obj)
    print('a(H)',obj['a_in_H'])
