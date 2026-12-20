"""Line functions from one observable by summing products over scalar orbits.

Run with sage -python. Tests rank first. Reconstruct matrices and a
polynomial only if every entry passes the extra precision test.
"""
from itertools import combinations_with_replacement
import argparse

import json
from sage.all import GF, ZZ, matrix

from lines import Unramified
from recognize import P, load, test


def orbits(degree):
    seen = set()
    for m in combinations_with_replacement(range(15), degree):
        if m in seen:
            continue
        orbit = sorted({tuple(sorted((a*j+b)%15 for j in m))
                        for a in [1,2,4,8] for b in range(15)})
        seen.update(orbit)
        yield orbit


def features(R,v):
    # Cyclic shifts are scalar multiplications. Multiplication of indices
    # by two acts by the automorphism of the scalar field.
    out = []
    for d in range(1,4):
        for orbit in orbits(d):
            total = [0]*17
            for js in orbit:
                m = v[js[0]]
                for j in js[1:]:
                    m = R.mul(m,v[j])
                total = R.add(total,m)
            out.append(total)
    assert len(out)==20
    return out


def scaled_value(R, z, scale):
    return [c*scale % R.m for c in z]


def centered(residue, n, hold):
    """Train on n-hold digits, check the signed integer on all n."""
    m = P**(n-hold)
    y = (residue+m//2)%m-m//2
    if (y-residue)%P**n:
        raise ValueError("integer reconstruction failed at held-out precision")
    return y


def recover_matrices(R, vals, ids, n, hold):
    # Try to clear the denominators with the FIRST trace alone.
    z = test(R.trace(vals[1]),n,hold)
    if z is None:
        raise ValueError("first trace not recognized")
    d = z.denominator
    deg = [0,1]+[2]*4+[3]*15
    scaled = [scaled_value(R,x,d**k) for x,k in zip(vals,deg)]
    v = [scaled[i] for i in ids]
    mats = []
    for a in (scaled[0],scaled[1]):
        B = matrix(ZZ,17,17)
        for r,x in enumerate(v):
            xa = R.mul(x,a)
            for s in range(r+1):
                t = R.trace(R.mul(xa,v[s]))
                try:
                    y = centered(t,n,hold)
                except ValueError as exc:
                    raise ValueError(f"matrix {len(mats)}, row {r}, column {s}") from exc
                B[r,s] = B[s,r] = y
        print("matrix",len(mats),"max bits",max(abs(c).nbits() for c in B.list()))
        mats.append(B)
    return d, scaled[1], mats


def compute(n,vs,hold,shift=None):
    R=Unramified(n)
    one=[1]+[0]*16
    X,Y=[features(R,R.points(vs,i)) for i in [1,2]]
    assert X[0]==R.line(vs,1) and Y[0]==R.line(vs,2)
    # Select alignment using only the rational second moment.
    matches = []
    for j in range(17):
        vals = [one]+[R.add(x,y) for x,y in zip(X,Y)]
        A = matrix(GF(P),vals).transpose()
        z = vals[1]
        s = test(R.trace(R.mul(z,z)),n,hold)
        print("alignment",j,"rank",A.rank(),"second moment recognized",s is not None)
        if (shift is None and s is not None) or j==shift:
            matches.append((j,vals,A.pivots()))
        Y=[R.frob(y) for y in Y]
    if len(matches)!=1:
        raise ValueError(f"expected one matching alignment, got {len(matches)}")
    j,vals,ids = matches[0]
    assert len(ids)==17
    print("selected alignment",j,"columns",ids)
    d,a,mats = recover_matrices(R,vals,ids,n,hold)
    B,C = mats
    assert B.change_ring(GF(P)).det() != 0
    # Compute in exact arithmetic. This step uses no field polynomial.
    f = (B.inverse()*C).charpoly().change_ring(ZZ)
    assert f.change_ring(GF(P)).is_irreducible()
    assert not any(R.evaluate([int(c) for c in f.list()],a))
    print("irreducible degree",f.degree(),"max coefficient bits",max(abs(c).nbits() for c in f.list()))
    return {"precision":n,"held_out":hold,"alignment":int(j),
            "columns":list(map(int,ids)),"scale":int(d),
            "matrices":[[list(map(int,row)) for row in M.rows()] for M in mats],
            "coefficients_low_to_high":list(map(int,f.list()))}


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("files",nargs="+")
    ap.add_argument("--shift",type=int,choices=range(17))
    ap.add_argument("--hold",type=int,default=36)
    ap.add_argument("--save")
    args=ap.parse_args()
    n,vs=load(args.files)
    assert 0 < args.hold < n
    result = compute(n,vs,args.hold,args.shift)
    if args.save:
        with open(args.save,"x") as out:
            json.dump(result,out,indent=2)
            out.write("\n")


if __name__=="__main__":
    main()
