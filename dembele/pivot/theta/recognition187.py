"""Held-out reconstruction of the D187 trace and line moments. Run with Sage."""
from functools import lru_cache
from math import gcd, lcm
import json
from pathlib import Path
from sage.all import ZZ, matrix

from trace187 import P, N, save_once

# Real cyclotomic tower. Use powers of the displayed root for coefficients.
POLYS = {1:[0,1], 2:[-2,0,1], 4:[2,0,-4,0,1], 8:[2,0,-16,0,20,0,-8,0,1]}
CONTROL_D = (7*701*1783867)**4


def evaluate(poly,x,m):
    z = 0
    for c in reversed(poly):
        z = (z*x+c)%m
    return z


@lru_cache(None)
def roots(d,n,p=P):
    poly = POLYS[d]
    der = [i*c for i,c in enumerate(poly)][1:]
    ans = []
    for x in range(p):
        if evaluate(poly,x,p):
            continue
        e = 1
        while e<n:
            e = min(2*e,n)
            m = p**e
            x = (x-evaluate(poly,x,m)*pow(evaluate(der,x,m),-1,m))%m
        assert evaluate(poly,x,p**n)==0
        ans.append(x)
    assert len(ans)==d
    return ans


def centered(x,m):
    return (x+m//2)%m-m//2


@lru_cache(None)
def kernel(d,x,m):
    # Rows annihilate (1,x,...,x^(d-1)) modulo m.
    return [[m]+[0]*(d-1)]+[[-centered(pow(x,j,m),m)]+[int(j==k) for k in range(1,d)]
                              for j in range(1,d)]


def candidate(co,den,v,x,mod):
    g = gcd(*co,den)
    if den==0 or g==0:
        return None
    g = g if den>0 else -g
    co,den = [a//g for a in co],den//g
    if gcd(den,mod)!=1 or (evaluate(co,x,mod)-den*v)%mod:
        return None
    return {"numerator":co,"denominator":den,
            "bits":max(abs(a).bit_length() for a in co+[den])}


def rational(v,d,x,p,n,train,weight=1):
    # Seek A(x)/(c*weight). The last column balances c*weight against A.
    # Only the training residue enters LLL. Hold out n-train digits.
    assert 0<train<n and weight>0 and weight%p
    m = p**train
    target = (v%m)*weight%m
    B = [row+[0] for row in kernel(d,x%m,m)]
    B.append([target]+[0]*(d-1)+[weight])
    L = matrix(ZZ,B).LLL()
    lengths = []
    for r in L.rows():
        z = list(map(int,r))
        if z[-1]==0:
            continue
        lengths.append(max(abs(a).bit_length() for a in z))
        ans = candidate(z[:-1],z[-1],v,x,p**n)
        if ans:
            return ans,min(lengths)
    return None,min(lengths)


@lru_cache(None)
def planes(d,x,m):
    # Exact Babai nearest plane for repeated integer reconstructions.
    B = matrix(ZZ,kernel(d,x,m)).LLL()
    G,_ = B.gram_schmidt()
    data = []
    for r,g in zip(B.rows(),G.rows()):
        scale = lcm(*(int(a.denominator()) for a in g))
        normal = [int(a*scale) for a in g]
        row = list(map(int,r))
        norm = sum(a*b for a,b in zip(normal,row))
        assert norm>0
        data.append((row,normal,norm))
    return data[::-1]


def scaled(v,d,x,p,n,train,den):
    # Find a small representative of the coset with a prescribed denominator.
    assert 0<train<n and den>0 and den%p
    m = p**train
    co = [v*den%m]+[0]*(d-1)
    for row,normal,norm in planes(d,x%m,m):
        q = (sum(a*b for a,b in zip(normal,co))+norm//2)//norm
        co = [a-q*b for a,b in zip(co,row)]
    return candidate(co,den,v,x,p**n)


def first_trace(v,n=N,trains=(180,197)):
    trials = []
    for d in POLYS:
        for x in roots(d,n):
            for train in trains:
                for weight in (1,CONTROL_D):
                    a,bits = rational(v,d,x,P,n,train,weight)
                    trials.append({"degree":d,"root":x%P,"train":train,
                                   "weight":weight,"trial_bits":bits,"match":a})
    return trials


def try_moments(v,k,n,trials,trains=(180,197)):
    # A single embedding per degree suffices to search for small coefficients
    # in a fixed power basis. The other embeddings are conjugate. A negative
    # lattice test is only a statement about this search.
    hits = []
    scales = {a["match"]["denominator"] for a in trials if a["match"]}
    for d in POLYS:
        x = roots(d,n)[0]
        for train in trains:
            for den in sorted(scales):
                a = scaled(v,d,x,P,n,train,den**k)
                if a:
                    hits.append(dict(a,degree=d,root=x%P,train=train,scale=den))
            if not hits:
                a,_ = rational(v,d,x,P,n,train)
                if a:
                    hits.append(dict(a,degree=d,root=x%P,train=train,scale=None))
            if hits:
                return hits
    return hits


def recognize(root,points_only=False):
    data = json.loads((root/"points.json").read_text())
    assert data["precision"]==N and data["records"]==3855
    sums = data["point_sums"]
    assert [z%P for z in sums]==[401,626,554]
    trials = first_trace(sums[0])
    matches = [t for t in trials if t["match"]]
    print("First-trace matches",len(matches),"of",len(trials),"trials",flush=True)
    for d in POLYS:
        print("degree",d,"smallest unweighted training bits",
              min(t["trial_bits"] for t in trials if t["degree"]==d and t["weight"]==1 and t["train"]==180))
    first = {"sha256":data["sha256"],"trials":trials}
    save_once(root/"first_trace.json",first)
    if points_only:
        return
    full = json.loads((root/"moments.json").read_text())
    assert all(full[k]==v for k,v in data.items()) and len(full["lines"])==136
    other = [try_moments(sums[k-1],k,N,trials) for k in (2,3)]
    lines = []
    for i,(u,v,m2,m3) in enumerate(full["lines"]):
        hits = [try_moments(z,k,N,trials) for k,z in [(2,m2),(3,m3)]]
        if any(hits):
            lines.append({"slopes":[u,v],"matches":hits})
        if (i+1)%16==0:
            print(i+1,"candidates checked",flush=True)
    print("Candidate pairs with a match",len(lines),flush=True)
    save_once(root/"recognition.json",{"sha256":data["sha256"],"point_matches":other,
                                       "line_matches":lines})


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("root",type=Path,nargs="?",default=Path(__file__).resolve().parent)
    ap.add_argument("--points-only",action="store_true")
    args = ap.parse_args()
    recognize(args.root,args.points_only)
