"""Offline bounded recognition for D188, using only integer arithmetic."""
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
from math import gcd, isqrt
import json

from correlations188 import OUT, SOURCE
from pairing import isotropic
from trace187 import P, N, save_once
from worker187 import MOD

TRAINS = (180,197,205)
LIMIT = 2**820
FACTORS = {2:19,3:24,7:4,701:4,2459:4,14423:4,1783867:4,5620469:4}


@lru_cache(None)
def generator(n):
    # (-31+12*sqrt(2))^n generates the embedding ideal, up to units.
    # Keep the embeddings balanced by multiplying by +/-1 + sqrt(2).
    a,b = 1,0
    for _ in range(n):
        a,b = -31*a+24*b,12*a-31*b
        while True:
            c,d = min(((a,b),(a+2*b,a+b),(-a+2*b,a-b)),key=lambda z:z[0]**2+2*z[1]**2)
            if (a,b)==(c,d):
                break
            a,b = c,d
    m = P**n
    assert abs(a*a-2*b*b)==m
    root = -a*pow(b,-1,m)%m
    assert root%P==283 and root*root%m==2
    return a,b,root


def recover(v,den,train):
    """Find *every* solution r+s*sqrt(2) of size < LIMIT per coordinate.

    A solution forces the quotient by a+b*sqrt(2) to round coordinatewise.
    The explicit inequality checks the completeness of this step.
    """
    assert den>0 and den%P and 0<train<N
    a,b,_ = generator(train)
    norm = a*a-2*b*b
    m = abs(norm)
    assert 2*LIMIT*(abs(a)+2*abs(b))<m
    z = (v*den)%m
    i,j = ((t*(norm//m)+m//2)//m for t in (z*a,-z*b))
    r,s = z-i*a-2*j*b,-i*b-j*a
    if max(abs(r),abs(s))>=LIMIT or (r+s*generator(N)[2]-v*den)%MOD:
        return None
    g = gcd(r,s,den)
    return {"numerator":[r//g,s//g],"denominator":den//g,
            "bits":(max(abs(r),abs(s),den)//g).bit_length()}


def checked(v,den):
    hits = [recover(v,den,n) for n in TRAINS]
    assert hits.count(hits[0])==len(hits)
    return hits[0]


def groups(mult):
    seen = set()
    for j in range(255):
        if j in seen:
            continue
        g = sorted({j*mult**k%255 for k in range(8)})
        assert not seen.intersection(g)
        seen.update(g)
        yield g
    assert len(seen)==255


def scale(data):
    trials = json.loads((SOURCE/"first_trace.json").read_text())
    assert trials["sha256"]==data["sha256"]
    matches = [t for t in trials["trials"] if t["match"]]
    assert len(matches)==12
    s1,s2,_ = data["point_sums"]
    d = 1
    for p,e in FACTORS.items():
        assert all(p%i for i in range(2,isqrt(p)+1))
        d *= p**e
    first = checked(s1,d)
    assert first and first["denominator"]==d and first["numerator"][1]
    # Independently check the successful subfield embeddings of D187.
    for trial in matches:
        hit = trial["match"]
        assert trial["degree"] in (2,4) and hit["denominator"]==d
        if trial["degree"]==2:
            a,b = hit["numerator"]
            root = trial["root"]
        else:
            c,r,b,s = hit["numerator"]
            assert r==s==0
            a,root = c+2*b,(trial["root"]**2-2)%P
        assert root in (283,390)
        assert [a,b if root==283 else -b]==first["numerator"]
    # Search *only* S2, without any line data, for the first power of 2
    # multiplying d^2 which admits a bounded Q(sqrt(2)) reconstruction.
    for k in range(32):
        second = checked(s2,d*d*2**k)
        if second:
            break
    assert second and k==16 and second["denominator"]==d*d*2**k
    return first,second,isqrt(second["denominator"])


def scan(lines,den):
    assert [(u,v) for u,v,*_ in lines]==list(combinations(isotropic(),2))
    return [{"slopes":[u,v],"match":hit} for u,v,z,*_ in lines if (hit:=checked(z,den))]


def verify():
    def read(name):
        return json.loads((OUT/name).read_text())
    digest = sha256((SOURCE/"values.jsonl.gz").read_bytes()).hexdigest()
    data = json.loads((SOURCE/"moments.json").read_text())
    assert data["sha256"]==digest and data["precision"]==N
    first,second,D = scale(data)
    print("Recovered the scale from point sums alone. D/d =",D//first["denominator"])
    lines = scan(data["lines"],D**2)
    assert len(lines)==1
    pair = lines[0]["slopes"]
    print("Line-square survivor",pair,flush=True)
    order = read("order17.json")
    offsets = read("offsets.json")
    assert order["sha256"]==offsets["sha256"]==digest and offsets["slopes"]==pair
    alternate = scan(order["lines"],D**2)
    print("Order-17 survivors",[h["slopes"] for h in alternate],flush=True)
    raw = offsets["values"]
    assert len(raw)==255 and all(x==raw[-j] for j,x in enumerate(raw))
    assert raw[0]==data["point_sums"][1]
    assert sum(raw)%MOD==next(x for u,v,x,_ in data["lines"] if [u,v]==pair)
    assert order["offsets"]==[15,30,60,120]
    assert 2*sum(raw[j] for j in order["offsets"])%MOD==next(
        x for u,v,x in order["lines"] if [u,v]==pair)
    report = dict(sha256=digest,root=283,training=list(TRAINS),bound_exclusive=LIMIT,
                  S1=first,S2=second,D=D,line_squares=lines,order17=alternate)
    for mult in (2,4,16,1):
        orbits = list(groups(mult))
        hits = []
        for g in orbits:
            z = sum(raw[j] for j in g)%MOD
            if hit:=checked(z,D**2):
                hits.append(dict(offsets=g,match=hit))
        print("Multiplier",mult,"matches",len(hits),"of",len(orbits),
              "largest primitive bits",max(t["match"]["bits"] for t in hits))
        report["multiplier_"+str(mult)] = hits
    save_once(OUT/"recognition.json",report)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    verify()
