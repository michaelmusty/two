"""Verify the dyadic field and different via an explicit uniformizer.

The steps in dyadic.json are used only to specify the integral polynomials
and denominators to try. No claimed root valuation or discriminant is needed.
"""
from fractions import Fraction as Q
from hashlib import sha256
from math import comb
import json
import numpy as np

from discriminant193 import integral, DEST, DIGEST
from dyadic193 import ONE, ZERO, BITS, M, isolate, times, expand, pi, sub, mul, val
from trace187 import save_once

N=256
PREC=14
MOD=1<<PREC


def suggested_basis(log):
    phi=[ZERO,ONE]
    basis=[([ONE],Q(0))]
    for row in log:
        i,k,e=row['index'],row['power'],row['step']
        assert row['degree']==len(basis) and len(phi)==len(basis)+1
        t=[ONE]
        new=[]
        for j in range(e):
            new.extend((times(t,f),v+j*Q(row['value'])) for f,v in basis)
            t=times(t,phi)
        if len(new)==N:
            break
        for j,c in enumerate(basis[i][0]):
            t[j]=sub(t[j],mul(pi(k),c))
        phi=t
        basis=new
    assert len(new)==N and all(len(f)==i+1 and f[-1]==ONE for i,(f,_) in enumerate(new))
    return [f for f,_ in new],[int(v) for _,v in new]


def divide(z,k):
    if k<0:
        z=mul(z,pi(-k))
    elif k:
        assert val(z)>=k
        a,b=z
        z=(a>>(k//2), b>>(k//2)) if k%2==0 else (b>>(k//2),a>>(k//2+1))
    return z[0]%MOD,z[1]%MOD


def multiplication(h,basis,den,idx):
    # h is known modulo pi^(2*BITS-80). All operations before the
    # final division use integral polynomials and monic divisors.
    assert 2*BITS-80-2*max(den)>=2*PREC
    assert min(den)==0 and den[0]==0
    mat=np.zeros((2,N,N),dtype=np.int64)
    sparse=[[(i,c) for i,c in enumerate(f[:-1]) if c!=ZERO] for f in basis]
    for i,p in enumerate(basis):
        v=expand(times(p,basis[idx]),h)[0]
        for j in reversed(range(len(v))):
            z=v[j]
            if z==ZERO:
                continue
            mat[:,i,j]=divide(z,den[i]+den[idx]-den[j])
            for l,c in sparse[j]:
                v[l]=sub(v[l],mul(z,c))
    return mat


def minimal(mat):
    # Rows are coordinates of successive powers starting at 1.
    A,B=mat
    V=np.zeros((2,N+1,N),dtype=np.int64)
    V[0,0,0]=1
    for i in range(N):
        x,y=V[:,i,:]
        V[:,i+1,:]=((x@A+2*(y@B))%MOD,(x@B+y@A)%MOD)
    # Solve U * c = - coordinates(t^256) over (Z/2^PREC)[sqrt(2)].
    A,B=V.transpose(0,2,1).copy()
    A[:,-1]*=-1
    B[:,-1]*=-1
    for i in range(N):
        pivot=i+int(np.flatnonzero(A[i:,i]%2)[0])
        for C in A,B:
            C[[pivot,i]]=C[[i,pivot]]
        a,b=int(A[i,i]),int(B[i,i])
        inv=pow(a*a-2*b*b,-1,MOD)
        u,v=(a*inv)%MOD,(-b*inv)%MOD
        x=(A[i]*u+2*B[i]*v)%MOD
        y=(B[i]*u+A[i]*v)%MOD
        U=A[:,i:i+1].copy()
        W=B[:,i:i+1].copy()
        A[:]=(A-U*x-2*W*y)%MOD
        B[:]=(B-U*y-W*x)%MOD
        A[i],B[i]=x,y
    assert np.array_equal(A[:,:N],np.eye(N,dtype=np.int64)) and not B[:,:N].any()
    coeff=np.array([np.append(A[:,-1],1),np.append(B[:,-1],0)])
    x,y=coeff
    assert not ((x@V[0]+2*(y@V[1]))%MOD).any()
    assert not ((y@V[0]+x@V[1])%MOD).any()
    return list(zip(map(int,x),map(int,y)))


def polygon(coeff):
    # Nonzero terms in the j-th Taylor coefficient have distinct
    # valuations modulo N. Record only valuations determined by PREC.
    vertices=[]
    for j in range(1,N+1):
        v=min(N*min(val(c)+2*((d&-d).bit_length()-1),2*PREC)+k-j
              for k,c in enumerate(coeff) if k>=j for d in [comb(k,j)])
        if v>=2*PREC*N:
            assert j>1 and vertices[0][1]<2*PREC*N and j<N
            continue
        while len(vertices)>1:
            (x,y),(a,b)=vertices[-2:]
            if (v-b)*(a-x)>(b-y)*(j-a):
                break
            vertices.pop()
        vertices.append((j,v))
    return vertices


def main():
    _,f=integral()
    h=isolate([(int(a%M),int(b%M)) for a,b in f])
    raw=(DEST/'dyadic.json').read_bytes()
    basis,den=suggested_basis(json.loads(raw)['steps'])
    assert den[247]==166
    mat=multiplication(h,basis,den,247)
    coeff=minimal(mat)
    assert val(coeff[0])==1 and all(val(c)>=1 for c in coeff[:-1])
    vertices=polygon(coeff)
    diff=vertices[0][1]
    assert diff==json.loads(raw)['relative']==2142
    print('Eisenstein, different exponent',diff,'polygon',vertices)
    save_once(DEST/'eisenstein.json',dict(source=DIGEST,recipe_sha256=sha256(raw).hexdigest(),
                                         basis_index=247,denominator_exponent=166,
                                         precision_bits=PREC,coefficients=coeff,
                                         polygon=vertices,different=diff))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    main()
