"""Certified height obstruction for integral K-affine generators.

Run on Chatelet with Sage Python. The dyadic hints are checked against
the defining polynomial, without assuming their numerical provenance.
"""
from pathlib import Path
from math import isqrt, prod
import argparse

from sage.all import RealIntervalField, ComplexIntervalField, ZZ

from affine import S, N, input_file, obstruction

D=1<<40
SPAN=(1<<15)*D


def verify_roots(f,sign,path,scale=S):
    centers=[tuple(map(int,row.split())) for row in Path(path).read_text().splitlines()]
    assert len(centers)==129 and centers[0][1]==0 and all(y>0 for x,y in centers[1:])
    allz=centers+[(x,-y) for x,y in centers[1:]]
    for i,(x,y) in enumerate(allz):
        assert abs(x)<(1<<134)-(1<<20)
        for a,b in allz[:i]:
            assert max(abs(x-a),abs(y-b))>1<<21
    # P(z) = f(scale*z)/scale^257. A simple bound using P'/P proves
    # existence of a root in every disk of radius 2^-100.
    R=RealIntervalField(2048)
    C=ComplexIntervalField(2048)
    pi=sign*R(2).sqrt()
    coeff=[(R(ZZ(a))+pi*R(ZZ(b)))/ZZ(scale)**(N-i) for i,(a,b) in enumerate(f)]
    for x,y in centers:
        z=C(R(x)/(1<<120),R(y)/(1<<120))
        p=C(1)
        dp=C(0)
        for ai in reversed(coeff[:-1]):
            dp=dp*z+p
            p=p*z+ai
        assert N*(1<<100)*abs(p)<abs(dp), (x,y)
    # The disks are disjoint. Conjugation supplies the other 128.
    # Each component of the actual root differs from u/D by < 2/D.
    return [(x>>80,y>>80) for x,y in centers]


def lower(Z,lo,hi,large):
    """Bound D^256 * F throughout the closed interval [lo/D,hi/D]."""
    def distance(x):
        return max(0,lo-x-2,x-hi-2)
    r=distance(Z[0][0])
    Q=prod(distance(x)**2 + max(y-2,0)**2 for x,y in Z[1:])
    if large:
        # A >= s. The real root alone contributes max(1,A*|r-t|).
        return max(Q,Q*S*r//D)
    # The real root together with either copy of the nearest complex
    # conjugate pair contributes at least max(1,|r-t|/min |z-t|).
    m=min((max(abs(x-lo),abs(x-hi))+2)**2+(y+2)**2 for x,y in Z[1:])
    return max(Q,Q*r//(isqrt(m)+1))


def variance(Z):
    # Sum over all n roots of |z - mean(z)|^2, via the pairwise
    # distance identity. Each scaled component has error below 2.
    points=Z+[(x,-y) for x,y in Z[1:]]
    lo=hi=0
    for i,(x,y) in enumerate(points):
        for a,b in points[:i]:
            for v in (abs(x-a),abs(y-b)):
                lo+=max(0,v-4)**2
                hi+=(v+4)**2
    return lo//(D*D*N),hi//(D*D*N)+1


def certify(Z,large,goal):
    # All real parts have modulus < 2^14. Outside these endpoints
    # every nonreal root contributes a distance greater than 2^14.
    assert goal < (D*(1<<14))**256
    todo=[(-SPAN,SPAN)]
    leaves=0
    smallest=None
    while todo:
        l,h=todo.pop()
        x=lower(Z,l,h,large)
        if x>=goal:
            leaves+=1
            smallest=x if smallest is None else min(x,smallest)
            continue
        m=(l+h)//2
        if h-l<2:
            raise ArithmeticError(('target too high',large,m/D,x.bit_length()-256*40))
        todo.extend(((l,m),(m,h)))
    return leaves,smallest


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('input',type=Path)
    ap.add_argument('--centers',type=Path,default=Path('.'))
    args=ap.parse_args()
    f=input_file(args.input)
    obstruction(f)
    results={}
    var=[]
    # Bounds for a small or arbitrary scale, then for scale >= S.
    targets=[[(2201,9,5),(2500,1,1)],[(2123,1,1),(2277,8,5)]]
    for j,sign in enumerate((1,-1)):
        Z=verify_roots(f,sign,args.centers/f'centers{j+1}.txt')
        print('All root disks certified for sign',sign,flush=True)
        var.append(variance(Z))
        for i,(e,a,b) in enumerate(targets[j]):
            goal=(D**256*(1<<e)*a+b-1)//b
            leaves,mn=certify(Z,bool(i),goal)
            results[j,i]=goal
            print('sign',sign,'large scale',bool(i),'exponent',e,'factor',a,b,
                  'verified on',leaves,'intervals',flush=True)
    mahler=S**512*min(results[0,0]*results[1,1],results[0,1]*results[1,0])
    # M(H) <= sqrt(515)*height(H), by Jensen and Parseval.
    bound=isqrt((mahler*mahler)//(515*D**1024))
    print('Lower bound on bits in the largest coefficient:',bound.bit_length())
    assert bound.bit_length()>=204748
    print('Variance bounds:',var)
    assert 4*min(x for x,y in var)>sum(y for x,y in var)+1
    assert S**2>2*N
    print('Affine T2 minimum has slope +1 or -1')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    main()
