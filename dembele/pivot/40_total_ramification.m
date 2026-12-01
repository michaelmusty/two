// D180, stage 2 (route B), total ramification. Y: 2 Z^3 + 3 F4 Z + F7/ell = 0.
// A point Q of C (outside V(ell)) is totally ramified iff 3 does not divide
// ord_Q(F7) and 3*ord_Q(F4) > 2*ord_Q(F7) (Newton polygon; residue
// characteristic not 2 or 3). So such a point is a common zero of F4 and F7.
// G = the quadric of D178 through D17 + 3*P32, V = a second one; G_res =
// zeros of G on C other than D17, P32.
// Exact over Q:
//   E3  F4*V^2 in (I, G^2) and F7*V^3 in (I, G^3): F4 and F7 vanish to order
//       >= 2 and >= 3 at every point of G_res where V is not zero.
// Modulo P:
//   M5  the zeros of G on C other than D17, P32: 40 distinct points, at each
//       of them ord G = 1, V != 0, ell != 0, ord F4 = 2, ord F7 = 3;
//   M6  the zeros of F4 on C outside V(G) (a scheme of degree 40) contain no
//       zero of F7.
// Consequence (specialization): over the algebraic closure of Q the common
// zeros of F4 and F7 are the 40 points of G_res, with orders exactly (2, 3),
// so none of them is totally ramified; with E2, M2, M3 of script 39 the
// totally ramified points are exactly B3.
// Env P. Files: exact_lists.m, state_in.m (the state file of script 03, for st_exps2), cx_in.m, ci_N.m, cc_in.m (for cc_G).
SetQuitOnError(true); SetColumns(0); SetSeed(40);
p := StringToInteger(GetEnv("P"));
load "exact_lists.m";
load "state_in.m";
load "cx_in.m";
load "ci_N.m";
load "cc_in.m";
QQ := Rationals(); ZZ := Integers();
function ExpOfPair(pr) e := [0 : i in [1..16]]; e[pr[1]] +:= 1; e[pr[2]] +:= 1; return e; end function;
pexps := [ExpOfPair(pr) : pr in pairs];
pos := [Index(pexps, e) : e in st_exps2]; assert not 0 in pos and #pos eq 45;
cpos := [i : i in [1..136] | not i in pos];
R91 := Matrix(QQ, rows); Rci := Submatrix(R91, [1..91], cpos)^-1;
function RedQ(v)
    v := Vector(QQ, v);
    w := v - Vector(QQ, [v[i] : i in cpos])*Rci*R91;
    return [w[i] : i in pos];
end function;
D17q := Matrix(QQ, [RedQ(r) : r in D17_extra_rows]); assert Rank(D17q) eq 28;
x0 := [QQ!c : c in P32_coordinates];
anchor := Min([i : i in [1..16] | x0[i] ne 0]);
x0 := [c/x0[anchor] : c in x0];
vars := [i : i in [1..16] | i ne anchor];
LQ := [ZeroMatrix(QQ, 91, 16) : j in [1..16]];
for t in [1..#pairs] do
    a := pairs[t][1]; c := pairs[t][2];
    for i in [1..91] do LQ[a][i, c] +:= rows[i][t]; LQ[c][i, a] +:= rows[i][t]; end for;
end for;
x0c := Matrix(QQ, 16, 1, x0);
JQ := HorizontalJoin([LQ[j]*x0c : j in vars]);
kerJ := KernelMatrix(Transpose(JQ)); assert Nrows(kerJ) eq 1;
x1 := [QQ!0 : i in [1..16]]; for j in [1..15] do x1[vars[j]] := kerJ[1, j]; end for;
rhs := -R91*Matrix(QQ, 136, 1, [x1[pr[1]]*x1[pr[2]] : pr in pairs]);
sol := Solution(Transpose(JQ), Transpose(rhs));
x2 := [QQ!0 : i in [1..16]]; for j in [1..15] do x2[vars[j]] := sol[1, j]; end for;
PQt<tq> := PolynomialRing(QQ);
xs := [x0[j] + x1[j]*tq + x2[j]*tq^2 : j in [1..16]];
cond3 := Matrix(QQ, [[Coefficient(m, k) : k in [0..2]] where m is &*[xs[t]^e[t] : t in [1..16] | e[t] ne 0] : e in st_exps2]);
Aq := KernelMatrix(D17q*cond3)*D17q; assert Nrows(Aq) eq 25;
Aq := LLL(Saturation(Matrix(ZZ, [[c*d : c in Eltseq(Aq[i])] where d is LCM([Denominator(c) : c in Eltseq(Aq[i])]) : i in [1..25]])));
Gq := Eltseq(Aq[1]); Vq := Eltseq(Aq[2]);
assert Gq eq cc_G or Gq eq [-c : c in cc_G];
printf "S40|G is the quadric of D178; V = second reduced quadric through D17 + 3*P32 [%o s]\n", Cputime();
// ---------- exact ----------
RQ := PolynomialRing(QQ, 16, "grevlex");
monQ := [RQ.(pr[1])*RQ.(pr[2]) : pr in pairs];
polysQ := [&+[QQ!r[t]*monQ[t] : t in [1..136]] : r in rows];
MonoQ := func<ex | &*[RQ.i^ex[i] : i in [1..16]]>;
GQ := &+[Gq[i]*MonoQ(st_exps2[i]) : i in [1..45]]; VQ := &+[Vq[i]*MonoQ(st_exps2[i]) : i in [1..45]];
AQ := &+[cx_A[i]*MonoQ(cx_exps4[i]) : i in [1..#cx_A]];
PQ := &+[cx_P[i]*MonoQ(cx_exps7[i]) : i in [1..#cx_P]];
J2 := ideal<RQ | polysQ cat [GQ^2]>; Groebner(J2);
e3a := NormalForm(NormalForm(AQ, J2)*NormalForm(VQ^2, J2), J2) eq 0;
printf "S40|E3: F4*V^2 in (I, G^2): %o [%o s]\n", e3a, Cputime();
J3 := ideal<RQ | polysQ cat [GQ^3]>; Groebner(J3);
e3b := NormalForm(NormalForm(PQ, J3)*NormalForm(NormalForm(VQ^2, J3)*VQ, J3), J3) eq 0;
printf "S40|E3: F7*V^3 in (I, G^3): %o [%o s]\n", e3b, Cputime();
assert e3a and e3b;
// ---------- modulo p ----------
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

k := GF(p);
ToK := func<x | (k!Numerator(QQ!x))/(k!Denominator(QQ!x))>;
R := PolynomialRing(k, 16); P15 := ProjectiveSpace(R);
mon := [R.(pr[1])*R.(pr[2]) : pr in pairs];
polys := [&+[ToK(r[t])*mon[t] : t in [1..136]] : r in rows];
d17q := [&+[ToK(r[t])*mon[t] : t in [1..136]] : r in D17_extra_rows];
b3l := [&+[ToK(r[t])*R.t : t in [1..16]] : r in B3_linear_rows]; ell := b3l[1];
Mono := func<ex | &*[R.i^ex[i] : i in [1..16]]>;
G := &+[ToK(Gq[i])*Mono(st_exps2[i]) : i in [1..45]]; V := &+[ToK(Vq[i])*Mono(st_exps2[i]) : i in [1..45]];
F4 := (&+[ToK(cx_A[i])*Mono(cx_exps4[i]) : i in [1..#cx_A]])/ToK(ci_NA);
F7 := (&+[ToK(cx_P[i])*Mono(cx_exps7[i]) : i in [1..#cx_P]])/ToK(ci_NP);
p32 := [ToK(c) : c in P32_coordinates]; a0 := Min([i : i in [1..16] | p32[i] ne 0]); p32 := [c/p32[a0] : c in p32];
SG := Scheme(P15, polys cat [G]);
printf "S40|V(G) on C mod %o: dimension %o, degree %o [%o s]\n", p, Dimension(SG), Degree(SG), Cputime();
PREC := 12; seen := {}; nres := 0; report := {* *}; d := 0;
while nres lt 40 and d lt 40 do
    d +:= 1; KK := GF(p^d);
    pts := [Eltseq(q) : q in RationalPoints(SG, KK)];
    new := [q : q in pts | not q in seen];
    if #new eq 0 then continue; end if;
    Rk := ChangeRing(R, KK); polysK := [Rk!f : f in polys];
    while #new gt 0 do
        pt := new[1];
        orbit := {pt}; q := pt; for i in [1..d - 1] do q := [c^p : c in q]; Include(~orbit, q); end for;
        new := [q : q in new | not q in orbit]; seen join:= orbit;
        if &and[Evaluate(z, pt) eq 0 : z in d17q] then printf "S40|  orbit of degree %o: D17\n", #orbit; continue; end if;
        if pt[a0] ne 0 and [c/pt[a0] : c in pt] eq [KK!c : c in p32] then printf "S40|  P32\n"; continue; end if;
        xs := LocalCoordinates(pt, KK, polysK, PREC);
        o := <Valuation(Evaluate(Rk!G, xs)), Valuation(Evaluate(Rk!V, xs)), Valuation(Evaluate(Rk!ell, xs)), Valuation(Evaluate(Rk!F4, xs)), Valuation(Evaluate(Rk!F7, xs))>;
        printf "S40|  orbit of degree %o: orders of G, V, ell, F4, F7: %o\n", #orbit, o;
        nres +:= #orbit; for i in [1..#orbit] do Include(~report, o); end for;
    end while;
end while;
m5 := nres eq 40 and Set(report) eq {<1, 0, 0, 2, 3>};
printf "S40|M5: %o points of G_res, all with orders <1, 0, 0, 2, 3>: %o [%o s]\n", nres, m5, Cputime();
J4 := ideal<R | polys cat [F4]>;
JE := Saturation(J4, G);
hp := HilbertPolynomial(JE);
m6 := IsEmpty(Scheme(P15, Basis(JE) cat [F7]));
printf "S40|M6: zeros of F4 outside V(G): Hilbert polynomial %o; no zero of F7 among them: %o [%o s]\n", hp, m6, Cputime();
printf "S40|all checks at p = %o: %o\n", p, m5 and m6;
printf "DONE|40_TOTAL_RAMIFICATION [%o s]\n", Cputime();
quit;
