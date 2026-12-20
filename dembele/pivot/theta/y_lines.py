"""Check separation and invariant ranks for the 136 possible scalar actions.

Python 3 with NumPy. All computations are in characteristic 673. The test
does not decide which action gives the global Galois-stable partition.
"""
import argparse
from ast import literal_eval
from itertools import combinations
from hashlib import sha256
import json
import numpy as np

from build import ROOT, build_y
from pairing import isotropic, mul, powers, times, vector
from recognize import mul as polymul

P = 673
PHI = [131,1]+[0]*15+[1]
RESULTS = ROOT / "results"
GAMMA = powers(156,255)
FROB = powers(2,17)


def frobenius():
    x = [0,1]+[0]*15
    y = [1]+[0]*16
    for _ in range(P):
        y = polymul(y,x,PHI,P)
    rows = [[1]+[0]*16]
    for _ in range(16):
        rows.append(polymul(rows[-1],y,PHI,P))
    return np.array(rows,dtype=np.int64)


def read_values():
    F = frobenius()
    values = np.zeros((65536,17),dtype=np.int64)
    seen = set()
    trace = 0
    digest = sha256(build_y(True)).hexdigest()
    for job in range(16):
        text = (RESULTS / f"weil_y673_{job:02d}.txt").read_text()
        assert text.startswith("INPUT "+digest+"\n")
        assert text.rstrip().endswith("DONE|52_Y_ORBITS")
        modulus = text.split("S52|modulus ",1)[1].splitlines()[0]
        assert literal_eval(modulus.strip())==PHI
        lines = [s for s in text.splitlines() if s.startswith("VALUE|")]
        assert len(lines)==(15 if job==15 else 256)
        for i,line in enumerate(lines):
            _,p,a,b,c = line.split("|")
            v = vector(int(a),int(b))
            expected = vector(0,GAMMA[i]) if job==15 else vector(GAMMA[job],i^(i>>1))
            assert v==expected and int(p)==P
            if job==i==0:
                assert line in (RESULTS/"weil_y673_d186.txt").read_text().splitlines()
            z = np.array(literal_eval(c),dtype=np.int64)
            assert z.shape==(17,) and np.all((z>=0)&(z<P))
            trace += 17*int(z[0])-16*int(z[16])
            for t in FROB:
                u = times(t,v)
                assert u and u not in seen
                values[u] = z
                seen.add(u)
                z = z@F % P
            assert np.array_equal(z,values[v])
    assert len(seen)==65535
    distinct = len(set(row.tobytes() for row in values))
    assert distinct==65536
    print("3855 representatives yield 65535 distinct nonzero values",flush=True)
    total = values.sum(axis=0)%P
    assert not total[1:].any() and total[0]==trace%P
    print("First trace mod 673",total[0],flush=True)
    return F,values


def orbits():
    # Cyclic offsets on a 255-point line, modulo scalar-field automorphisms.
    seen = set()
    groups = []
    for i in range(255):
        if i not in seen:
            g = sorted({i*2**a%255 for a in range(8)})
            groups.append(g)
            seen.update(g)
    return groups


def echelon(A,reduce=False):
    A = A.copy()
    r = 0
    pivots = []
    for j in range(A.shape[1]):
        idx = np.flatnonzero(A[r:,j])
        if not len(idx):
            continue
        A[[r,r+idx[0]]] = A[[r+idx[0],r]]
        A[r] = A[r]*pow(int(A[r,j]),-1,P)%P
        B = A if reduce else A[r+1:]
        row = A[r].copy()
        B[:,j:] = (B[:,j:]-B[:,j:j+1]*row[j:])%P
        A[r] = row
        pivots.append(j)
        r += 1
        if r==len(A):
            break
    return A,pivots


def interpolation():
    # Three polynomials of degree <=16 have product of degree <=48.
    # Evaluate at 49 F_p points, then interpolate and reduce by PHI.
    z = np.arange(49,dtype=np.int64)
    V = np.ones((49,49),dtype=np.int64)
    for i in range(1,49):
        V[:,i] = V[:,i-1]*z%P
    reduction = np.eye(49,17,dtype=np.int64)
    for i in range(17,49):
        reduction[i] = (-131*reduction[i-17]-reduction[i-16])%P
    A,pivots = echelon(np.hstack((V.T,reduction)),reduce=True)
    assert pivots==list(range(49))
    back = A[:,49:]
    assert np.array_equal(V.T@back%P,reduction)
    return V[:,:17].T,back


def line_indices(u,v):
    # F' slopes u,v of the two eigenlines. On this basis the candidate
    # scalar z acts as (z,z^16). Frob acts as (t,t) with t of order 17.
    U = vector(1,u) if u<256 else vector(0,1)
    V = vector(1,v) if v<256 else vector(0,1)
    x = np.array([times(c,U) for c in GAMMA])
    y = np.array([times(GAMMA[16*j%255],V) for j in range(255)])
    # Frobenius acts by t^(1-16) on the slope. Return both fixed
    # lines, then one representative of each of the 15 free orbits.
    return np.stack([x,y]+[x^np.roll(y,-16*i) for i in range(15)])


def invariants(pts,transforms,groups):
    # For each group g, let h_g(j)=sum_{s in g} U(j+s). Include
    # sum U, sum U*h_g and sum U*h_g*h_h over j. This smaller family
    # of cubics avoids enumerating every 3-point configuration.
    V,back = transforms
    n = len(groups)
    inds = np.triu_indices(n)
    out = []
    for line in pts:
        # Polynomial samples for all 255 points and all offset groups.
        h = np.stack([sum(np.roll(line,-j,axis=0) for j in g) for g in groups])
        h = (h@V%P).transpose(2,0,1).copy()
        z = h[:,:1,:]
        a = z.sum(axis=2)
        b = (z*h).sum(axis=2)
        # Integral binary64 arithmetic is exact here. All summands are
        # nonnegative and each dot product is <= 255*672^3 < 2^53.
        cubic = (z*h).astype(np.float64)@np.swapaxes(h.astype(np.float64),1,2)
        c = cubic[:,inds[0],inds[1]].astype(np.int64)
        out.append((np.hstack((a,b,c)).T%P)@back%P)
    obs = np.stack(out)
    assert not obs[:2,:,1:].any()
    assert np.array_equal(obs[:,0,:],pts.sum(axis=1)%P)
    return obs


def rank_test(obs):
    # Replace each length-17 orbit's embeddings by coordinates in the
    # polynomial basis. This is an invertible change over the splitting field.
    A = np.vstack((obs[:2,:,0],obs[2:].transpose(0,2,1).reshape(255,-1)))
    one = np.zeros((257,1),dtype=np.int64)
    one[:2,0] = 1
    one[2::17,0] = 1
    _,pivots = echelon(np.hstack((one,A)))
    return pivots


def sums_test(pts,F):
    s = pts.sum(axis=1)%P
    assert not s[:2,1:].any()
    rows = list(s[:2])
    a = s[2:]
    for _ in range(17):
        rows.extend(a)
        a = a@F%P
    assert np.array_equal(a,s[2:])
    assert len({v.tobytes() for v in rows})==257
    squares = [polymul(x.tolist(),x.tolist(),PHI,P) for x in rows]
    cubes = [polymul(x.tolist(),y,PHI,P) for x,y in zip(rows,squares)]
    moments = np.array([squares,cubes]).sum(axis=1)%P
    assert not moments[:,1:].any()
    return int(moments[0,0]),int(moments[1,0])


def main():
    if not __debug__:
        raise SystemExit("Checks use assertions. Run without -O.")
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit",type=int,default=136,choices=range(1,137),metavar="N")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--save")
    mode.add_argument("--check")
    args = ap.parse_args()
    F,values = read_values()
    groups = orbits()
    transforms = interpolation()
    print(len(groups),"offset orbits,",1+len(groups)+len(groups)*(len(groups)+1)//2,
          "features plus constant",flush=True)
    result = []
    for i,(u,v) in enumerate(combinations(isotropic(),2)):
        if i>=args.limit:
            break
        pts = values[line_indices(u,v)]
        m2,m3 = sums_test(pts,F)
        obs = invariants(pts,transforms,groups)
        pivots = rank_test(obs)
        assert len(pivots)==257
        result.append([u,v,m2,m3,pivots[-1]])
        if i%10==0:
            print(i+1,"pair",(u,v),"moments",m2,m3,"rank",len(pivots),flush=True)
    print(len(result),"candidates passed, distinct second moments",len({r[2] for r in result}),
          "distinct pairs",len({(r[2],r[3]) for r in result}),
          "largest pivot index",max(r[-1] for r in result))
    data = {"columns":["u","v","second_moment","third_moment","last_pivot"],"results":result}
    if args.check:
        with open(args.check) as saved:
            assert json.load(saved)==data
        print("Agrees with saved candidate table.")
    if args.save:
        with open(args.save,"x") as out:
            json.dump(data,out,indent=2)
            out.write("\n")


if __name__=="__main__":
    main()
