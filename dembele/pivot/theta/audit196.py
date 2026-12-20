"""Read the worker's actual input, recheck heights, and verify a nontrivial ratio.
Run with Sage's Python from the repository or from the standalone group bundle.
"""
from hashlib import sha256
from pathlib import Path
import json
import struct
import sys

from sage.all import GF,ZZ,PolynomialRing,matrix,vector

N=257
HERE=Path(__file__).resolve().parent
DEST=HERE.parent/'results/theta_d196'
SOURCE='5cf8054257a8f935076a99f7cc034aab7f150bfac063004dc7b95be7581cf3df'


def rows(path):
    def get(k):
        out=[]
        for _ in range(k):
            v,=struct.unpack('<i',f.read(4))
            assert abs(v)<=16000
            b=f.read(abs(v))
            assert len(b)==abs(v)
            out.append(int.from_bytes(b,'little')*(-1 if v<0 else 1))
        return out
    with path.open('rb') as f:
        poly=[get(2) for _ in range(N+1)]
        bc=[[get(2) for i in range(N) for j in range(i,N)] for k in range(2)]
        c=[get(4) for _ in range(N)]
        t=[get(4) for i in range(N) for j in range(i,N)]
        assert f.read(1)==b''
    return poly,*bc,c,t


def polynomial(raw,f):
    assert sha256(raw).hexdigest()==SOURCE
    s=2**31*3**24*(7*701*2459*14423*1783867*5620469)**4
    data=json.loads(raw)
    assert len(data['coefficients'])==N+1 and 4*data['scale']==s
    for i,(row,(a,b)) in enumerate(zip(data['coefficients'],f)):
        u,v,d=map(lambda z:int(z,16),row)
        assert d>0 and a*d==u*s**(N-i) and b*d==v*s**(N-i)
    assert f[-1]==[1,0]
    return data['crt']['matrix_sha256']


def heights(data,info):
    f,B,C,c,T=data
    R=2**408
    def wt(x):
        return sum(abs(v)*z for v,z in zip(x,[1,2,2,4]))
    assert all(wt(f[j])<=2**(407*(N-j)) for j in range(N))
    def symmetric(v):
        a=[[0]*N for _ in range(N)]
        it=iter(v)
        for j in range(N):
            for i in range(j,N):
                a[i][j]=a[j][i]=wt(next(it))
        return a
    bmat,cmat=map(symmetric,(B,C))
    H=1
    for b,d in zip(bmat,cmat):
        H*=sum(4*v+R*u for u,v in zip(b,d))+R*b[0]
    assert H.bit_length()==info['pencil_bits']
    w=N*(H//R)
    p=w*w*max(map(wt,T))
    fp=0
    for j in range(N,0,-1):
        fp=R*fp+j*wt(f[j])
    a=(fp*(H//R**N))**2*w*max(map(wt,c))
    assert p.bit_length()==info['pair_bits'] and a.bit_length()==info['single_bits']
    assert (2*R*(p**3+a**2)).bit_length()==info['bound_bits']==3129216


def residue(data,witness):
    f,B,C,c,T=data
    k=GF(673)
    r,z=k(283),k(255)
    assert r*r==2 and z*z+z+1==0 and z!=1
    def val(row):
        ans=k(row[0])+r*row[1]
        return ans if len(row)==2 else ans+z*(k(row[2])+r*row[3])
    def sym(src):
        A=matrix(k,N,N)
        it=iter(src)
        for i in range(N):
            for j in range(i,N):
                A[i,j]=A[j,i]=val(next(it))
        return A
    R=PolynomialRing(k,'X')
    X=R.gen()
    h=R([val(row) for row in f])
    assert h.degree()==N and h.is_monic() and h.is_squarefree()
    m=X**17+X+131
    assert m.is_irreducible()
    E=GF(673**17,'u',modulus=m)
    roots=[E(row) for row in witness['roots']]
    assert len(set(roots))==4 and all(h(x)==0 for x in roots)
    B,C,T=map(sym,(B,C,T))
    d=B.det()
    assert d!=0
    F=B.inverse()*(4*C)
    assert B*F==4*C and F.charpoly().list()==h.list()
    # Columns of adj(XB-4C)B e0 by the Cayley-Hamilton expansion.
    e0=vector(k,[1]+[0]*(N-1))
    v=d*e0
    coef=[]
    for i in range(N-1,-1,-1):
        coef.append(v)
        v=F*v+d*h[i]*e0
    assert not v
    G=matrix(k,coef[::-1])
    S=G*T*G.transpose()
    b=R((G*vector(k,list(map(val,c)))).list())*d**2*h.derivative()**2
    # The first two chosen roots lie in the base field.
    def at(x,y):
        row=vector(k,[k(x)**j for j in range(N)])*S
        value=R(row.list())(y)
        assert value and value**3==b(x)*b(y)
        return value
    x,y,u,v=roots
    ratio=at(x,u)*at(y,v)/(at(x,v)*at(y,u))
    assert ratio==z==witness['ratio']
    return dict(sqrt2=int(r),omega=int(z),determinant=int(d),ratio=int(z),
                roots=witness['roots'])


def audit(base,poly,witness):
    meta=json.loads((base/'bound.json').read_bytes())
    hashes=json.loads((base/'release.json').read_bytes())
    for name,h in hashes.items():
        assert sha256((base/name).read_bytes()).hexdigest()==h
    assert hashes['input.bin']==meta['data_sha256'] and hashes['primes.txt']==meta['primes_sha256']
    data=rows(base/'input.bin')
    expected=polynomial(poly.read_bytes(),data[0])
    h=sha256(b'257\n')
    for table in data[1:3]:
        for a,b in table:
            h.update(f'{a} {b}\n'.encode())
    assert h.hexdigest()==expected
    heights(data,meta)
    print('Verified serialized coefficients, pencil digest and bound',meta['bound_bits'],flush=True)
    choice,=[row['witness'] for row in json.loads(witness.read_bytes())['checks']
             if (row['p'],row['r'],row['omega'])==(673,283,255)]
    obs=residue(data,choice)
    print('Determinant and ratio modulo 673',obs['determinant'],obs['ratio'],flush=True)
    primes=list(map(int,(base/'primes.txt').read_text().split()))
    assert sorted(set(primes))==primes and len(primes)==meta['primes']
    assert all(2**60<p<2**61 and p%3072==1 and ZZ(p).is_prime(proof=True) for p in primes)
    assert 60*len(primes)>meta['bound_bits']
    print('Proved primes',len(primes),flush=True)
    return dict(input_sha256=meta['data_sha256'],matrix_sha256=expected,prime_count=len(primes),
                exponent=60*len(primes),bound_bits=meta['bound_bits'],witness=obs)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    if len(sys.argv)>1:
        base=Path(sys.argv[1])
        report=audit(base,base/'polynomial257.json',base/'checks.json')
        assert report==json.loads((base/'audit.json').read_bytes())
    else:
        report=audit(DEST/'cache',DEST.parent/'theta_d191/polynomial257.json',
                     DEST.parent/'theta_d195/checks.json')
        from run196 import atomic
        atomic(DEST/'audit.json',report)
