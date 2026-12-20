"""Reconstruct the character matrix in the quadratic basis, using no new point lifts."""
from hashlib import sha256
from itertools import combinations_with_replacement
import json

import gmpy2 as g
from sage.all import ZZ,identity_matrix,matrix,vector

from basis195 import HIGH,CACHE,log,read,reciprocal,store
from bounds190 import box
from correlations188 import trace_row
from cubic195 import (P,N,SOURCE,DIGEST,DEST,REPS,FROB,INF,MUL,INV,
                      buckets,detexp,expand,load,omega,integral)
from trace187 import frobenius,mul,save_once
from verify188 import generator

OLD_TRAIN=(480,496)
NEW_TRAIN=(544,560)


def slices():
    j=0
    for i in REPS:
        d=1 if i in (0,INF) else 17
        yield i,slice(j,j+d)
        j+=d
    assert j==257


def trace_form():
    G=identity_matrix(ZZ,257)
    H=matrix(ZZ,[trace_row(list(r)) for r in identity_matrix(ZZ,17).rows()])
    for i,I in slices():
        if i not in (0,INF):
            G[I,I]=H
    return G


def compressed(z,n):
    """Operator with kernel chi(det(e_i,e_j)) on the Frobenius invariant vectors."""
    m=P**n
    H=matrix(ZZ,257,257)
    F=identity_matrix(ZZ,17)
    step=frobenius(n)
    S=matrix(ZZ,[step([int(x) for x in row]) for row in F.rows()]).transpose()
    orbit=[]
    for j in range(17):
        orbit.append(F)
        F=F*S%m
    assert F==identity_matrix(ZZ,17)
    roots=[1,int(z),-int(z)-1]
    for i,I in slices():
        for j,J in slices():
            if j in (0,INF):
                if i!=j:
                    H[I.start,J.start]=roots[detexp(i,j)]
                continue
            b=[matrix(ZZ,17,17) for _ in range(3)]
            for t,A in zip(FROB,orbit):
                k=MUL[j][INV[MUL[t][t]]]
                if i!=k:
                    b[detexp(i,k)]+=A
            U=(b[0]-b[2]+int(z)*(b[1]-b[2]))%m
            if i in (0,INF):
                assert not U[1:]
                U=U[:1,:]
            H[I,J]=U
    T=trace_form()*H%m
    assert T.is_symmetric()
    return T


def split(x,y,n):
    m=g.mpz(P**n)
    z=g.mpz(omega(n))
    den=g.invert(2*z+1,m)
    def row(u,v):
        b=(u-v)*den%m
        return (u-z*b)%m,b
    return [row(int(u),int(v)) for u,v in zip(x,y)]


def recognize(rows,n,training):
    """Two reconstructions, with every candidate checked to the full precision."""
    params=[tuple(map(g.mpz,box(k))) for k in training]
    m=g.mpz(P**n)
    t=g.mpz(generator(n)[2])
    def pair(u):
        prev=None
        for a,b,q,e,bits in params:
            h=u%q
            r=(e*a*h+q//2)//q
            s=(-e*b*h+q//2)//q
            x,y=h-a*r-2*b*s,-b*r-a*s
            assert max(abs(x).bit_length(),abs(y).bit_length())<=bits
            assert (x+y*t-u)%m==0
            assert prev in (None,(x,y))
            prev=(x,y)
        return int(x),int(y)
    return [[pair(x),pair(y)] for x,y in rows]


def project(rows,z,n):
    m=g.mpz(P**n)
    t=g.mpz(generator(n)[2])
    return vector(ZZ,[(x+y*t+z*(a+b*t))%m for (x,y),(a,b) in rows])


def initial(V,splits,s):
    m=g.mpz(P**N)
    z=omega(N)
    out=[]
    T=(V%int(m)).transpose()*trace_form()%int(m)
    for root in (z,m-1-z):
        a,w=expand(splits,g.mpz(root),s,N)
        data=[]
        for i,I in slices():
            assert [int(x) for x in (4*V[I,1]%int(m)).list()]==a[i][:I.stop-I.start]
            row=mul(w[i],mul(w[i],w[i],m),m)
            data.extend(row[:I.stop-I.start])
        out.append(T*vector(ZZ,data)%int(m))
    return recognize(split(*out,N),N,OLD_TRAIN)


def lift_w(V,R,splits,s,coords,z,n):
    m=g.mpz(P**n)
    lo=g.mpz(P**N)
    small=m//lo
    _,w=expand(splits,z%lo,s,N)
    target=V*(R*project(coords,z,n)%int(m))%int(m)
    D=matrix(ZZ,257,257)
    for i,I in slices():
        a=w[i]
        sq=mul(a,a,m)
        err=mul(sq,a,m)
        h=I.stop-I.start
        expected=[int(t) for t in target[I]]+[0]*(17-h)
        delta=[x-y for x,y in zip(expected,err)]
        assert not any(x%lo for x in delta)
        inv=reciprocal([3*x%small for x in sq],n-N)
        step=mul([x//lo for x in delta],inv,small)
        b=[(x+lo*y)%m for x,y in zip(a,step)]
        assert mul(b,mul(b,b,m),m)==expected
        assert h==17 or not any(b[1:])
        for k in range(h):
            D[I,I.start+k]=matrix(ZZ,h,1,b[:h])
            b=[-131*b[-1]%m,(b[0]-b[-1])%m]+b[1:16]
    return D


def upper(A):
    return [A[i,j] for i,j in combinations_with_replacement(range(257),2)]


def height(rows):
    return max(abs(a).bit_length() for row in rows for pair in row for a in pair)


def main():
    n=HIGH
    m=P**n
    values,source=load(N)
    splits=buckets(values,N)
    del values
    s=integral()[0]
    V=read('V',n)
    R=read('R',n)
    log('Read basis')
    coords=initial(V,splits,s)
    log('Cubics',len(coords),height(coords))
    pilot=json.loads((DEST/'moments.json').read_bytes())
    assert pilot['archive']==source
    def times(row,d):
        return [[d*x,d*y] for x,y in row]
    obs=pilot['moments']
    assert times(coords[0],1)==obs['a0'] and times(coords[1],4)==obs['a1']
    save_once(DEST/'cubics.json',dict(polynomial=DIGEST,archive=source,training=OLD_TRAIN,
                                precision=N,coordinates=coords))
    z=g.mpz(omega(n))
    pair=[]
    for h,root in enumerate((z,m-1-z)):
        name=f'Q{h}'
        D=lift_w(V,R,splits,s,coords,root,n)
        log('Checked cubic lifts',h)
        T=compressed(root,n)
        log('Symmetric character form',h)
        L=D*V%m
        del D
        Q=L.transpose()*(T*L%m)%m
        del L,T
        assert Q.is_symmetric()
        log('Matrix',h,store(name,Q,n))
        pair.append(upper(Q))
        del Q
    rows=recognize(split(*pair,n),n,NEW_TRAIN)
    assert len(rows)==33153
    for index,k,key in [(0,1,'q00'),(1,4,'q01'),(257,16,'q11')]:
        assert times(rows[index],k)==obs[key]
    log('Recognized',len(rows),'entries. Maximum bits',height(rows))
    record=dict(polynomial=DIGEST,archive=source,training=NEW_TRAIN,precision=n,
                count=len(rows),max_bits=height(rows),order='upper triangle by row')
    # Four signed little-endian coordinates per entry in basis 1,sqrt(2),omega,sqrt(2)*omega.
    width=(height(rows)+8)//8
    body=b''.join(a.to_bytes(width,'little',signed=True) for row in rows for coef in row for a in coef)
    record.update(width=width,sha256=sha256(body).hexdigest())
    path=DEST/'pairs.bin'
    if path.exists():
        assert path.read_bytes()==body
    else:
        tmp=path.with_suffix('.part')
        tmp.write_bytes(body)
        tmp.replace(path)
    save_once(DEST/'pairs.json',record)
    log(record)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    main()
