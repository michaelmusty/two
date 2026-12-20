"""Frobenius trace polynomials via a few cubic cross ratios on a single cycle."""
from functools import lru_cache
from hashlib import sha256
from math import gcd
import json

import numpy as np
from sage.all import GF,PolynomialRing,ZZ,matrix

from audit196 import DEST as D196,rows
from check195 import coordinates,sym
from discriminant193 import DIGEST
from frobenius193 import SURVEY,DEST as D193
from labels198 import DEST
from binary194 import GAMMA,detexp,circle,mask,minimal
from trace187 import save_once


@lru_cache(None)
def possibilities(n):
    if n==257:
        orbit,tr=circle(n)
    else:
        assert 255%n==0
        orbit=GAMMA[::255//n]
    result={}
    for m in range(1,n):
        if gcd(m,n)!=1:
            continue
        points=[orbit[i*m%n] for i in range(n)]
        def edge(i,j):
            return detexp(points[i],points[j])
        colors=tuple((edge(0,j)+edge(1,j+1)-edge(0,j+1)-edge(1,j))%3 for j in range(2,n-1))
        # For a split torus we square its matrix trace, leaving its
        # minimal polynomial over the binary field unchanged.
        a=tr[m] if n==257 else points[1]^points[-1]
        result.setdefault(colors,set()).add(minimal(a))
    assert all(len(v)==1 for v in result.values())
    return {k:next(iter(v)) for k,v in result.items()}


def identify(n,p,d,f,U,t,r):
    if n in (2,3):
        return n,[],None
    assert U is not None
    R=PolynomialRing(GF(p),'x')
    h=min((g for g,e in R(f.astype(int).tolist()).factor() if g.degree()==n),
          key=lambda g:list(map(int,g.list())))
    X=R.gen()
    assert h.is_irreducible() and gcd(n,d)==1
    # Rows of V are X^i mod h. F maps coefficient rows to p^d powers.
    def mat(root,length):
        W=np.zeros((length,n))
        v=R.one()
        for i in range(length):
            W[i,:v.degree()+1]=[int(x) for x in v]
            v=v*root%h
        return W
    V=mat(X,257)
    F=mat(pow(X,p**d,h),n)
    W=V.T@U%p
    assert 257*p*p<2**53
    # Work formally in omega so the same check covers both choices.
    L=[]
    for k in (0,2):
        T=sym([(row[k]+row[k+1]*r)%p for row in t])
        L.append((W@T%p)@W.T%p)
    ind=np.add.outer(np.arange(n),np.arange(n)).ravel()
    def poly(v):
        return R(v.astype(np.int64).tolist())
    def step():
        obs=[]
        for i in range(2):
            L[i]=L[i]@F%p
            obs.append(poly(np.bincount(ind,weights=L[i].ravel())%p)%h)
        return tuple(obs)
    def frob(v):
        return tuple(pow(g,p**d,h) for g in v)
    def product(x,y):
        a,b=x
        u,v=y
        return ((a*u-b*v)%h,(a*v+b*u-b*v)%h)
    def rotate(x):
        return (-x[1],x[0]-x[1])
    results=possibilities(n)
    base=step()
    mid=step()
    observed=[]
    for j in range(2,n-1):
        high=step()
        left=product(mid,frob(mid))
        right=product(high,frob(base))
        assert any(right)
        l,=[k for k,y in enumerate((right,rotate(right),rotate(rotate(right)))) if left==y]
        observed.append(l)
        results={s:v for s,v in results.items() if s[j-2]==l}
        assert results
        if len(set(results.values()))==1:
            return next(iter(results.values())),observed,list(map(int,h.list()))
        base,mid=mid,high
    raise AssertionError('Insufficient colors')


def change_basis(p,r,bc,t):
    """Replace a nonconstant basis vector by a lift of the kernel divided by p."""
    m=p**3
    a=r
    for _ in range(2):
        a=(a-(a*a-2)*pow(2*a,-1,m))%m
    assert a%p==r and a*a%m==2
    def build(table):
        return matrix(ZZ,sym([(x+y*a)%m for x,y in table]).astype(np.int64).tolist())
    B,C=build(bc[:len(t)]),build(bc[len(t):])
    v,=B.change_ring(GF(p)).right_kernel().basis()
    v=v.lift()
    i=next(j for j in range(1,257) if v[j]%p)
    def replace(A):
        w=A*v
        y=v*w
        assert not any(w%p) and y%(p*p)==0
        for j in range(257):
            A[i,j]=A[j,i]=w[j]//p
        A[i,i]=y//(p*p)
        return [int(A[u,j]%p) for u in range(257) for j in range(u,257)]
    b=[(x,0) for x in replace(B)+replace(C)]
    z=replace(build([q[:2] for q in t]))
    w=replace(build([q[2:] for q in t]))
    return b,[(x,0,y,0) for x,y in zip(z,w)],dict(index=i,vector=list(map(int,v)))


def main():
    data_path=D196/'cache/input.bin'
    digest=sha256(data_path.read_bytes()).hexdigest()
    assert digest==json.loads((DEST/'labels.json').read_bytes())['proof_data']
    poly,B,C,c,t=rows(data_path)
    bc=B+C
    masks={31:[283,357]}
    for line in SURVEY.read_text().splitlines():
        if line.startswith('RESULT|'):
            v=dict(s.split('=',1) for s in line.split('|')[1:])
            masks[int(v['p'])]=[mask(v['min_a']),mask(v['min_b'])]
    report=json.loads((D193/'frobenius.json').read_bytes())
    assert report['source']==DIGEST and report['scan_sha256']==sha256(SURVEY.read_bytes()).hexdigest()
    records=[]
    for item in report['data']:
        p,d=item['p'],item['degree']
        for j,test in enumerate(item['checks']):
            r,n=test['root'],test['order']
            f,U=coordinates(p,r,poly,bc)
            local=t
            correction=None
            if U is None and n>3:
                new,local,correction=change_basis(p,r,bc,t)
                f,U=coordinates(p,r,poly,new)
            got,obs,h=identify(n,p,d,f,U,local,r)
            expected=masks[p][1-j]
            print(p,r,n,got,expected,'colors',obs,'singular',U is None,flush=True)
            assert got==expected
            records.append(dict(p=p,sqrt2=r,order=n,d=d,trace_mask=got,expected=expected,
                                colors=obs,factor=h,correction=correction))
    assert len(records)==44
    hits=sum(row['trace_mask'] is not None for row in records)
    print('Matches',hits,'of',len(records))
    if hits==len(records):
        save_once(DEST/'traces.json',dict(proof_data=digest,source=DIGEST,records=records))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    main()
