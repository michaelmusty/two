"""Local degree-257 polynomial for the D188 candidate. Offline Python 3."""
from hashlib import sha256
from math import gcd
import json

from chatelet187 import expected_data
from correlations188 import SOURCE, OUT, MUL
from recognize import mul as schoolbook
from trace187 import (FROB, GAMMA, N, ONE, P, PHI, X, frobenius, mul, power,
                      read_values, save_once, trace)
from verify188 import checked
from worker187 import MOD


def representatives(values,u,v,n=N):
    """Sum one line per Frobenius orbit, using linearity before substitution."""
    log = {g:i for i,g in enumerate(GAMMA)}
    inv = MUL[u^v].index(1)
    # t=gamma^c sends the free-line exponent s to s-15*c.
    c = log[2]
    delta_inv = pow(-c,-1,17)
    axes = [0,0]
    counts = [0,0]
    buckets = [[[0]*17 for _ in FROB] for _ in range(15)]
    labels = [set() for _ in buckets]
    for (a,b),z in values.items():
        x = MUL[inv][b^MUL[v][a]]
        y = a^x
        assert b==MUL[u][x]^MUL[v][y]
        if not x or not y:
            i = int(x==0)
            axes[i] += trace(z)
            counts[i] += 1
            continue
        s = (log[y]-16*log[x])%255
        r = s%15
        k = (r-s)//15*delta_inv%17
        xx,yy = MUL[FROB[k]][x],MUL[FROB[k]][y]
        assert yy==GAMMA[(16*log[xx]+r)%255]
        labels[r].add(xx)
        buckets[r][k] = [i+j for i,j in zip(buckets[r][k],z)]
    assert counts==[15,15] and all(len(row)==255 for row in labels)
    m = P**n
    f = frobenius(n)
    roots = [[a%m]+[0]*16 for a in axes]
    for row in buckets:
        w = [0]*17
        for z in reversed(row):
            w = [(i+j)%m for i,j in zip(f(w),z)]
        roots.append(w)
    return roots


def norm_factor(w,m=MOD):
    """Newton identities for the monic norm of X-w, low coefficient first."""
    powers = []
    coeff = [1]
    z = ONE
    for k in range(1,18):
        z = mul(z,w,m)
        powers.append(trace(z)%m)
        s = sum(a*b for a,b in zip(coeff,reversed(powers)))
        coeff.append(-s*pow(k,-1,m)%m)
    # Independently substitute the root in the polynomial.
    z = ONE
    for a in coeff[1:]:
        z = schoolbook(z,w,PHI,m)
        z[0] = (z[0]+a)%m
    assert not any(z)
    return coeff[::-1]


def product(factors,m=MOD):
    coeff = [1]
    for row in factors:
        tmp = [0]*(len(coeff)+len(row)-1)
        for i,a in enumerate(coeff):
            for j,b in enumerate(row):
                tmp[i+j] += a*b
        coeff = [x%m for x in tmp]
    return coeff


def check_residue_field():
    # Degree 17 is prime. x^(p^17)=x and gcd(x^p-x,PHI)=1 prove irreducibility.
    assert power(X,P**17,P)==X
    a = PHI[:]
    b = power(X,P,P)
    b[1] = (b[1]-1)%P
    while b:
        while len(a)>=len(b):
            k = a[-1]*pow(b[-1],-1,P)%P
            for j,x in enumerate(reversed(b),1):
                a[-j] = (a[-j]-k*x)%P
            while a and a[-1]==0:
                a.pop()
        a,b = b,a
    assert len(a)==1


def main():
    check_residue_field()
    path = SOURCE/"values.jsonl.gz"
    data = json.loads((SOURCE/"moments.json").read_text())
    rec = json.loads((OUT/"lattice.json").read_text())
    assert data["sha256"]==rec["sha256"]==sha256(path.read_bytes()).hexdigest()
    line, = rec["line_squares"]
    u,v = line["slopes"]
    assert (u,v)==(132,203)
    roots = representatives(read_values(path,expected_data()),u,v)
    assert all(any(x%P for x in w[1:]) for w in roots[2:])
    factors = [[(-w[0])%MOD,1] for w in roots[:2]]+[norm_factor(w) for w in roots[2:]]
    assert len({tuple(x%P for x in row) for row in factors})==17
    coeff = product(factors)
    assert len(coeff)==258 and coeff[-1]==1
    l1 = data["point_sums"][0]
    l2,l3 = next((a,b) for i,j,a,b in data["lines"] if (i,j)==(u,v))
    assert (l1+coeff[-2])%MOD==0
    assert (l2+l1*coeff[-2]+2*coeff[-3])%MOD==0
    assert (l3+l2*coeff[-2]+l1*coeff[-3]+3*coeff[-4])%MOD==0
    first = rec["S1"]
    a,b = first["numerator"]
    d = first["denominator"]
    D = rec["D"]
    assert D%d==0 and line["match"]["denominator"]==D**2
    r,s = line["match"]["numerator"]
    A,B = (D//d)**2*(a*a+2*b*b)-r,(D//d)**2*2*a*b-s
    h = gcd(A,B,2*D**2)
    second = checked(coeff[-3],2*D**2)
    assert second and second["numerator"]==[A//h,B//h] and second["denominator"]==2*D**2//h
    assert checked(coeff[-2],d)==dict(first,numerator=[-a,-b])
    save_once(OUT/"local257.json",dict(sha256=data["sha256"],p=P,precision=N,slopes=[u,v],
              coefficient_order="constant first",coefficients=coeff,factors=factors,
              root_representatives=roots,quadratic_candidates={
                  "256":dict(first,numerator=[-a,-b]),"255":second}))
    print("Local polynomial checked to 213 digits. Degrees",list(map(lambda f:len(f)-1,factors)))
    print("Fixed roots mod 673",[w[0]%P for w in roots[:2]])
    print("First coefficients after the leading term mod 673",[x%P for x in coeff[-2:-5:-1]])
    print("Second coefficient bits",second["bits"],second["denominator"].bit_length())


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    main()
