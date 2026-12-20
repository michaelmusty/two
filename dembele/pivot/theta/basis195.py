"""Lift the D191 quadratic functions as eigenvectors of the exact pencil."""
from hashlib import sha256
import json
from time import monotonic

import gmpy2 as g
from sage.all import ZZ,matrix,vector

from archive191 import N,P,DEST as D191,load,representatives,SLOPES
from bounds190 import entries,box
from cubic195 import DIGEST,DEST,SOURCE,REPS,integral
from matrix191 import read_pair
from trace187 import ONE,mul,power,save_once
from trace_basis189 import inverse
from verify188 import generator

HIGH=576
CACHE=DEST/'cache'
START=monotonic()


def log(*args):
    print(round(monotonic()-START,1),*args,flush=True)


def coefficients():
    receipt=json.loads((D191/'recognition.json').read_bytes())
    path=D191/'backup/matrices_512.bin'
    assert sha256(path.read_bytes()).hexdigest()==receipt['matrices']['file_sha256']
    raw=read_pair(path,N)
    scale=receipt['recognition']['scale']
    a,b,q,e=map(g.mpz,box(480)[:4])
    powers=[g.mpz(scale)**i for i in range(6)]
    h=sha256(b'257\n')
    pairs=[]
    for k,i,j,d in entries():
        u=powers[d]*int(raw[k][i,j])%q
        r=(e*a*u+q//2)//q
        v=(-e*b*u+q//2)//q
        x,y=u-a*r-2*b*v,-b*r-a*v
        h.update(f'{x} {y}\n'.encode())
        pairs.append((x,y))
    info=json.loads(SOURCE.read_bytes())
    assert info['crt']['matrix_sha256']==h.hexdigest() and info['scale']==scale
    log('Checked exact matrix pair',h.hexdigest())
    return pairs,scale


def pencil(n):
    m=P**n
    t=g.mpz(generator(n)[2])
    pair=matrix(ZZ,257,257),matrix(ZZ,257,257)
    pairs,scale=coefficients()
    for (k,i,j,_),(x,y) in zip(entries(),pairs):
        pair[k][i,j]=pair[k][j,i]=(x+y*t)%m
    return pair,scale


def reciprocal(a,n):
    b=power(a,P**17-2,P)
    d=1
    while d<n:
        d=min(2*d,n)
        m=g.mpz(P**d)
        ab=mul(a,b,m)
        b=mul(b,[2-ab[0]]+[-x for x in ab[1:]],m)
    assert mul(a,b,P**n)==ONE
    return b


def evaluate(f,a,m):
    v=[0]*17
    for c in reversed(f):
        v=mul(a,v,m)
        v[0]=(v[0]+c)%m
    return v


def lift(a,f,n):
    """One Newton correction. Input has N digits and N < n <= 2N."""
    assert N<n<=2*N
    m=g.mpz(P**n)
    lo=g.mpz(P**N)
    small=m//lo
    a=[g.mpz(z) for z in a]
    err=evaluate(f,a,m)
    assert not any(x%lo for x in err)
    derivative=[(i+1)*z%small for i,z in enumerate(f[1:])]
    inv=reciprocal(evaluate(derivative,[x%small for x in a],small),n-N)
    step=mul([x//lo for x in err],inv,small)
    return [(x-lo*y)%m for x,y in zip(a,step)]


def evaluation(n):
    m=g.mpz(P**n)
    s,poly=integral()
    t=generator(n)[2]
    f=[(a+b*t)%m for a,b in poly]
    values,source=load(N)
    assert source==json.loads(SOURCE.read_bytes())['source']
    rows=representatives(values,*SLOPES,N)
    del values
    assert len(rows)==len(REPS)
    E=[]
    for i,row in enumerate(rows):
        a=lift([x*s%P**N for x in row],f,n)
        w=ONE
        cols=[]
        for z in f:
            cols.append(w)
            w=mul(w,a,m)
        assert all(sum(x*c for x,c in zip(v,f))%m==0 for v in zip(*cols))
        if i<2:
            assert not any(a[1:])
            E.append([c[0] for c in cols[:-1]])
        else:
            E.extend(zip(*cols[:-1]))
    log('Lifted roots and checked all 17 representative equations')
    return matrix(ZZ,E)


def store(name,A,n):
    path=CACHE/(name+'.bin')
    tmp=path.with_suffix('.part')
    width=((P**n).bit_length()+7)//8
    assert A.dimensions()==(257,257)
    with tmp.open('wb') as out:
        for row in A.rows():
            out.write(b''.join(int(t).to_bytes(width,'little') for t in row))
    tmp.replace(path)
    return sha256(path.read_bytes()).hexdigest()


def read(name,n):
    meta=json.loads((CACHE/'basis.json').read_bytes())
    assert meta['precision']==n and meta['polynomial']==DIGEST
    raw=(CACHE/(name+'.bin')).read_bytes()
    assert sha256(raw).hexdigest()==meta[name]
    width=((P**n).bit_length()+7)//8
    assert len(raw)==257*257*width
    return matrix(ZZ,257,257,[int.from_bytes(raw[i:i+width],'little') for i in range(0,len(raw),width)])


def main():
    n=HIGH
    m=P**n
    CACHE.mkdir(exist_ok=True,parents=True)
    E=evaluation(n)
    (B,C),scale=pencil(n)
    assert 4*scale==integral()[0]
    info=dict(precision=n,polynomial=DIGEST)
    R=inverse(B,n)
    info['R']=store('R',R,n)
    log('Inverse Gram matrix')
    F=R*(4*C)%m
    del R
    assert (B*F-4*C)%m==0
    del B,C
    log('Multiplication by the integral generator')
    x=vector(ZZ,[1]+[0]*256)
    cols=[x]
    for k in range(256):
        x=F*x%m
        cols.append(x)
    assert cols[1]==vector(ZZ,[0,4]+[0]*255)
    K=matrix(ZZ,cols).transpose()
    del F,cols
    log('Krylov basis')
    U=inverse(K,n)
    log('Inverse change of basis')
    V=E*U%m
    del U
    assert V*K%m==E and V.column(0)==E.column(0) and 4*V.column(1)%m==E.column(1)
    info['V']=store('V',V,n)
    save_once(CACHE/'basis.json',info)
    log(info)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    main()
