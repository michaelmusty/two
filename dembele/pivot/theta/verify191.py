"""Check local reductions of a candidate independently of the CRT matrices."""
from hashlib import sha256
import json
from math import gcd

from sage.all import GF, PolynomialRing, ZZ

from archive191 import DEST, N, OLD, OUT, P
from trace187 import save_once
from verify188 import generator


def reduction(c,n):
    # Cancel a possible power of 673 locally, since rationalizing the
    # denominator may introduce a factor from the other prime above 673.
    a,b,d = c
    assert d>0 and gcd(a,b,d)==1
    e = 0
    while d%P==0:
        d //= P
        e += 1
    t = generator(n+e)[2]
    v,r = divmod(a+b*t,P**e)
    assert r==0
    return v*pow(d,-1,P**n)%P**n


def factor_test(values,q,order,linear):
    """For prime order, X^(q^order) - X has only linear and order-degree factors."""
    assert ZZ(q).is_prime() and ZZ(order).is_prime()
    R = PolynomialRing(GF(q),"X")
    X = R.gen()
    f = R(values)
    assert f.is_monic() and f.degree()==257
    assert pow(X,q**order,f)==X
    assert f.gcd(pow(X,q,f)-X).degree()==linear
    assert (257-linear)%order==0
    return [1]*linear+[order]*((257-linear)//order)


def local_type():
    old = json.loads((OUT/"local257.json").read_text())
    vals = [c%P for c in old["coefficients"]]
    degrees = factor_test(vals,P,17,2)
    return dict(prime=P,sqrt2=283,degrees=degrees,
                polynomial_sha256=sha256(json.dumps(vals).encode()).hexdigest())


def verify(dest=DEST):
    path = dest/"polynomial257.json"
    data = json.loads(path.read_text())
    coeff = [tuple(int(x,16) for x in row) for row in data["coefficients"]]
    assert len(coeff)==258 and coeff[-1]==(1,0,1)
    local = json.loads((dest/"local257.json").read_text())
    prior = json.loads((OUT/"local257.json").read_text())
    assert local["sha256"]==data["source"] and local["precision"]==N
    assert [reduction(c,N) for c in coeff]==local["coefficients"]
    assert [v%P**OLD for v in local["coefficients"]]==prior["coefficients"]
    check = json.loads((dest/"irreducibility.json").read_text())
    assert check["matrix_sha256"]==data["crt"]["matrix_sha256"]
    witness = check["witness"]
    proof = None
    if witness:
        q,r = witness["prime"],witness["sqrt2"]
        assert q%2 and (r*r-2)%q==0
        vals = [(a+b*r)*pow(d,-1,q)%q for a,b,d in coeff]
        assert vals==witness["coefficients"]
        proof = dict(prime=q,sqrt2=r,degrees=factor_test(vals,q,257,0))
    result = dict(polynomial_sha256=sha256(path.read_bytes()).hexdigest(),
                  reduction=local_type(),irreducible_reduction=proof)
    save_once(dest/"reductions.json",result)
    print("Verified exact coefficients at 512 digits. Irreducibility witness",proof,flush=True)
    return result


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    import sys
    if sys.argv[1:]==["--local"]:
        print(local_type())
    elif not sys.argv[1:]:
        verify()
    else:
        raise SystemExit("use --local for the D188 reduction alone")
