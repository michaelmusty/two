"""Test combined line values in the known degree-17 field. Run with sage -python."""
from sage.all import GF, QQ, Zmod, matrix, vector, PolynomialRing, ZZ, identity_matrix
import argparse
import json
from math import lcm
from fractions import Fraction

from lines import Unramified
from recognize import load, test, P

# Elkies's polynomial as in dembele/magma/391_cm_root_pair_rank.m
H = [68,-2,-128,16,80,40,32,-80,-32,64,0,-16,16,8,0,0,-2,1]


def roots(R, n):
    F = GF(P**17, name="u", modulus=PolynomialRing(GF(P),"t")(R.phi))
    f = PolynomialRing(F,"t")(H)
    y0 = min(f.roots(multiplicities=False),key=lambda r:tuple(map(int,r._vector_())))
    y = list(map(int, y0._vector_()))
    deriv = [i*a for i,a in enumerate(H)][1:]
    w = list(map(int,(1/f.derivative()(y0))._vector_()))
    for k in range(n.bit_length()):
        dz = R.evaluate(deriv,y)
        tmp = R.mul(w,dz)
        w = R.mul(w,[2-tmp[0]]+[-c for c in tmp[1:]])
        y = R.sub(y,R.mul(R.evaluate(H,y),w))
    assert not any(R.evaluate(H,y))
    return R.orbit(y)


def coordinates(R,alpha):
    A = matrix(Zmod(R.m),[R.power(alpha,i) for i in range(17)])
    assert A.det().is_unit()
    return A, A.inverse()


def common_denominator(co,n,hold,block):
    # Short integer vector (d, d*x_1,...,d*x_k) at training precision.
    # Test the common denominator against every coordinate at full precision.
    m = P**(n-hold)
    rnd = m.bit_length()*block//(block+1)
    B = m*identity_matrix(ZZ,block+1)
    B[0] = vector(ZZ,[1]+[int(x)%m for x in co[:block]])
    r = B.LLL()[0]
    d = abs(int(r[0]))
    if not d or d%P==0 or d.bit_length() >= rnd-24:
        return None
    nums = [(int(c)*d+m//2)%m-m//2 for c in co]
    if max(abs(v).bit_length() for v in nums) >= rnd-24:
        return None
    if any((int(c)*d-z)%P**n for c,z in zip(co,nums)):
        return None
    return [Fraction(z,d) for z in nums]


def recover(R,n,ell,hold,basis,block=0):
    A,inv=basis
    for shift,z in enumerate(R.orbit(ell)):
        co = vector(Zmod(R.m),z)*inv
        vals = [test(int(c),n,hold) for c in co]
        if None in vals and block:
            vals = common_denominator(co,n,hold,block)
        if vals and all(c is not None for c in vals):
            assert vector(Zmod(R.m),vals)*A == vector(Zmod(R.m),z)
            yield shift,vals


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("files",nargs="+")
    ap.add_argument("--hold",type=int,default=16)
    ap.add_argument("--block",type=int,choices=range(18),default=0)
    ap.add_argument("--verify-moments")
    ap.add_argument("--save-witness")
    args=ap.parse_args()
    if args.save_witness and not args.verify_moments:
        ap.error("witness needs a polynomial to verify")
    n,vs=load(args.files)
    assert 0 < args.hold < n
    R=Unramified(n)
    L1,L2=[R.line(vs,i) for i in [1,2]]
    # The two packets should admit a Frobenius-equivariant alignment.
    # Each line then has a conjugate in Q[t]/H, if the control model is right.
    alpha=roots(R,n)[0]
    basis=coordinates(R,alpha)
    check=R.add(R.power(alpha,4),R.power(alpha,9))
    assert (0,[int(i in (4,9)) for i in range(17)]) in list(recover(R,n,check,args.hold,basis))
    print("Synthetic element in Q[t]/H recovered")
    found=0
    for j,y in enumerate(R.orbit(L2)):
        z = R.add(L1,y)
        for k,cs in recover(R,n,z,args.hold,basis,args.block):
            if not any(cs[1:]):
                continue
            found+=1
            print("alignment", j, "rotation", k)
            if args.verify_moments:
                with open(args.verify_moments) as f:
                    info=json.load(f)
                assert j==info["alignment"] and n==info["precision"]
                ring=PolynomialRing(QQ,"x")
                E=ring.quotient(ring(H),"t")
                coeff=[c*info["scale"] for c in cs]
                z0=E(ring(coeff))
                poly=ring(info["coefficients_low_to_high"])
                assert poly.degree()==17 and poly(z0)==0
                assert poly.change_ring(GF(P)).is_irreducible()
                print("Exact polynomial identity in the Harbater field passed")
                den=lcm(*(c.denominator for c in coeff))
                witness={"base_low_to_high":H,"rotation":k,"denominator":den,
                         "numerator_low_to_high":[int(c*den) for c in coeff]}
                if args.save_witness:
                    with open(args.save_witness,"x") as out:
                        json.dump(witness,out,indent=2)
                        out.write("\n")
            else:
                print("coordinates",cs)
            print("height bits", max(max(abs(c.numerator).bit_length(),c.denominator.bit_length()) for c in cs))
    print("number of nonconstant matches",found)
    if args.verify_moments:
        assert found==1


if __name__=="__main__":
    main()
