"""Reconstruct power sums over both script-24 sets, checking held-out digits."""
import argparse
import ast
from fractions import Fraction
from math import isqrt
from pathlib import Path

from build import ROOT

P = 31


def modulus():
    src = (ROOT / "results/c16_N1.m").read_text()
    phi = ast.literal_eval(src.split("c16n_modulus :=", 1)[1].split(";")[0].strip())
    assert len(phi) == 18 and phi[-1] == 1
    return phi


def weights(phi):
    # Newton sums for 1,x,...,x^16 in the characteristic-zero lift.
    tr = [17]
    for j in range(1,17):
        tr.append(-j*phi[17-j]-sum(phi[17-i]*tr[j-i] for i in range(1,j)))
    return tr


def mul(a,b,phi,m):
    c = [0]*33
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    for j in range(32,16,-1):
        for i,h in enumerate(phi[:-1]):
            c[j-17+i] -= h*c[j]
    return [x%m for x in c[:17]]


def load(paths):
    values = {}
    n = None
    for path in paths:
        text = Path(path).read_text()
        assert text.rstrip().endswith("DONE|50_C_WEIL")
        for row in text.splitlines():
            if not row.startswith("VALUE|"):
                continue
            _, nn, i, j, v = row.split("|")
            if n is None:
                n = int(nn)
            key = (int(i), int(j))
            assert int(nn)==n and key not in values
            v = ast.literal_eval(v.strip())
            assert len(v)==17 and all(0 <= x < P**n for x in v)
            values[key] = v
    assert set(values)=={(i,j) for i in [1,2] for j in range(15)}
    return n, values


def check_overlap(small, big):
    e, low = small
    n, high = big
    assert n >= e
    for key in sorted(low):
        assert [c%(P**e) for c in high[key]] == low[key], key
    print(f"All 30 vectors agree modulo {P}^{e}")


def reconstruct(a,m):
    bound = isqrt((m-1)//2)
    r,s,u,v = m,a%m,0,1
    while s>bound:
        q = r//s
        r,s,u,v = s,r-q*s,v,u-q*v
    if not v or abs(v)>bound or v%P==0:
        return None
    z = Fraction(s,v)
    if (z.numerator-z.denominator*a)%m:
        return None
    return z


def test(a,n,hold):
    z = reconstruct(a,P**(n-hold))
    if z is not None and (z.numerator-z.denominator*a)%P**n==0:
        return z
    return None


def sums(values,n,powers):
    m = P**n
    phi = modulus()
    tr = weights(phi)
    out = [[0]*powers for _ in range(2)]
    for (i,_),v in values.items():
        w = v
        for j in range(powers):
            out[i-1][j] += sum(a*b for a,b in zip(tr,w))%m
            if j+1 < powers:
                w = mul(w,v,phi,m)
    return [(a%m,b%m) for a,b in zip(*out)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files",nargs="+")
    ap.add_argument("--compare",nargs="+")
    ap.add_argument("--hold",type=int,default=16)
    ap.add_argument("--powers",type=int,default=3)
    args = ap.parse_args()
    n, values = load(args.files)
    assert 0 < args.hold < n
    if args.compare:
        check_overlap(load(args.compare),(n,values))
    print(f"31^{n}, {args.hold} held out. Numerator/denominator bound {isqrt((P**(n-args.hold)-1)//2).bit_length()} bits")
    for j,(a,b) in enumerate(sums(values,n,args.powers),1):
        for name,r in [('total',a+b),('difference squared / 2',(a-b)**2*pow(2,-1,P**n))]:
            z = test(r,n,args.hold)
            print(j,name, "no match" if z is None else str(z))
            if z is not None:
                print("bits", abs(z.numerator).bit_length(),z.denominator.bit_length())


if __name__ == "__main__":
    main()
