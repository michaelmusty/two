"""Independent direct cubes at three 61-bit primes of D196.
Use the inverse Krylov basis, PARI inverses and ordinary polynomial remainders.
"""
from hashlib import sha256
import json
from time import monotonic

from sage.all import ZZ,GF,PolynomialRing,pari,matrix,vector

from audit196 import DEST,N,rows
from run196 import atomic,digest


def inverse(M,p):
    R=(pari.Mat(M)*pari.Mod(1,p))**(-1)
    U=R.lift().sage()
    assert M*U%p==1
    return U


def upper(rows):
    A=matrix(ZZ,N,N)
    it=iter(rows)
    for i in range(N):
        for j in range(i,N):
            A[i,j]=A[j,i]=next(it)
    return A


def reduction(f,p):
    # Row i is X^i mod f, including one place for the (X-Y) factor.
    V=matrix(ZZ,3*N-1,N)
    for i in range(N):
        V[i,i]=1
    for i in range(N,V.nrows()):
        u=V[i-1]
        V[i]=(vector(ZZ,[0]+list(u[:-1]))-u[-1]*f)%p
    return V


def direct(f,Q,A,V,p):
    R=PolynomialRing(GF(p),'X',implementation='FLINT')
    stride=3*N-1
    block=[]
    for row in Q.rows():
        block.extend(row)
        block.extend([0]*(stride-N))
    cube=R(block)**3
    assert cube.degree()<(stride-1)*stride and Q==Q.transpose()
    poly=(R.gen()**stride- R.gen())*cube
    coef=[ZZ(x) for x in poly.list()]
    assert len(coef)<=stride**2
    coef.extend([0]*(stride**2-len(coef)))
    # Subtract (X-Y)A(X)A(Y) under the same encoding, then reduce both variables.
    M=matrix(ZZ,stride,stride,coef)
    aa=A.column()*A.row()
    M[1:N+1,:N]=M[1:N+1,:N]-aa
    M[:N,1:N+1]=M[:N,1:N+1]+aa
    reduced=(V.transpose()*(M*V%p))%p
    assert reduced==0
    # More than a check of vanishing. Keep a digest of the large
    # nonzero matrix on the monomial basis for an external comparison.
    return sha256(b''.join(int(x).to_bytes(8,'little') for x in Q.list())).hexdigest()


def check(p,data):
    f,bc,cc,c,t=data
    field=GF(p)
    r=int(field(2).sqrt())
    z=int((field(-3).sqrt()-1)/2)
    records=[]
    for u in [r,p-r]:
        def image(v):
            return [(a+u*b)%p for a,b in v]
        assert u*u%p==2
        h=vector(ZZ,image(f[:-1]))
        V=reduction(h,p)
        B,C=map(lambda s:upper(image(s)),(bc,cc))
        F=inverse(B,p)*(4*C)%p
        x=vector(ZZ,[1]+[0]*(N-1))
        basis=[]
        for _ in range(N):
            basis.append(x)
            x=F*x%p
        J=matrix(ZZ,basis).transpose()
        assert (x+J*h)%p==0
        U=inverse(B*J%p,p)
        for w in [z,p-1-z]:
            assert (w*w+w+1)%p==0
            def value(v):
                return [(a+u*b+w*(d+u*e))%p for a,b,d,e in v]
            A=U*vector(ZZ,value(c))%p
            Q=(U*upper(value(t))%p)*U.transpose()%p
            sig=direct(h,Q,A,V,p)
            records.append(dict(p=p,sqrt2=u,omega=w,coefficient_sha256=sig))
            print('Direct check',p,u,w,flush=True)
    return records


def main():
    info=json.loads((DEST/'bound.json').read_bytes())
    path=DEST/'cache/input.bin'
    assert digest(path)==info['data_sha256']
    data=rows(path)
    primes=list(map(int,(DEST/'primes.txt').read_text().split()))
    start=monotonic()
    samples=[primes[0],primes[len(primes)//2],primes[-1]]
    records=[r for p in samples for r in check(p,data)]
    print('Seconds',round(monotonic()-start,1),flush=True)
    atomic(DEST/'direct.json',dict(input_sha256=info['data_sha256'],
                                    records=sorted(records,key=lambda r:(r['p'],r['sqrt2'],r['omega']))))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    main()
