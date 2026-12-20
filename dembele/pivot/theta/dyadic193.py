"""Local computation at the prime pi=sqrt(2) using monic polynomial expansions."""
from fractions import Fraction as Q
import json
from discriminant193 import integral,DEST,DIGEST
from trace187 import save_once

BITS = 384
M = 1<<BITS
ZERO = (0,0)
ONE = (1,0)


def add(z,w):
    return ((z[0]+w[0])%M,(z[1]+w[1])%M)


def sub(z,w):
    return ((z[0]-w[0])%M,(z[1]-w[1])%M)


def mul(z,w):
    a,b=z
    c,d=w
    return ((a*c+2*b*d)%M,(a*d+b*c)%M)


def val(z):
    a,b=z
    return min(2*((a&-a).bit_length()-1) if a else 2*BITS,
               1+2*((b&-b).bit_length()-1) if b else 2*BITS)


def pi(k):
    assert 0<=k<2*BITS
    return (0,1<<(k//2)) if k%2 else (1<<(k//2),0)


def isolate(f):
    assert val(f[0])==124 and val(f[1])==80
    assert f[-1]==ONE and len(f)==258
    assert all(16*val(c)>=5*(257-j) for j,c in enumerate(f[1:],1))
    # The unique root of valuation 44. Iterate until the residual is
    # zero modulo 2^BITS. The derivative has valuation 80.
    a,b=(u>>40 for u in f[1])
    inv=pow(a*a-2*b*b,-1,M)
    r=ZERO
    for _ in range(32):
        h=[ONE]
        for c in reversed(f[1:-1]):
            h.append(add(c,mul(r,h[-1])))
        residual=add(f[0],mul(r,h[-1]))
        if residual==ZERO:
            assert val(r)==44 and val(h[-1])==80
            return h[::-1]
        assert val(residual)>=124
        r=sub(r,mul(tuple(u>>40 for u in residual),(a*inv,-b*inv)))
    raise ArithmeticError('linear factor did not converge')


def expand(f,phi):
    """Coefficients in ascending powers of monic phi, no precision loss."""
    n=len(phi)-1
    assert n>=1 and phi[-1]==ONE
    nz=[(i,c) for i,c in enumerate(phi[:-1]) if c!=ZERO]
    rows=[]
    while len(f)>n:
        a=list(f)
        for j in range(len(a)-1,n-1,-1):
            if a[j]!=ZERO:
                for i,c in nz:
                    a[j-n+i]=sub(a[j-n+i],mul(a[j],c))
        rows.append(a[:n])
        f=a[n:]
    rows.append(f)
    return rows


def weights(f,keys):
    if not keys:
        assert len(f)==1
        return Q(val(f[0]))
    phi,w=keys[-1]
    return min(weights(row,keys[:-1])+i*w for i,row in enumerate(expand(f,phi)))


def times(f,g):
    a=[ZERO]*(len(f)+len(g)-1)
    for i,c in enumerate(f):
        if c!=ZERO:
            for j,d in enumerate(g):
                if d!=ZERO:
                    a[i+j]=add(a[i+j],mul(c,d))
    return a


def solve(h,verbose=False):
    keys=[]
    basis=[([ONE],Q(0))]
    phi=[ZERO,ONE]
    log=[]
    while len(basis)<256:
        m=len(basis)
        assert len(phi)==m+1 and 256%m==0 and phi[-1]==ONE
        rows=expand(h,phi)
        top=256//m
        assert len(rows)==top+1 and rows[-1]==[ONE]
        vals=[weights(row,keys) for row in rows[:-1]]
        w=min(v/(top-j) for j,v in enumerate(vals))
        if verbose: print('m',m,'slope',w,'constant',vals[0],'min at',[j for j,v in enumerate(vals) if v==(top-j)*w][:20],flush=True)
        assert vals[0]==w*top and vals[0]<2*BITS-80
        e=(w*m).denominator
        assert top%e==0
        match=[(i,int(e*w-v)) for i,(b,v) in enumerate(basis) if (e*w-v).denominator==1]
        assert len(match)==1
        i,k=match[0]
        assert k>=0
        log.append(dict(degree=m,value=str(w),step=e,index=i,power=k,
                        constant_value=str(vals[0])))
        t=[ONE]
        new=[]
        for j in range(e):
            new.extend((times(t,b),v+j*w) for b,v in basis)
            t=times(t,phi)
        if e>1:
            keys.append((phi,w))
        for idx,c in enumerate(basis[i][0]):
            t[idx]=sub(t[idx],mul(pi(k),c))
        phi=t
        assert len(log)<128
        basis=new
        assert len({v%1 for _,v in basis})==len(basis)
    return log,basis


def main():
    _,poly=integral()
    h=isolate([(int(a%M),int(b%M)) for a,b in poly])
    log,basis=solve(h,True)
    index=sum(int(v) for b,v in basis)
    vdisc=json.loads((DEST/'discriminant.json').read_text())['norm_v2'][0]
    relative=vdisc-160-2*index
    print('index',index,'disc',relative,'absolute',relative+3*257)
    save_once(DEST/'dyadic.json',dict(source=DIGEST,precision_bits=BITS,steps=log,index=index,
                                    relative=relative,absolute=relative+3*257))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    main()
