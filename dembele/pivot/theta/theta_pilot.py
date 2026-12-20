"""A genus-2 experiment in recovering a field from normalized Weil values.
Run with sage -python theta_pilot.py. No external files or remote jobs.
"""
from sage.all import ZZ, QQ, GF, Zmod, PolynomialRing, PowerSeriesRing, matrix, vector, pari
from itertools import combinations
from math import prod

x = PolynomialRing(ZZ, "x").gen()
f = x**6 - 2*x**5 - 5*x**2 - 2*x - 1
p = 887
pairs = list(combinations(range(6), 2))
lines = [s for s in combinations(pairs, 3) if len(set(sum(s, ()))) == 6]
spreads = [s for s in combinations(lines, 5) if len(set(sum(s, ()))) == 15]
assert len(spreads) == 6

def local_values(N, count=4):
    R = Zmod(p**N)
    roots = sorted(int(a) for a, _ in f.roots(GF(p)))
    assert len(roots) == 6
    df = f.derivative()
    A = []
    for a in roots:
        a = R(a)
        for _ in range(N.bit_length()):
            a -= f(a) / df(a)
        assert f(a) == 0
        A.append(a)
    t = PowerSeriesRing(R, 't', default_prec=count).gen().add_bigoh(count)
    B = [a/(1-a*t) for a in A]
    # At t=0 we work at infinity. For variable t use z=x/(1-t*x).
    # The normalized sextic has roots B, with top square root z^3+s*z^2+k*z+...
    s = -sum(B)/2
    k = (sum(B[i]*B[j] for i,j in pairs)-s**2)/2
    V = {}
    for i,j in pairs:
        u, v = B[i]+B[j], B[i]*B[j]
        cross = prod((B[i]-B[l])*(B[j]-B[l]) for l in range(6) if l not in (i,j))
        w = (k+s*u+u**2-v)**4 / cross
        V[i,j] = vector(R, [w[h] for h in range(count)])
    return R, V

def moments(R, V, spread, chosen):
    rows = [sum(V[e] for e in L) for L in spread]
    E = matrix(R, [[1]+[r[i] for i in chosen] for r in rows])
    if not E.det().is_unit():
        return None
    D = E.column(1)
    return E.transpose()*E, E.transpose()*matrix.diagonal(D)*E

def lift(M):
    return matrix(QQ, [[v.rational_reconstruction() for v in row] for row in M.rows()])

def ht(M):
    return max(max(abs(c.numerator()).nbits(),c.denominator().nbits()) for c in M.list())

def main():
    print("Sextic", f, pari(f).polgalois())
    R,V = local_values(7)
    chk,values = local_values(24)
    good = []
    for i,sp in enumerate(spreads):
        columns = tuple(range(4))
        m = moments(R,V,sp,columns)
        if m is None:
            print(i, "no independent columns")
            continue
        try:
            B,C = map(lift,m)
        except (ValueError, ArithmeticError):
            print(i,"reconstruction failed")
            continue
        b,c = moments(chk,values,sp,columns)
        ok = B.change_ring(chk)==b and C.change_ring(chk)==c
        print(i, "entry heights in bits", ht(B), ht(C), "extra precision passed", ok)
        if ok:
            P=(B.inverse()*C).charpoly()
            print("charpoly",P,"ht",ht(matrix(QQ,[P.list()])))
            g = pari(P).polredabs()
            print("reduced",g, pari(g).polgalois())
            resolvent = pari("nfresolvent")(g)
            print("sextic resolvent",resolvent)
            assert int(pari(g).polgalois()[0]) == 60
            assert pari("nfisisom")(resolvent,pari(f)) != 0
            good.append((i,P))
    assert len(good)==1

if __name__ == "__main__":
    main()
