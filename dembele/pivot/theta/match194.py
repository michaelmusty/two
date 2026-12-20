"""Blind matching of Frobenius classes via the D194 quartic candidates."""
from hashlib import sha256
from math import comb,gcd
import json
import time

import numpy as np
from sage.all import GF,PolynomialRing

from cross194 import DEST,DIGEST,classes,grouped
from binary194 import INF,INV,MUL,circle,mask,minimal
from discriminant193 import integral
from frobenius193 import SURVEY,inputs
from trace187 import save_once


def triples(n):
    # Representatives under simultaneous translation of the moving indices.
    # Retain the smallest ordered gap vector up to rotation. For n=255
    # the only short orbit has three equally spaced points plus one fixed.
    blocks=[]
    for i in range(1,255):
        j,k=np.triu_indices(256-i,1)
        j+=i+1
        k+=i+1
        moving=k<n
        d1=j-i
        d2=k-j
        d3=n-k
        candidate=(i<=d1)&(i<=d2)&(i<=d3)
        candidate&=(i!=d1)|(d1<=d2)
        candidate&=(i!=d2)|(d1<=d3)
        candidate&=(i!=d3)|(d1<=i)
        # Ties between consecutive minimal gaps when three are equal.
        candidate&=~((i==d3)&(i==d1)&(d2>i))
        tri=(i<=j-i)&(i<=n-j)&((i<n-j)|(j-i<=i))
        keep=np.where(moving,candidate,np.where(j<n,tri,i<=n-i))
        blocks.append(np.array([np.full(keep.sum(),i),j[keep],k[keep]],dtype=np.int16))
    ii,jj,kk=np.hstack(blocks)
    short=(ii==85)&(jj==170)&(kk>=n) if n==255 else np.zeros(len(ii),dtype=bool)
    assert len(ii)*n-int(short.sum())*(n-n//3)==comb(257,4)
    return ii,jj,kk,short


def choices(n,labels,index):
    """An unordered cross-ratio class, merged under fourth powers."""
    row,tr=circle(n)
    ii,jj,kk,short=triples(n)
    group=grouped(labels,index,2)
    ids={slot:g for g,slots in enumerate(group) for slot in slots}
    tab=np.zeros((256,256),dtype=np.uint8)
    for a in range(1,256):
        for b in range(1,256):
            if a!=b:
                tab[a,b]=ids[index[MUL[a][INV[b]]]]
    seen=set()
    options=[]
    for m in range(1,n):
        if m in seen or gcd(m,n)>1:
            continue
        # Frobenius speeds related by a fourth power give identical sums.
        orbit={m*pow(4,k,n)%n for k in range(8)}
        seen.update(orbit)
        z=[row[m*i%n] for i in range(n)]
        if n==255:
            z+=[0,INF]
        assert len(set(z))==257
        # Move z[0] to infinity. Each other image is finite.
        y=np.array(z if z[0]==INF else [0 if a==INF else INV[a^z[0]] for a in z],dtype=np.uint16)
        slots=tab[y[ii]^y[jj],y[ii]^y[kk]]
        counts=np.bincount(slots,weights=np.where(short,n//3,n))
        assert counts.sum()==comb(257,4)
        options.append((m,minimal(tr[m]),slots))
    assert len(options)==32 and len(seen)==(128 if n==255 else 256)
    return options,(ii,jj,kk,short)


def powers(f,p,n):
    """Rows are coefficients of the full Frobenius orbit in Fp[X]/h."""
    parts=list(f.factor())
    assert all(e==1 for _,e in parts)
    h,=[a for a,_ in parts if a.degree()==n]
    fixed=sorted(int(-a[0]) for a,_ in parts if a.degree()==1)
    assert len(fixed)==257-n
    w=f.parent().gen()
    A=np.zeros((257,n),dtype=np.float64)
    for i in range(n):
        A[i,:w.degree()+1]=[int(x) for x in w]
        w=pow(w,p,h)
    assert w==f.parent().gen()
    A[n:,0]=fixed
    # S_i = Tr(X^i), computed using Newton's identities and h(X)=0.
    coeff=[int(a) for a in h][::-1]
    S=[n%p]
    for i in range(1,3*n):
        v=sum(coeff[k]*S[i-k] for k in range(1,min(i,n+1)))
        if i<=n:
            v+=i*coeff[i]
        S.append(-v%p)
    return A,np.array(S,dtype=np.float64)


def traces(f,p,n,indices):
    """Return the trace over each 4-set orbit, dividing by the stabilizer."""
    ii,jj,kk,short=indices
    A,S=powers(f,p,n)
    # All BLAS dot products have nonnegative integer inputs below p and
    # at most n terms. These sums fit exactly in the 53-bit significand.
    assert n*p*p<2**53 and comb(257,4)*p<2**53
    windows=np.lib.stride_tricks.sliding_window_view
    D=(A@windows(S[1:3*n-1],n).T.copy())%p
    X=np.empty(len(ii),dtype=np.int64)
    for b in range(1,int(ii[-1])+1):
        start,stop=np.searchsorted(ii,[b,b+1])
        if start==stop:
            continue
        hankel=windows(D[b],n).copy()
        B=((A@hankel)%p)@A.T
        values=B[jj[start:stop],kk[start:stop]]
        assert np.array_equal(values,values.astype(np.int64))
        X[start:stop]=values.astype(np.int64)%p
    X[short]=X[short]*pow(3,-1,p)%p
    assert int(X.sum())%p==int(f[253])
    return X


def survey():
    table=inputs()
    # The two T31 factors used to define the two constituents in script 01.
    masks={31:[mask('t^8+t^4+t^3+t+1'),mask('t^8+t^6+t^5+t^2+1')]}
    for line in SURVEY.read_text().splitlines():
        if line.startswith('RESULT|'):
            v=dict(s.split('=',1) for s in line.split('|')[1:])
            masks[int(v['p'])]=[mask(v['min_a']),mask(v['min_b'])]
    for p,(r,d,a,b) in sorted(table.items()):
        if d!=1:
            continue
        for root,order,expected in ((r,b,masks[p][1]),(p-r,a,masks[p][0])):
            if order in (255,257):
                yield p,root,order,expected


def main():
    start=time.monotonic()
    _,poly=integral()
    raw=(DEST/'quartics.json').read_bytes()
    quartics=json.loads(raw)
    assert quartics['source']==DIGEST
    labels,index=classes()
    group=grouped(labels,index,2)
    records=[]
    for n in (255,257):
        options,indices=choices(n,labels,index)
        print('Cycle',n,'orbits',len(indices[0]),'elapsed',round(time.monotonic()-start,1),flush=True)
        for p,r,order,expected in survey():
            if order!=n:
                continue
            assert r*r%p==2
            f=PolynomialRing(GF(p),'X')([(int(a%p)+r*int(b%p))%p for a,b in poly])
            X=traces(f,p,n,indices)
            target=[]
            for slots,entry in zip(group,quartics['orbits']['2']):
                assert entry['labels']==[labels[i] for i in slots]
                a,b=entry['integral']
                target.append((a+b*r)%p)
            hits=[]
            for m,trace,slots in options:
                totals=(np.bincount(slots,weights=X).astype(np.int64)%p).tolist()
                if totals==target:
                    hits.append((m,trace))
            print('p',p,'root',r,'hits',hits,'Hecke',expected,'elapsed',round(time.monotonic()-start,1),flush=True)
            records.append(dict(p=p,root=r,order=n,expected=expected,hits=hits,values=target))
    assert records and all(len(e['hits'])==1 and e['hits'][0][1]==e['expected'] for e in records)
    save_once(DEST/'matches.json',dict(source=DIGEST,quartics_sha256=sha256(raw).hexdigest(),records=records))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    main()
