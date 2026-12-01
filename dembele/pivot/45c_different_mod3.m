// D180, stage 4 (route B), the prime 3: degree of the different of the
// reduced cubic  2 z^3 + 2 B z^2 + A1 z + A0/ell  over C mod 3 (script 45),
// by local computation at the reductions of the 27 branch points. The
// normalization of the model of C in Q(Y) is etale over C outside the 27
// branch sections (purity of the branch locus; the cubic is separable
// modulo 3), so the reduced curve is unramified over C mod 3 elsewhere and
// its genus is 46 + (degree of the different)/2. Genus 64 means degree 36.
// At a point Q (over F_(3^d), local parameter t) the coefficients are
// Laurent series; they are truncated and the cubic is treated as a function
// field over F_(3^d)(t); the different exponents at the places over t = 0
// are read off, at two truncation orders.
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

function DiffAt(pt, KK, polysK, Rk, PREC)
    xs := LocalCoordinates(pt, KK, polysK, PREC);
    a := Min([i : i in [1..16] | pt[i] ne 0]);
    LS<tt> := LaurentSeriesRing(KK, PREC);
    ev := func<F | LS!Evaluate(Rk!F, xs)>;
    xa := ev(R.a);
    b := ev(B)/xa^2; a1 := ev(A1)/xa^4; a0 := ev(A0)/(ev(ell)*xa^6);
    res := [];
    for cut in [PREC - 12, PREC - 4] do
        KT<T> := FunctionField(KK); PKT<zz> := PolynomialRing(KT);
        tr := func<f | &+[KT | Coefficient(f, i)*T^i : i in [Valuation(f)..Min(cut, AbsolutePrecision(f) - 1)] | Coefficient(f, i) ne 0]>;
        f := 2*zz^3 + 2*tr(b)*zz^2 + tr(a1)*zz + tr(a0);
        if not IsIrreducible(f) then
            // factor over K(T): treat each factor
            fs := [g[1] : g in Factorization(f)];
        else fs := [f]; end if;
        tot := 0; desc := [];
        for g in fs do
            if Degree(g) eq 1 then Append(~desc, <1, 1, 0>); continue; end if;
            FF := FunctionField(g);
            Df := DifferentDivisor(FF);
            for P in Zeros(FF!T) do
                Append(~desc, <RamificationIndex(P), Degree(P), Valuation(Df, P)>); tot +:= Valuation(Df, P)*Degree(P);
            end for;
        end for;
        Append(~res, <tot, desc>);
    end for;
    return res;
end function;
SP := Scheme(P15, polys cat [f*g : f in d17q, g in b3l]);     // D17 and B3
seen := {}; total := 0; npts := 0;
// P32 first
Rk := R; polysK := polys;
r := DiffAt(p32, k, polysK, Rk, 60);
printf "S45c|P32: different <total, [<e, f, d>]> at the two truncations: %o\n", r;
assert r[1][1] eq r[2][1]; total +:= r[1][1]; npts +:= 1;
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
        r := DiffAt(pt, KK, polysK, Rk, 60);
        printf "S45c|orbit of degree %o (on D17: %o, on B3: %o): different at the two truncations: %o\n", #orbit, onD, onB, r;
        assert r[1][1] eq r[2][1];
        total +:= #orbit*r[1][1]; npts +:= #orbit;
    end while;
end for;
printf "S45c|%o geometric points; total degree of the different: %o; genus of the reduced cubic: %o\n", npts, total, 46 + total/2;
printf "DONE|45c [%o s]\n", Cputime();
quit;
