// D180, stage 2 (route B): facts about the cover Y -> C given by
//     2 Z^3 + 3 F4 Z + F7/ell = 0,   F4 = A/N_A, F7 = P/N_P  (D179),
// Delta = 2 F4^3 ell^2 + F7^2.
// Exact over Q:
//   E1  Delta vanishes on D17 (it vanishes at P32 by the definition of jj);
//   E2  F7*lambda lies in (I, ell) for every linear form lambda through B3,
//       so F7/ell has poles only on B3.
// Modulo the prime P (a prime at which C is smooth, stage 1):
//   (the common zeros of F4 and F7 are treated in script 40)
//   M2  ell has 30 distinct zeros on C, 9 of them B3;
//   M3  F7 does not vanish at any point of B3;
//   M4  Delta has a simple zero at each point of D17 and at P32.
// Consequences over the algebraic closure of Q (specialization): ell has
// simple zeros, F7/ell has simple poles exactly at B3, so B3 is totally
// ramified and no other zero of ell is; D17 and P32 are simple branch
// points. Total ramification elsewhere: script 40. That there are no other
// simple branch points is a separate identity (Delta*n*d = kappa*S^2).
// Env P. Files: exact_lists.m, cx_in.m, ci_N.m.
SetQuitOnError(true); SetColumns(0); SetSeed(39);
p := StringToInteger(GetEnv("P"));
load "exact_lists.m";
load "cx_in.m";
load "ci_N.m";
QQ := Rationals(); ZZ := Integers();
assert cx_j*ci_NP^2/ci_NA^3 eq -2;
// ---------- exact part ----------
RQ := PolynomialRing(QQ, 16, "grevlex");
monQ := [RQ.(pr[1])*RQ.(pr[2]) : pr in pairs];
polysQ := [&+[QQ!r[t]*monQ[t] : t in [1..136]] : r in rows];
d17Q := [&+[QQ!r[t]*monQ[t] : t in [1..136]] : r in D17_extra_rows];
b3Q := [&+[QQ!r[t]*RQ.t : t in [1..16]] : r in B3_linear_rows];
MonoQ := func<ex | &*[RQ.i^ex[i] : i in [1..16]]>;
AQ := &+[cx_A[i]*MonoQ(cx_exps4[i]) : i in [1..#cx_A]];
PQ := &+[cx_P[i]*MonoQ(cx_exps7[i]) : i in [1..#cx_P]];
JD := ideal<RQ | polysQ cat d17Q>; Groebner(JD);
nA := NormalForm(AQ, JD); nP := NormalForm(PQ, JD); nl := b3Q[1];
dl := NormalForm(2*ci_NP^2*NormalForm(NormalForm(nA^2, JD)*nA, JD)*nl^2 + ci_NA^3*NormalForm(nP^2, JD), JD);
printf "S39|E1: Hilbert polynomial of D17: %o; Delta vanishes on D17: %o [%o s]\n", HilbertPolynomial(JD), dl eq 0, Cputime();
assert dl eq 0;
JL := ideal<RQ | polysQ cat [b3Q[1]]>; Groebner(JL);
e2 := [NormalForm(NormalForm(PQ, JL)*lam, JL) eq 0 : lam in b3Q];
printf "S39|E2: Hilbert polynomial of V(ell): %o; F7*lambda in (I, ell) for the %o linear forms through B3: %o [%o s]\n", HilbertPolynomial(JL), #b3Q, e2, Cputime();
assert &and e2;
// ---------- modulo p ----------
k := GF(p);
ToK := func<x | (k!Numerator(QQ!x))/(k!Denominator(QQ!x))>;
R := PolynomialRing(k, 16); P15 := ProjectiveSpace(R);
mon := [R.(pr[1])*R.(pr[2]) : pr in pairs];
polys := [&+[ToK(r[t])*mon[t] : t in [1..136]] : r in rows];
d17q := [&+[ToK(r[t])*mon[t] : t in [1..136]] : r in D17_extra_rows];
b3l := [&+[ToK(r[t])*R.t : t in [1..16]] : r in B3_linear_rows];
ell := b3l[1];
Mono := func<ex | &*[R.i^ex[i] : i in [1..16]]>;
assert ci_NA mod p ne 0 and ci_NP mod p ne 0;
F4 := (&+[ToK(cx_A[i])*Mono(cx_exps4[i]) : i in [1..#cx_A]])/ToK(ci_NA);
F7 := (&+[ToK(cx_P[i])*Mono(cx_exps7[i]) : i in [1..#cx_P]])/ToK(ci_NP);
SL := Scheme(P15, polys cat [ell]); SB := Scheme(P15, polys cat b3l);
m2 := <Dimension(SL), Degree(SL), IsReduced(SL), Degree(SB), IsReduced(SB)>;
printf "S39|M2: V(ell): dimension, degree, reduced, degree of B3, B3 reduced: %o [%o s]\n", m2, Cputime();
m3 := IsEmpty(Scheme(P15, polys cat b3l cat [F7]));
printf "S39|M3: F7 has no zero on B3: %o\n", m3;
// M4: local expansions at the points of D17 and at P32
SD := Scheme(P15, polys cat d17q);
ptsD := PointsOverSplittingField(SD);
kk := Ring(Universe(ptsD));
printf "S39|D17 mod p: degree %o, reduced %o, %o points over F_p^%o\n", Degree(SD), IsReduced(SD), #ptsD, Degree(kk, k);
Rk := ChangeRing(R, kk); polysk := [Rk!f : f in polys];
p32 := [kk!ToK(c) : c in P32_coordinates];
PREC := 8;
function LocalCoordinates(pt)
    anchor := Min([i : i in [1..16] | pt[i] ne 0]);
    pt := [x/pt[anchor] : x in pt]; vars := [i : i in [1..16] | i ne anchor];
    J := Matrix(kk, [[Evaluate(Derivative(z, j), pt) : j in vars] : z in polysk]);
    assert Rank(J) eq 14;
    inds := []; rowlist := [];
    for i in [1..#polysk] do
        trial := rowlist cat [Eltseq(J[i])];
        if Rank(Matrix(kk, trial)) gt #rowlist then Append(~rowlist, Eltseq(J[i])); Append(~inds, i); end if;
        if #inds eq 14 then break; end if;
    end for;
    parameter := 0;
    for candidate in vars do
        deps := [j : j in vars | j ne candidate];
        mat := Matrix(kk, [[Evaluate(Derivative(polysk[i], j), pt) : j in deps] : i in inds]);
        if Determinant(mat) ne 0 then parameter := candidate; break; end if;
    end for;
    assert parameter ne 0;
    PS<t> := PowerSeriesRing(kk, PREC);
    xs := [PS!x + O(t^PREC) : x in pt]; xs[parameter] +:= t;
    for n in [1..PREC-1] do
        rhs := Vector(kk, [-Coefficient(Evaluate(polysk[i], xs), n) : i in inds]);
        corr := Solution(Transpose(mat), rhs);
        for j in [1..14] do xs[deps[j]] +:= corr[j]*t^n; end for;
    end for;
    return xs;
end function;
vals := [];
for pt in [Eltseq(q) : q in ptsD] cat [p32] do
    xs := LocalCoordinates(pt);
    a := Evaluate(Rk!F4, xs); b := Evaluate(Rk!F7, xs); l := Evaluate(Rk!ell, xs);
    Append(~vals, Valuation(2*a^3*l^2 + b^2));
end for;
printf "S39|M4: order of vanishing of Delta at the points of D17 and at P32: %o\n", vals;
ok := m2 eq <0, 30, true, 9, true> and m3 and #ptsD eq 17 and vals eq [1 : i in [1..18]];
printf "S39|all checks at p = %o: %o\n", p, ok;
printf "DONE|39_BRANCH_CHECKS [%o s]\n", Cputime();
quit;
