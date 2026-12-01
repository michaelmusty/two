// D180, stage 2 (route B): exact verification over Q of
//     -3 * Delta * n * d = kappa * S^2    on C,
// Delta = 2 F4^3 ell^2 + F7^2, S the form of degree 9 found by script 41.
// Both sides are forms of degree 18; their difference D vanishes on C iff it
// vanishes on 19 members of the pencil x15 = c*x16 (c = 0..18): the pencil
// has no base point on C, so the 19 sections are disjoint and of degree 30
// each, 570 > 18*30. On each section the test is exact arithmetic in the
// 30-dimensional algebra Q[x]/(I, x15 - c*x16, x16 - 1) by normal forms.
// Files: exact_lists.m, cx_in.m, ci_N.m, sq_in.m.
SetQuitOnError(true); SetColumns(0);
load "exact_lists.m";
load "cx_in.m";
load "ci_N.m";
load "sq_in.m";
QQ := Rationals();
RQ := PolynomialRing(QQ, 16, "grevlex");
monQ := [RQ.(pr[1])*RQ.(pr[2]) : pr in pairs];
polysQ := [&+[QQ!r[t]*monQ[t] : t in [1..136]] : r in rows];
MonoQ := func<ex | &*[RQ.i^ex[i] : i in [1..16]]>;
AQ := (&+[cx_A[i]*MonoQ(cx_exps4[i]) : i in [1..#cx_A]])/ci_NA;
PQ := (&+[cx_P[i]*MonoQ(cx_exps7[i]) : i in [1..#cx_P]])/ci_NP;
ellQ := &+[QQ!B3_linear_rows[1][i]*RQ.i : i in [1..16]];
nQ := &+[QQ!rational_numerator[t]*monQ[t] : t in [1..136]];
dQ := &+[QQ!rational_denominator[t]*monQ[t] : t in [1..136]];
SQ := &+[sq_S[i]*MonoQ(sq_exps[i]) : i in [1..#sq_S]];
// no base point: (I, x15, x16) has no zero
Jb := ideal<RQ | polysQ cat [RQ.15, RQ.16]>;
printf "S42|pencil x15 = c*x16: Hilbert polynomial of the base locus on C: %o\n", HilbertPolynomial(Jb);
assert HilbertPolynomial(Jb) eq 0;
allok := true;
for c in [0..18] do
    J := ideal<RQ | polysQ cat [RQ.15 - c*RQ.16, RQ.16 - 1]>; Groebner(J);
    NF := func<f | NormalForm(f, J)>;
    dimJ := #MonomialBasis(RQ/J);
    a := NF(AQ); b := NF(PQ); l := NF(ellQ); s := NF(SQ);
    lhs := NF(-3*NF(NF(2*NF(NF(a^2)*a)*NF(l^2) + NF(b^2))*NF(nQ))*NF(dQ));
    rhs := NF(sq_kappa*NF(s^2));
    ok := lhs eq rhs;
    allok and:= ok and dimJ eq 30;
    printf "S42|c = %o: algebra of dimension %o; identity holds: %o; S nonzero on the section: %o [%o s]\n", c, dimJ, ok, s ne 0, Cputime();
end for;
printf "S42|identity -3*Delta*n*d = %o*S^2 verified on 19 sections: %o\n", sq_kappa, allok;
printf "DONE|42 [%o s]\n", Cputime();
quit;
