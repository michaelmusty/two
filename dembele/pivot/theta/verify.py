"""Offline replay of the D186 control, starting with the Magma value logs.

Uses the Python standard library. Run without -O. No Magma, Sage or network.
"""
import hashlib
from itertools import combinations_with_replacement, groupby
import json
from math import isqrt

from build import ROOT, build
from lines import Unramified
from recognize import P, load, check_overlap, test

H = [68,-2,-128,16,80,40,32,-80,-32,64,0,-16,16,8,0,0,-2,1]
RESULTS = ROOT / "results"


def determinant(rows):
    """Fraction-free elimination of a square integer matrix."""
    a = [row[:] for row in rows]
    n = len(a)
    sign = prev = 1
    for k in range(n-1):
        if not a[k][k]:
            r = next((i for i in range(k+1,n) if a[i][k]), None)
            if r is None:
                return 0
            a[k],a[r] = a[r],a[k]
            sign = -sign
        for i in range(k+1,n):
            for j in range(k+1,n):
                top = a[k][k]*a[i][j]-a[i][k]*a[k][j]
                a[i][j],rem = divmod(top,prev)
                assert not rem
        prev = a[k][k]
    return sign*a[-1][-1]


def product(a,b,f):
    """Exact product in Z[t]/f, with monic f of degree 17."""
    c = [0]*33
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    for i in range(32,16,-1):
        for j,z in enumerate(f[:-1]):
            c[i-17+j] -= c[i]*z
    return c[:17]


def check_irreducible(f):
    assert len(f)==18 and f[-1]==1
    # Every irreducible factor of x^(p^17)-x has degree 1 or 17.
    assert all(sum(c*a**j for j,c in enumerate(f))%P for a in range(P))
    x = [0,1]+[0]*15
    y = x
    for _ in range(17):
        z = y
        for _ in range(P-1):
            z = [c%P for c in product(z,y,f)]
        y = z
    assert y==x


def check_field(f,w):
    assert w["base_low_to_high"]==H
    for poly in (H,f):
        check_irreducible(poly)
    num,den = w["numerator_low_to_high"],w["denominator"]
    assert len(num)==17 and den>0
    # Compute den^17*f(num/den) exactly, reducing modulo H at each step.
    val = [0]*17
    for j,c in enumerate(reversed(f)):
        val = product(val,num,H)
        val[0] += c*den**j
    assert not any(val)
    print("Both polynomials irreducible mod 31. Exact embedding in the degree-17 control passed.")


def check_pencil(f,B,C):
    det = determinant(B)
    assert det%P
    # Degree at most 17 on both sides, so 18 distinct evaluations suffice.
    for z in range(-8,10):
        M = [[z*b-c for b,c in zip(r,s)] for r,s in zip(B,C)]
        assert determinant(M)==det*sum(c*z**i for i,c in enumerate(f))
    print("Exact det(zB-C) = det(B) f(z) passed.")


def features(R,points):
    # Regroup all monomials by smallest index tuple under the affine action.
    # A minimum must contain 0, so translate one of the indices to 0.
    def key(js):
        return min(tuple(sorted((j-t)*a%15 for j in js))
                   for t in js for a in (1,2,4,8))

    out = []
    for d in range(1,4):
        terms = sorted(combinations_with_replacement(range(15),d),key=key)
        for _,orbit in groupby(terms,key):
            total = [0]*17
            for js in orbit:
                v = points[js[0]]
                for j in js[1:]:
                    v = R.mul(v,points[j])
                total = R.add(total,v)
            out.append((d,total))
    assert [d for d,_ in out]==[1]+[2]*4+[3]*15
    return out


def check_logs(info):
    lo = RESULTS / "weil_32_1_30.txt"
    hi = sorted(RESULTS.glob("weil_256_*.txt"))
    source = build().replace('Read("results/', 'Read("c16/')
    digest = hashlib.sha256(source.encode()).hexdigest()
    for path in [lo]+hi:
        text = path.read_text()
        assert text.startswith("INPUT "+digest+" ")
        assert "U_0=1" in text
    assert lo.read_text().count("pencil check true")==30
    n,values = load(hi)
    check_overlap(load([lo]),(n,values))
    hold = info["held_out"]
    assert n==info["precision"]==256 and hold==36
    R = Unramified(n)
    check_irreducible(R.phi)
    X,Y = [features(R,R.points(values,i)) for i in (1,2)]
    shifts = []
    for j,y in enumerate(R.orbit(Y[0][1])):
        a = R.add(X[0][1],y)
        if test(R.trace(R.mul(a,a)),n,hold) is not None:
            shifts.append(j)
    assert shifts==[info["alignment"]]
    t1,t2 = R.trace(X[0][1]),R.trace(Y[0][1])
    trace = test(t1+t2,n,180)
    d = trace.denominator
    assert d==info["scale"]
    assert d==(7*701*1783867)**4
    sq = test((t1-t2)**2*pow(2,-1,R.m),n,hold)
    b = isqrt(sq.numerator)
    assert sq.denominator==d**2 and b*b==sq.numerator
    rt = (t1-t2)*d*pow(b,-1,R.m)%R.m
    assert rt%P==8 and rt*rt%R.m==2
    print(f"Packet traces agree with ({trace.numerator} +/- {b} sqrt(2))/(2*{d}).")
    vals = [[1]+[0]*16]
    for (k,x),(_,y) in zip(X,Y):
        v = R.add(x,R.orbit(y)[shifts[0]])
        vals.append([c*d**k%R.m for c in v])
    vectors = [vals[i] for i in info["columns"]]
    assert len(vectors)==17 and determinant(vectors)%P
    B,C = info["matrices"]
    for matrix,weight in zip((B,C),vals[:2]):
        assert len(matrix)==17 and all(len(row)==17 for row in matrix)
        for i,v in enumerate(vectors):
            u = R.mul(weight,v)
            for j in range(i+1):
                c = matrix[i][j]
                assert c==matrix[j][i] and 2*abs(c)<P**(n-hold)
                assert c%R.m==R.trace(R.mul(u,vectors[j]))
    assert not any(R.evaluate(info["coefficients_low_to_high"],vals[1]))
    print("Unique alignment",shifts[0], "and all 306 entries and the root agree mod 31^256.")


def main():
    if not __debug__:
        raise SystemExit("Checks use assertions. Run without -O.")
    info = json.loads((RESULTS / "harbater_moments_d186.json").read_text())
    w = json.loads((RESULTS / "harbater_witness_d186.json").read_text())
    f = info["coefficients_low_to_high"]
    check_logs(info)
    check_pencil(f,*info["matrices"])
    check_field(f,w)


if __name__=="__main__":
    main()
