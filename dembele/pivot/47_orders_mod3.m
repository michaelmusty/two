// D181 (route B, written proof), the prime 3: exact local data for the
// reduced cubic  2 z^3 + 2 B z^2 + A1 z + A0/ell  over C mod 3 at the
// reductions of the 27 branch points: the orders of vanishing of ell, A0,
// A1, B, n, d at each point. An order of vanishing is read off from the
// first nonzero coefficient of a power series, so it does not depend on
// the truncation. Total ramification at Q follows when
// c0 = ord(A0) - ord(ell) is negative and prime to 3 (Newton polygon with
// the single slope c0/3). This replaces the truncated function fields of
// script 45c in the proof.
// Files: exact_lists.m, three.m.
SetQuitOnError(true); SetColumns(0); SetSeed(453);
load "exact_lists.m";
load "three.m";
QQ := Rationals(); p := 3; k := GF(3);
ToK := func<x | (k!Numerator(QQ!x))/(k!Denominator(QQ!x))>;
R := PolynomialRing(k, 16); P15 := ProjectiveSpace(R);
mon := [R.(pr[1])*R.(pr[2]) : pr in pairs];
polys := [&+[ToK(r[t])*mon[t] : t in [1..136]] : r in rows];
// the quadrics through D17 and the linear forms through B3, saturated over Z before reduction
ZZ := Integers();
function Prim(v) d := LCM([Denominator(QQ!c) : c in v]); w := [ZZ!(d*QQ!c) : c in v]; g := GCD(w); return [c div g : c in w]; end function;
satD := Saturation(Matrix(ZZ, [Prim(Eltseq(r)) : r in rows] cat [Prim(Eltseq(r)) : r in D17_extra_rows]));
satB := Saturation(Matrix(ZZ, [Prim(Eltseq(r)) : r in B3_linear_rows]));
d17q := [&+[k!satD[i][t]*mon[t] : t in [1..136]] : i in [1..Nrows(satD)]];
b3l := [&+[k!satB[i][t]*R.t : t in [1..16]] : i in [1..Nrows(satB)]];
ell := &+[ToK(B3_linear_rows[1][t])*R.t : t in [1..16]];
SD := Scheme(P15, polys cat d17q); SB := Scheme(P15, polys cat b3l);
printf "S45c|modulo 3: D17: %o quadrics, degree %o, reduced %o; B3: %o linear forms, degree %o, reduced %o, degree of the reduced scheme %o\n", #d17q, Degree(SD), IsReduced(SD), #b3l, Degree(SB), IsReduced(SB), Degree(ReducedSubscheme(SB));
Mono := func<ex | &*[R.i^ex[i] : i in [1..16]]>;
B := &+[k!t3_B[i]*Mono(t3_exps2[i]) : i in [1..#t3_B]];
A1 := &+[k!t3_A1[i]*Mono(t3_exps4[i]) : i in [1..#t3_A1]];
A0 := &+[k!t3_A0[i]*Mono(t3_exps7[i]) : i in [1..#t3_A0]];
p32 := [ToK(c) : c in P32_coordinates];
function LocalCoordinates(pt, KK, polysK, PREC)
    anchor := Min([i : i in [1..16] | pt[i] ne 0]);
    pt := [x/pt[anchor] : x in pt]; vars := [i : i in [1..16] | i ne anchor];
    J := Matrix(KK, [[Evaluate(Derivative(z, j), pt) : j in vars] : z in polysK]);
    assert Rank(J) eq 14;
    inds := []; rowlist := [];
    for i in [1..#polysK] do
        trial := rowlist cat [Eltseq(J[i])];
        if Rank(Matrix(KK, trial)) gt #rowlist then Append(~rowlist, Eltseq(J[i])); Append(~inds, i); end if;
        if #inds eq 14 then break; end if;
    end for;
    parameter := 0;
    for candidate in vars do
        deps := [j : j in vars | j ne candidate];
        mat := Matrix(KK, [[Evaluate(Derivative(polysK[i], j), pt) : j in deps] : i in inds]);
        if Determinant(mat) ne 0 then parameter := candidate; break; end if;
    end for;
    assert parameter ne 0;
    PS<t> := PowerSeriesRing(KK, PREC);
    xs := [PS!x + O(t^PREC) : x in pt]; xs[parameter] +:= t;
    for n in [1..PREC-1] do
        rhs := Vector(KK, [-Coefficient(Evaluate(polysK[i], xs), n) : i in inds]);
        corr := Solution(Transpose(mat), rhs);
        for j in [1..14] do xs[deps[j]] +:= corr[j]*t^n; end for;
    end for;
    return xs;
end function;


nn := &+[ToK(rational_numerator[t])*mon[t] : t in [1..136]];
dd := &+[ToK(rational_denominator[t])*mon[t] : t in [1..136]];
function OrdAt(pt, KK, polysK, Rk, PREC)
    xs := LocalCoordinates(pt, KK, polysK, PREC);
    ev := func<F | Evaluate(Rk!F, xs)>;
    V := func<F | IsWeaklyZero(s) select -1 else Valuation(s) where s is ev(F)>;
    return [V(ell), V(A0), V(A1), V(B), V(nn), V(dd)];
end function;
SP := Scheme(P15, polys cat [f*g : f in d17q, g in b3l]);
seen := {}; npts := 0; lower := 0;
Rk := R; polysK := polys;
r := OrdAt(p32, k, polysK, Rk, 60);
printf "S47|P32 (on D17: %o, on B3: %o): orders of [ell, A0, A1, B, n, d] = %o\n", &and[Evaluate(z, p32) eq 0 : z in d17q], &and[Evaluate(z, p32) eq 0 : z in b3l], r;
assert IsOdd(r[5] + r[6]); lower +:= 1; npts +:= 1;
for d in [1..17] do
    KK := GF(3^d);
    pts := [Eltseq(q) : q in RationalPoints(SP, KK)];
    new := [q : q in pts | not q in seen];
    if #new eq 0 then continue; end if;
    Rk := ChangeRing(R, KK); polysK := [Rk!f : f in polys];
    while #new gt 0 do
        pt := new[1];
        orbit := {pt}; q := pt; for i in [1..d - 1] do q := [c^3 : c in q]; Include(~orbit, q); end for;
        new := [q : q in new | not q in orbit]; seen join:= orbit;
        onD := &and[Evaluate(z, pt) eq 0 : z in d17q]; onB := &and[Evaluate(z, pt) eq 0 : z in b3l];
        r := OrdAt(pt, KK, polysK, Rk, 60);
        assert not -1 in r;
        c0 := r[2] - r[1]; odd := IsOdd(r[5] + r[6]);
        tot := c0 lt 0 and c0 mod 3 ne 0;
        // lower bound for the different exponent: wild total ramification gives >= 3, and its parity is that of ord(n) + ord(d)
        lb := tot select (odd select 3 else 4) else (odd select 1 else 0);
        printf "S47|orbit of degree %o (on D17: %o, on B3: %o): orders of [ell, A0, A1, B, n, d] = %o; c0 = %o; totally ramified by the Newton polygon: %o; ord(n) + ord(d) odd: %o; different exponent >= %o\n", #orbit, onD, onB, r, c0, tot, odd, lb;
        lower +:= #orbit*lb; npts +:= #orbit;
    end while;
end for;
printf "S47|%o geometric points; degree of the different >= %o; genus of the reduced cubic >= %o\n", npts, lower, 46 + lower/2;
print "DONE|47";
quit;
