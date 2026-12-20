"""Check H^0(C, D17 - 2 P32) at the working primes and trace denominator.
Run from the repository root with sage -python dembele/pivot/theta/check_base.py.
Uses the canonical model, marked divisor and reconstructed scale as inputs.
"""
from sage.all import *
from pathlib import Path
import re, ast, json

base=Path("dembele/pivot")
def readseq(s,name):
    b = re.search(r'^'+name+r'\s*:=([^;]*);',s,re.M)[1].replace('\\','')
    return ast.literal_eval(re.sub(r'PowerSequence\(IntegerRing\(\)\)\s*\|','',b).strip())
s=(base/'exact_lists.m').read_text()
pairs=readseq(s,'pairs')
quad=readseq(s,'rows')
extra=readseq(s,'D17_extra_rows')
P=readseq(s,'P32_coordinates')
assert len(extra)==28
scale=ZZ(json.loads((base/"results/harbater_moments_d186.json").read_text())["scale"])
d=scale.nth_root(4)
assert d**4==scale
print("trace denominator",d.factor(),"to the fourth power",flush=True)
for p in [31,673]+d.prime_divisors():
    k=GF(p)
    R=PolynomialRing(k,16,'x',order='degrevlex')
    x=R.gens()
    mon=vector(R,[x[i-1]*x[j-1] for i,j in pairs])
    A=matrix(k,quad)
    # The extra rows need saturation at 7. Divide out p in integral
    # relations until the full space of quadrics through Z survives.
    H=matrix(ZZ,quad+extra)
    while H.change_ring(k).rank()<119:
        r=H.change_ring(k).left_kernel().basis()[0]
        z=r.change_ring(ZZ)*H
        assert all(c%p==0 for c in z)
        H[r.nonzero_positions()[0]]=vector(ZZ,[c//p for c in z])
    assert A.rank()==91
    V=H.change_ring(k)
    I=R.ideal(list(A*mon))
    coords=vector(k,P)
    assert all(h(*coords)==0 for h in I.gens())
    J=matrix(k,[[f.derivative(y)(*coords) for y in x] for f in I.gens()])
    assert J.rank()==14
    tangent=next(w for w in J.right_kernel().basis() if matrix([coords,w]).rank()==2)
    basis=[mon[i] for i in A.nonpivots()]
    Jet=matrix(k,[[g(*coords),sum(g.derivative(y)(*coords)*v for y,v in zip(x,tangent))] for g in basis])
    # Multiplication by two quadrics through D17 sends a section to
    # (u,v) with r*u = q*v in degree four. A double zero at P32
    # implies u(P32) = du(P32) = 0 in a local parameter.
    set_random_seed(186)
    for trial in range(1,21):
        q,r=[sum(c*h for c,h in zip(random_vector(k,119),V*mon)) for _ in range(2)]
        if not q(*coords) or not I.reduce(r):
            continue
        polys=[I.reduce(z*w) for z in (r,-q) for w in basis]
        coeffs=[h.dict() for h in polys]
        keys=sorted(set(m for row in coeffs for m in row))
        B=matrix(k,[[row.get(m,0) for m in keys] for row in coeffs])
        if B.rank()!=88:
            continue
        # h^0(Z)>=2 by Riemann-Roch. The 2-dimensional kernel
        # therefore equals the image of H^0(Z) by multiplication.
        n=90-B.augment(Jet.stack(matrix(k,45,2))).rank()
        print(p,'rank',B.rank(),'with jet',90-n,'h^0(Z-2P)',n,flush=True)
        assert n==int(p in d.prime_divisors())
        break
    else:
        raise AssertionError('inconclusive rank check')
