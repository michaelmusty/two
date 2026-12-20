"""Check exact reductions against the independent D159 Hecke survey and Table 1."""
from collections import Counter
from hashlib import sha256
import json
from math import gcd,lcm
from sage.all import GF, PolynomialRing

from discriminant193 import DIGEST, DEST, integral
from trace187 import save_once

SURVEY=DEST.parent/'frobenius_order_scan_raw.txt'
ORBIT=DEST.parents[2]/'data/computed/constituents.json'


def place(p,generator):
    """Restrict the ideal (p, generator(beta)) in Q(zeta_32)^+ to Q(sqrt(2))."""
    R=PolynomialRing(GF(p),'t')
    t=R.gen()
    m=t**8-8*t**6+20*t**4-16*t**2+2
    h=m.gcd(R(generator))
    assert h.is_irreducible()
    r=(t**4-4*t**2+2)%h
    assert r.degree()==0 and r[0]**2==2
    return int(r[0]),int(h.degree())


def cycles(poly,p,r):
    if r is None:
        F=GF(p**2,'u',modulus=[-2,0,1])
        t=F.gen()
    else:
        F=GF(p)
        t=F(r)
    assert t*t==2
    R=PolynomialRing(F,'x')
    f=R([F(int(a%p))+int(b%p)*t for a,b in poly])
    assert f.degree()==257 and f.is_monic()
    factors=f.factor()
    assert factors.prod()==f and all(m==1 for _,m in factors)
    lengths=Counter(int(h.degree()) for h,m in factors)
    assert sum(e*n for e,n in lengths.items())==257
    return dict(sorted(lengths.items()))


def power(lengths,d):
    result=Counter()
    for e,n in lengths.items():
        k=gcd(e,d)
        result[e//k]+=n*k
    return dict(sorted(result.items()))


def expected(order):
    if order==257:
        return {257:1}
    if order==2:
        return {1:1,2:128}
    assert order>1 and 255%order==0
    return {1:2,order:255//order}


def inputs():
    scan={}
    for line in SURVEY.read_text().splitlines():
        if not line.startswith('RESULT|'):
            continue
        v=dict(pair.split('=',1) for pair in line.split('|')[1:])
        p=int(v['p'])
        r,d=place(p,json.loads(v['gen']))
        assert p**d==int(v['norm']) and p not in scan
        scan[p]=(r,d,int(v['order_a']),int(v['order_b']))
    assert len(scan)==21 and 31 not in scan
    trace=json.loads(ORBIT.read_bytes())['traces']
    for p,gen in [(31,[1,2,0,-4,0,1,0,0]),(97,[1,-12,-4,19,1,-8,0,1])]:
        r,d=place(p,gen)
        assert d==1
        a,b=(trace[str(p)]['1'][k]['frobenius_order'] for k in ('q1','q2'))
        if p in scan:
            r0,d0,a0,b0=scan[p]
            assert d0==d and (a0,b0)==((a,b) if r==r0 else (b,a))
        else:
            scan[p]=(r,d,a,b)
    return scan


def ray_bound():
    """Subgroup killed in any abelian exponent-8 quotient split over 31 and 97."""
    def mul(x,y):
        a,b=x
        c,d=y
        return ((a*c+2*b*d)%32,(a*d+b*c)%32)
    gens=[(3,2),(7,3),(7,-3),(13,6),(13,-6)]
    assert [a*a-2*b*b for a,b in gens]==[1,31,31,97,97] and all(a>0 for a,b in gens)
    H={(1,0)}
    while True:
        new=H|{mul(x,y) for x in H for y in gens}
        if H==new:
            break
        H=new
    U={(i,j) for i in range(1,32,2) for j in range(32)}
    assert H<=U and len(H)==128 and len(U)==512
    return dict(modulus=32,units=len(U),killed_subgroup=len(H),index=len(U)//len(H))


def main():
    _,poly=integral()
    data=[]
    for p,(r,d,a,b) in sorted(inputs().items()):
        computed=[]
        for x in (r,p-r):
            before=cycles(poly,p,x)
            after=power(before,d)
            computed.append(dict(root=x,cycles=list(before.items()),over_F=list(after.items()),
                                 order=lcm(*after)))
        matches=[k for k,pair in [('a',(a,b)),('b',(b,a))]
                 if all(dict(y['over_F'])==expected(o) for y,o in zip(computed,pair))]
        print(p,r,d,a,b,[u['order'] for u in computed],matches,flush=True)
        data.append(dict(p=p,degree=d,a=a,b=b,checks=computed,matches=matches))
    common=set.intersection(*(set(z['matches']) for z in data))
    print('Common labels',common,flush=True)
    assert len(common)==1
    at3=cycles(poly,3,None)
    assert at3=={2:1,5:1,10:1,20:12}
    result=dict(source=DIGEST,scan_sha256=sha256(SURVEY.read_bytes()).hexdigest(),
                constituents_sha256=sha256(ORBIT.read_bytes()).hexdigest(),
                label=next(iter(common)),at_3=list(at3.items()),ray=ray_bound(),data=data)
    # Normalize tuple pairs to avoid any difference after a JSON round trip.
    save_once(DEST/'frobenius.json',json.loads(json.dumps(result)))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    main()
