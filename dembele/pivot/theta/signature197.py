"""An exact real root count, and the local discriminant arithmetic in the projective case."""
from fractions import Fraction
from math import comb,lcm

from discriminant193 import integral,DIGEST,SOURCE
from trace187 import save_once

DEST=SOURCE.parent.parent/'theta_d197'


def sign(a,b):
    if a<0:
        return -sign(-a,-b)
    if b>=0:
        return int(bool(a or b))
    return 1 if a*a>2*b*b else -1


def variation(a,b):
    v=[sign(x,y) for x,y in zip(a,b) if x or y]
    return sum(x!=y for x,y in zip(v,v[1:]))


def bisect(row):
    """Scaled de Casteljau at 1/2, with the two children in increasing order."""
    left,right=[],[]
    while row:
        left.append(row[0]<<(len(row)-1))
        right.append(row[-1]<<(len(row)-1))
        row=[a+b for a,b in zip(row,row[1:])]
    return left,right[::-1]


def count(a,b,depth=0):
    assert depth<64 and (a[0] or b[0]) and (a[-1] or b[-1])
    n=variation(a,b)
    if n<=1:
        return str(n)
    l,r=bisect(a)
    h,k=bisect(b)
    return '('+count(l,h,depth+1)+count(r,k,depth+1)+')'


def signature(poly):
    n=len(poly)-1
    assert n==257 and all(abs(a)+2*abs(b)<=1<<(407*(n-i)) for i,(a,b) in enumerate(poly))
    den=lcm(*(comb(n,i) for i in range(n+1)))
    # On each of the two half axes restrict to |x| < 2^408.
    # In the degree-n Bernstein basis t^i has coefficients (j choose i)/(n choose i).
    def bernstein(seq,axis):
        data=[x*(den//comb(n,i))*(axis**i)<<(408*i) for i,x in enumerate(seq)]
        for j in range(n):
            for i in range(n,j,-1):
                data[i]+=data[i-1]
        assert data[-1]==sum(x*(axis**i)<<(408*i) for i,x in enumerate(seq))*den
        return data
    out=[]
    for axis in (1,-1):
        a,b=(bernstein(seq,axis) for seq in zip(*poly))
        for r in (1,-1):
            tree=count(a,[r*x for x in b])
            print(axis,r,tree,flush=True)
            out.append(dict(axis=axis,embedding=r,tree=tree,roots=tree.count('1')))
    return out


def projective():
    order=8*(256*255*257)**2
    conductor_sum=sum(2*j*3*4**(j-1) for j in range(1,9))
    exponent=Fraction(31,8)+Fraction(conductor_sum,8*4**8)
    assert exponent==Fraction(1518251,262144)
    assert (order*exponent).denominator==1 and order%(3*2**19)==0
    return dict(order=order,conductor_sum=conductor_sum,
                root_exponent=[exponent.numerator,exponent.denominator],
                abs_exponent=int(order*exponent),above_two=order//(3*2**19))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    branches=signature(integral()[1])
    nr=sum(x['roots'] for x in branches)
    DEST.mkdir(exist_ok=True)
    print('Real roots',nr,'projective arithmetic',projective())
    save_once(DEST/'real.json',dict(source=DIGEST,branches=branches,signature=[nr,(514-nr)//2],
                                  if_projective=projective()))
