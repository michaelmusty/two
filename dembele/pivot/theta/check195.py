"""Check the pair identity modulo split primes, without using the point labels."""
from hashlib import sha256
import json
import sys
import numpy as np
from sage.all import ZZ,GF,PolynomialRing,matrix

from discriminant193 import DIGEST,SOURCE,integral
from trace187 import P,save_once

DEST=SOURCE.parent.parent/'theta_d195'
N=257
UP=np.triu_indices(N)
PRIMES=(31,97,193,313,673)


def inputs():
    from basis195 import coefficients
    pairs,scale=coefficients()
    s,f=integral()
    assert s==4*scale
    cubic=json.loads((DEST/'cubics.json').read_bytes())
    record=json.loads((DEST/'pairs.json').read_bytes())
    assert record['polynomial']==cubic['polynomial']==DIGEST
    b=(DEST/'pairs.bin').read_bytes()
    assert sha256(b).hexdigest()==record['sha256']
    d=record['width']
    assert len(b)==4*d*len(UP[0])
    data=[int.from_bytes(b[i:i+d],'little',signed=True) for i in range(0,len(b),d)]
    c=[(x,y,a,b) for (x,y),(a,b) in cubic['coordinates']]
    assert len(c)==N
    return f,pairs,c,list(zip(*[iter(data)]*4))


def sym(v):
    A=np.empty((N,N))
    A[UP]=v
    A[(UP[1],UP[0])]=v
    return A


def reduced(A,p):
    return np.array(A,dtype=np.float64)%p


def inv(A,p):
    T=matrix(GF(p),A.astype(np.int64).tolist())
    if T.det()==0:
        return None
    B=reduced(T.inverse().lift().rows(),p)
    assert np.array_equal(A@B%p,np.eye(len(A)))
    return B


def coordinates(p,r,coeff,entries):
    assert 3*N*(p-1)**2<2**53
    f=reduced([int((x+r*y)%p) for x,y in coeff],p)
    assert f[-1]==1
    b,c=np.array_split([int((x+r*y)%p) for x,y in entries],2)
    B,C=sym(b),sym(c)
    R=inv(B,p)
    if R is None:
        return f,None
    F=R@(4*C%p)%p
    assert np.array_equal(B@F%p,4*C%p)
    K=np.zeros((N,N))
    K[0,0]=1
    for j in range(1,N):
        K[:,j]=F@K[:,j-1]%p
    assert not np.any((F@K[:,-1]+K@f[:-1])%p)
    U=inv(B@K%p,p)
    assert U is not None
    return f,U


def remainders(f,p):
    n=len(f)-1
    D=np.zeros((3*n-1,n))
    D[:n,:]=np.eye(n)
    for i in range(n,len(D)):
        D[i,1:]=D[i-1,:-1]
        D[i]=(D[i]-D[i-1,-1]*f[:-1])%p
    return D


def identity(A,Q,f,p):
    """Reduce (X-Y)(Q^3-A(X)A(Y)) modulo f(X),f(Y), also check Q(X,X)."""
    n=len(f)-1
    assert n==len(A)==len(Q) and np.array_equal(Q,Q.T)
    d=3*n-1
    assert d*(p-1)**2<2**53 and n*(p-1)<2**53
    D=remainders(f,p)
    diag=np.zeros(d)
    for i in range(n):
        diag[i:i+n]+=Q[i]
    if np.any(diag@D%p):
        return False
    # A mixed-radix encoding is injective even after multiplying by X-Y.
    R=PolynomialRing(GF(p),'x',implementation='FLINT')
    Z=np.zeros((n,d),dtype=np.int64)
    Z[:,:n]=Q
    h=R(Z.ravel().tolist())**3
    C=np.zeros((d,d))
    C.flat[:h.degree()+1]=[int(x) for x in h.list()]
    C[:n,:n]=(C[:n,:n]-np.outer(A,A))%p
    assert not np.any(C[-1,:]) and not np.any(C[:,-1])
    E=(np.roll(C,1,axis=0)-np.roll(C,1,axis=1))%p
    return not np.any((D.T@E%p)@D%p)


def witness(Q,A,f,p):
    # Evaluate two fixed roots and one root from each of two other
    # factors in the actual residue field. No D188 ordering is needed.
    from trace187 import mul,ONE
    OUT=DEST.parent/'theta_d188'
    s=integral()[0]
    roots=json.loads((OUT/'local257.json').read_bytes())['root_representatives']
    assert p==P
    def values(row):
        a=[x*s%p for x in row]
        w=ONE
        cols=[]
        for j in range(N):
            cols.append(w)
            w=mul(w,a,p)
        V=reduced(cols,p)
        assert not np.any((f[:-1]@V+w)%p)
        return V
    x,y,u,v=map(values,roots[:4])
    assert not np.any(x[:,1:]) and not np.any(y[:,1:])
    def at(b,c):
        out=list(map(int,((b[:,0]@Q%p)@c)%p))
        assert any(out)
        return out
    left=mul(at(y,u),at(x,v),p)
    right=mul(at(y,v),at(x,u),p)
    assert any(right) and any(left)
    ratio,=[i for i in range(1,p) if left==[i*a%p for a in right]]
    assert ratio!=1 and pow(ratio,3,p)==1
    return dict(roots=[[int(a) for a in z[1]] for z in (y,x,u,v)],ratio=ratio)


def check(p,inputs):
    coeff,bc,c,t=inputs
    assert ZZ(p).is_prime(proof=True)
    roots=[r for r in range(p) if (r*r-2)%p==0]
    omegas=[z for z in range(p) if (z*z+z+1)%p==0]
    assert len(roots)==len(omegas)==2
    out=[]
    for r in roots:
        f,U=coordinates(p,r,coeff,bc)
        if U is None:
            print('Singular Gram matrix at',p,r)
            continue
        for z in omegas:
            def image(rows):
                return reduced([(x+y*r+z*(a+b*r))%p for x,y,a,b in rows],p)
            A=U@image(c)%p
            Q=(U@sym(image(t))%p)@U.T%p
            assert identity(A,Q,f,p),(p,r,z)
            result=dict(p=p,r=r,omega=z)
            if p==P and r==283:
                result['witness']=witness(Q,A,f,p)
                bad=A.copy()
                bad[0]=(bad[0]+1)%p
                assert not identity(bad,Q,f,p)
            print('OK',p,r,z)
            out.append(result)
    return out


def main():
    if sys.argv[1:]==['--proof-input']:
        from audit196 import rows as read,DEST as proof
        f,B,C,c,t=read(proof/'cache/input.bin')
        data=f,B+C,c,t
        width=json.loads((DEST/'pairs.json').read_bytes())['width']
        digest=sha256(b''.join(a.to_bytes(width,'little',signed=True) for row in t for a in row)).hexdigest()
    elif len(sys.argv)==1:
        data=inputs()
        digest=sha256((DEST/'pairs.bin').read_bytes()).hexdigest()
    else:
        raise SystemExit('use --proof-input or no arguments')
    rows=[item for p in PRIMES for item in check(p,data)]
    assert any('witness' in row for row in rows)
    save_once(DEST/'checks.json',dict(polynomial=DIGEST,matrices=digest,checks=rows))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    main()
