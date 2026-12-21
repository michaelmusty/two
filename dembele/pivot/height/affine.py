"""Search affine generators in K(theta) and check the exact monic norm.

Run under Sage Python. The GP file contains integral f, in ascending order.
Alternatively use the unscaled D191 polynomial257.json as the input.
"""
from hashlib import sha256
from pathlib import Path
import argparse
import json
from math import gcd
import re

from gmpy2 import mpz, mpfr, get_context, sqrt, log2, rint
from sage.all import PolynomialRing, ZZ

N = 257
S = 2**31*3**24*(7*701*2459*14423*1783867*5620469)**4
D191 = '5cf8054257a8f935076a99f7cc034aab7f150bfac063004dc7b95be7581cf3df'
D193 = '0a5abd836531972c706429fae5ea55e654ee26bd7e30a12fbc4347de7cec4591'


def mul(x,y):
    a,b=x
    c,d=y
    return a*c+2*b*d, a*d+b*c


def add(x,y):
    return x[0]+y[0], x[1]+y[1]


def scale(k,x):
    return k*x[0], k*x[1]


def norm(x):
    return x[0]*x[0]-2*x[1]*x[1]


def rational_poly(f):
    R=PolynomialRing(ZZ,'x')
    a,b=(R([ZZ(c) for c in row]) for row in zip(*f))
    return [int(x) for x in (a*a-2*b*b).list()]


def encode(h):
    data=dict(source=D191,scale=S,
              convention='constant first, signed hex integers for the monic norm',
              coefficients=[hex(x) for x in h])
    return (json.dumps(data,indent=2)+'\n').encode()


def input_file(path):
    raw=Path(path).read_bytes()
    if str(path).endswith('.json'):
        assert sha256(raw).hexdigest()==D191
        f=[]
        for i,row in enumerate(json.loads(raw)['coefficients']):
            a,b,d=[mpz(t,16) for t in row]
            c,r=divmod(mpz(S)**(N-i),d)
            assert not r
            f.append((a*c,b*c))
    else:
        data={k:[mpz(x) for x in v.split(b',')]
              for k,v in re.findall(rb'([AB])=\[([^\]]+)\]',raw)}
        assert len(data[b'A'])==len(data[b'B'])==N+1
        f=list(zip(data[b'A'],data[b'B']))
    assert f[-1]==(1,0)
    h=rational_poly(f)
    assert sha256(encode(h)).hexdigest()==D193
    # Fix the choice between the two conjugate factors, using Section 2.
    assert sum(a+8*b for a,b in f)%31==0
    assert sum(a+23*b for a,b in f)%31!=0
    assert sum(i*(a+8*b) for i,(a,b) in enumerate(f))%31==4
    print('D193 norm verified, height bits',max(abs(x).bit_length() for x in h),flush=True)
    return f


def obstruction(f):
    # Newton sums p_j = Tr(theta^j) for j <= 8.
    p=[(N,0)]
    for j in range(1,9):
        x=scale(-j,f[N-j])
        for i in range(1,j):
            x=add(x,scale(-1,mul(f[N-i],p[j-i])))
        p.append(x)
    common=gcd(*(int(norm(add(scale(N,p[j+1]),scale(-1,mul(p[1],p[j])))))
                 for j in range(1,8)))
    assert common==65536
    print('GCD of norms of the seven centered trace expressions',common,flush=True)


def translate(f,v,u):
    # u^n f(v + X/u), using n=257 for g and n=256 for the map numerator.
    a=list(f)
    n=len(a)-1
    for k in range(n):
        for j in range(n-1,k-1,-1):
            a[j]=add(a[j],mul(v,a[j+1]))
    w=(1,0)
    for j in reversed(range(n)):
        w=mul(w,u)
        a[j]=mul(w,a[j])
    return a


def scan(folder):
    # The compressed embedding determines 257 roots. Of the other 257
    # we keep only the real root. Use its high-precision approximation here.
    Z=[]
    for j in (1,2):
        rows=[tuple(map(int,r.split())) for r in (folder/f'centers{j}.txt').read_text().splitlines()]
        assert rows[0][1]==0 and len(rows)==129
        Z.append([(mpfr(x)/2**120,mpfr(y)/2**120) for x,y in rows])
    r=sqrt(mpfr(2))
    real=mpfr((folder/'real2.txt').read_text().strip())
    assert abs(real-Z[1][0][0])<mpfr(2)**-119
    # Score shifts near the minimum of the product for the complex roots.
    import numpy as np
    z=np.array([complex(float(x),float(y))for x,y in Z[0]])
    candidates=[]
    for k in range(278,317):
        u=(r-1)**k
        U=(-1-r)**k
        target=S*u*40
        other=real*S*U
        a0=mpz(rint((target+other)/2))
        b0=mpz(rint((target-other)/(2*r)))
        m=float(S*u)
        if m<1/1000:continue
        for dx in range(-11,12):
            for dy in range(-8,9):
                a,b=a0+dx,b0+dy
                shift=float(a+r*b)
                residual=float(other-a+r*b)
                if abs(residual)>4:continue
                # On the unit circle sample an upper proxy for the coefficient height.
                p=m*z-shift
                t=np.exp(1j*np.arange(65)*np.pi/64)
                def logs(vals):
                    return np.log2(np.abs(t[:,None]-vals[None,:])).sum(axis=1)
                vals=logs(p)+logs(p[1:].conjugate())+np.log2(np.abs(t-residual))
                candidates.append((float(vals.max())-256*float(log2(m)),k,int(a),int(b)))
    candidates.sort()
    print('Best predicted shift powers',[(round(e,2),k) for e,k,a,b in candidates[:5]],flush=True)
    return candidates[0][1:]


def make(f,k,a,b,out):
    u=(mpz(1),mpz(0))
    for _ in range(k):
        u=mul(u,(-1,1))
    assert abs(norm(u))==1
    v=mul(scale(norm(u),(u[0],-u[1])),(a,b))
    print('Computing exact substitution for power',k,flush=True)
    g=translate(f,v,u)
    assert g[-1]==(1,0) and any(y for _,y in g)
    h=rational_poly(g)
    hg=max(abs(x).bit_length() for x in h)
    print('Total bits in the norm coefficients',sum(abs(x).bit_length() for x in h),flush=True)
    # Reverse the transformation over Z[sqrt(2)].
    inv=scale(norm(u),(u[0],-u[1]))
    assert translate(g,(-a,-b),inv)==f
    print('Reverse substitution verified. New norm height bits',hg,flush=True)
    doc=dict(original_sha256=D193,change='alpha=(sqrt(2)-1)^k*theta-a-b*sqrt(2)',
             k=int(k),a=str(a),b=str(b),height_bits=hg,degree=len(h)-1,
             norm_sha256=sha256(('\n'.join(map(hex,h))+'\n').encode()).hexdigest(),
             norm_encoding='one signed Python hex integer per line, constant first, final newline')
    out.write_text(json.dumps(doc,indent=2)+'\n')
    out.with_suffix('.hex').write_text('\n'.join(map(hex,h))+'\n')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    ap=argparse.ArgumentParser()
    ap.add_argument('input',type=Path)
    group=ap.add_mutually_exclusive_group()
    group.add_argument('--using',type=Path)
    group.add_argument('--quarters',type=int,nargs=2,metavar=('I','J'),
                       help='use theta - (S/4) * (I + J*sqrt(2))')
    ap.add_argument('--out',type=Path,default=Path('affine.json'))
    args=ap.parse_args()
    get_context().precision=2450
    f=input_file(args.input)
    obstruction(f)
    if args.using:
        saved=json.loads(args.using.read_bytes())
        k,a,b=saved['k'],mpz(saved['a']),mpz(saved['b'])
        assert k>=0
    elif args.quarters:
        i,j=args.quarters
        k,a,b=0,mpz(S//4)*i,mpz(S//4)*j
    else:
        k,a,b=scan(Path('.'))
    make(f,k,a,b,args.out)
    if args.using:
        assert json.loads(args.out.read_bytes())==saved
