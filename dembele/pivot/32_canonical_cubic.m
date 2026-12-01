// D178: the cubic of Y over C in a gauge with no high-order condition at P32,
// and recognition of its coefficients as forms on C with rational coefficients.
// Input: the X-level lift of script 15 (lx_in.m): h' = c'*u/q with
// div(h') = Dplus - Dminus + 3*E' - 3*D0 (D0 = pullback of a quadric section,
// E' of degree 120 depending on 79 auxiliary points), f with
// h'*tau(h') = (c'*f)^3, r in L(2*D0 - E'), T0 = L(2*D0 - R''),
// div(r) = E' + R'' - 2*D0.
// Gauge: R0 = pi^*(D17 + 3*P32) (degree 40 = genus of X). E40 = the effective
// divisor in the class E' - D0 + R0. With G a rational quadric through
// D17 + 3*P32, Z = pi^*(div(G) - D17 - 3*P32):
//   t40 spans {t in T0 : t vanishes on Z}, phi = t40/r, div(phi) = E40 - E' + Z,
//   h40 = h'*phi^3/G^3, div(h40) = Dplus - Dminus + 3*E40 - 3*R0,
//   a40 = c'*f*N(phi)/G^2, h40*tau(h40) = a40^3.
// Cubic of Y over C: Yv^3 - 3*A4*Yv - P7/ell = 0, weight(Yv) = 2, where
//   A4 = a40*G^2 = c'*f*N(t40)/N(r)          (quartic form on C),
//   P7 = Tr(h'*phi^3)*ell                    (septic form on C; ell = the
//        linear form through B3, where Tr(h40) has simple poles).
// t40 is defined up to a scalar mu: (A4, P7) -> (mu^2*A4, mu^3*P7). Canonical:
// A4/a1, P7/p1 (a1, p1 fixed coordinates) and j = p1^2/a1^3.
// Files: state_in.m, cubic_in.m, exact_lists.m, padic_points.m, padic_lib.m,
// padic_vals.m, lx_in.m. Env: PREC, OUT.
SetQuitOnError(true); SetColumns(0); SetSeed(32);
started := Cputime();
N := StringToInteger(GetEnv("PREC")); OUT := GetEnv("OUT");
NPAIR := 256;
load "state_in.m";
load "cubic_in.m";
load "exact_lists.m";
load "padic_points.m";
load "lx_in.m";
assert lx_N eq N and lx_p eq p;
QQ := Rationals();

// ---- exact part: quadrics on C through D17 + 3*P32, in the basis st_exps2 ----
function ExpOfPair(pr) e := [0 : i in [1..16]]; e[pr[1]] +:= 1; e[pr[2]] +:= 1; return e; end function;
pexps := [ExpOfPair(pr) : pr in pairs];
pos := [Index(pexps, e) : e in st_exps2]; assert not 0 in pos and #pos eq 45;
cpos := [i : i in [1..136] | not i in pos];
R91 := Matrix(QQ, rows); Rci := Submatrix(R91, [1..91], cpos)^-1;
function RedQ(v)      // quadric (136 coefficients) -> coordinates on st_exps2 modulo the ideal
    v := Vector(QQ, v);
    w := v - Vector(QQ, [v[i] : i in cpos])*Rci*R91;
    assert &and[w[i] eq 0 : i in cpos];
    return [w[i] : i in pos];
end function;
D17q := Matrix(QQ, [RedQ(r) : r in D17_extra_rows]); assert Rank(D17q) eq 28;
x0 := [QQ!c : c in P32_coordinates];
anchor := Min([i : i in [1..16] | Integers()!Numerator(x0[i]) mod p ne 0]);
x0 := [c/x0[anchor] : c in x0];
vars := [i : i in [1..16] | i ne anchor];
LQ := [ZeroMatrix(QQ, 91, 16) : j in [1..16]];
for t in [1..#pairs] do
    a := pairs[t][1]; c := pairs[t][2];
    for i in [1..91] do LQ[a][i, c] +:= rows[i][t]; LQ[c][i, a] +:= rows[i][t]; end for;
end for;
x0c := Matrix(QQ, 16, 1, x0);
assert IsZero(R91*Matrix(QQ, 136, 1, [x0[pr[1]]*x0[pr[2]] : pr in pairs]));
JQ := HorizontalJoin([LQ[j]*x0c : j in vars]);                  // 91 x 15
kerJ := KernelMatrix(Transpose(JQ)); assert Nrows(kerJ) eq 1;
x1 := [QQ!0 : i in [1..16]]; for j in [1..15] do x1[vars[j]] := kerJ[1, j]; end for;
rhs := -R91*Matrix(QQ, 136, 1, [x1[pr[1]]*x1[pr[2]] : pr in pairs]);
sol := Solution(Transpose(JQ), Transpose(rhs));
x2 := [QQ!0 : i in [1..16]]; for j in [1..15] do x2[vars[j]] := sol[1, j]; end for;
PQ<tq> := PolynomialRing(QQ);
xs := [x0[j] + x1[j]*tq + x2[j]*tq^2 : j in [1..16]];
assert &and[&and[Coefficient(f, k) eq 0 : k in [0..2]] where f is &+[rows[i][t]*xs[pairs[t][1]]*xs[pairs[t][2]] : t in [1..136]] : i in [1..91]];
cond3 := Matrix(QQ, [[Coefficient(m, k) : k in [0..2]] where m is &*[xs[t]^e[t] : t in [1..16] | e[t] ne 0] : e in st_exps2]);
Aq := KernelMatrix(D17q*cond3)*D17q; assert Nrows(Aq) eq 25;
Aq := LLL(Saturation(Matrix(Integers(), [[c*d : c in Eltseq(Aq[i])] where d is LCM([Denominator(c) : c in Eltseq(Aq[i])]) : i in [1..25]])));
Gq := Eltseq(Aq[1]);
printf "S32|quadrics through D17 + 3*P32: 25; largest coefficient of the reduced basis %o bits; G has %o bits [%o s]\n", Ilog2(Max([Abs(c) : c in Eltseq(Aq)])) + 1, Ilog2(Max([Abs(c) : c in Gq])) + 1, Cputime(started);

// ---- evaluation points (the same as in script 15) ----
plist := [[DecE(c) : c in x] : x in st_points]; nn := #plist;
orbs := []; used := {Integers()|};
for i in [1..nn] do
    if i in used then continue; end if;
    o := {i, st_frob[i], st_tau[i], st_frob[st_tau[i]]};
    used join:= o;
    if #o eq 4 then Append(~orbs, [i, st_tau[i]]); end if;
end for;
lifted := [* *]; oi := 0;
while #lifted lt 2*NPAIR do
    oi +:= 1; o := orbs[oi];
    ok1, xa, wa := LiftPoint(plist[o[1]]);
    if not ok1 then continue; end if;
    ok2, xb, wb := LiftPoint(plist[o[2]]);
    if not ok2 then continue; end if;
    assert xa eq xb and wa eq -wb;
    Append(~lifted, <xa, wa>); Append(~lifted, <xb, wb>);
end while;
h := #lifted; etau := &cat[[2*j, 2*j-1] : j in [1..NPAIR]];
printf "S32|N = %o; %o evaluation points lifted [%o s]\n", N, h, Cputime(started);
oddMN := Transpose(Matrix(ZN, lx_odd));
load "padic_vals.m";
c1 := []; c2 := []; c4 := [];
for z in lifted do
    v1, v2, v3, v4 := Vals(z[1], z[2], 4);
    Append(~c1, v1); Append(~c2, v2); Append(~c4, v4);
end for;
G1 := RealMatrix(c1); G2 := RealMatrix(c2); G4 := RealMatrix(c4);
delete c1, c2, c4;
X1 := RealMatrix([z[1] : z in lifted]);                          // 16 x 2h
E2 := RowSubmatrix(G1, 1, 45);
assert Rank(Red(G1)) eq 81 and Rank(Red(G2)) eq 201;
printf "S32|section values at the evaluation points [%o s]\n", Cputime(started);
function QVec(v) return Vector(ZN, [Q2Z(c) : c in v]); end function;

// ---- t40 ----
Av := Matrix(ZN, [[Q2Z(c) : c in Eltseq(Aq[i])] : i in [1..25]])*E2;
Gv := QVec(Gq)*E2;
T0v := Matrix(ZN, lx_T0)*G2;
B := ScaleRows(G2, Gv);
eqs := Transpose(KerN(Transpose(B)));
printf "S32|G*L(2*D0): rank %o mod p; %o equations [%o s]\n", Rank(Red(B)), Ncols(eqs), Cputime(started);
cons := ZeroMatrix(ZN, 81, 0); d := 81;
for trial in [1..6] do
    cons := HorizontalJoin(cons, ScaleRows(T0v, RandSec(Av))*eqs);
    d := 81 - Rank(Red(cons));
    printf "S32|  multiplier %o: dimension of {t in T0 : t vanishes on Z} mod p: %o\n", trial, d;
    if d le 1 and trial ge 2 then break; end if;
end for;
if d ne 1 then print "S32|dimension is not 1: STOP"; quit; end if;
K40 := KerN(cons); assert Nrows(K40) eq 1;
t40 := (K40*T0v)[1];
printf "S32|t40 exists and is unique mod p^%o: h^0(E' - D0 + R0) = 1 [%o s]\n", N, Cputime(started);

// ---- A4 and P7 at the evaluation points ----
cN := ZN!lx_c;
function Tau(v) return DeckN(Matrix(v), etau)[1]; end function;
rv := Vector(ZN, lx_r)*G2; fv := Vector(ZN, lx_f)*G2; qv := Vector(ZN, lx_q)*G1; uv := Vector(ZN, lx_u)*G4;
assert IsUnitVec(rv);
tt := Tau(t40); rt := Tau(rv); qt := Tau(qv); ut := Tau(uv);
Nr := MulVec(rv, rt); Nt := MulVec(t40, tt); Nq := MulVec(qv, qt);
assert Tau(fv) eq fv;
A4v := cN*MulVec(MulVec(fv, Nt), InvVec(Nr));
assert Tau(A4v) eq A4v;
function Cube(v) return MulVec(v, MulVec(v, v)); end function;
ellv := QVec(branch_parameter_linear_form)*X1;
badq := [j : j in [1..h] | (ZZ!Nq[j]) mod p eq 0 and (ZZ!Nq[h+j]) mod p eq 0];
printf "S32|evaluation points where N(q) is not a unit: %o\n", #badq;
num := MulVec(MulVec(uv, qt), MulVec(Cube(t40), Cube(rt))) + MulVec(MulVec(ut, qv), MulVec(Cube(tt), Cube(rv)));
if #badq eq 0 then
    P7v := cN*MulVec(MulVec(num, InvVec(MulVec(Cube(Nr), Nq))), ellv);
    assert Tau(P7v) eq P7v;
end if;
// identity h40*tau(h40) = a40^3 at the evaluation points
lhs := cN^2*MulVec(MulVec(uv, ut), MulVec(Cube(Nt), 1*Nr));     // u*tau(u)*N(t)^3 * N(r)   (times c'^2)
rhsv := MulVec(Cube(cN*MulVec(fv, Nt)), MulVec(Nq, Nr));        // (c'*f*N(t))^3 * N(q) * N(r)
assert lhs eq rhsv;
printf "S32|h40*tau(h40) = a40^3 at all evaluation points [%o s]\n", Cputime(started);

// ---- monomial bases of the forms of degree 3..7 on C (chosen mod p) ----
X1p := Red(X1);
function Grow(Ep, exps, dim)
    cur := ZeroMatrix(Fp, 0, Ncols(Ep)); cexps := [];
    for j in [1..16] do
        both := VerticalJoin(cur, ScaleRows(Ep, X1p[j]));
        ee := cexps cat [[e[i] + (i eq j select 1 else 0) : i in [1..16]] : e in exps];
        // identical monomials reached twice are dependent rows and are dropped
        ii := IndRows(both);
        cur := Rows_(both, ii); cexps := [ee[i] : i in ii];
        if #cexps eq dim then break; end if;
    end for;
    assert #cexps eq dim;
    return cur, cexps;
end function;
Ep := Red(E2); exps := st_exps2; allexps := [* 0, st_exps2 *];
for dg in [3..7] do
    Ep, exps := Grow(Ep, exps, 15*(2*dg - 1));
    Append(~allexps, exps);
end for;
exps4 := allexps[4]; exps7 := allexps[7];
printf "S32|monomial bases: %o quartics, %o septics [%o s]\n", #exps4, #exps7, Cputime(started);
E4N := RealMatrix([Mons(z[1], exps4) : z in lifted]);
co4 := SolN(E4N, Matrix(A4v))[1];
printf "S32|A4 is a quartic form on C (all %o conditions hold mod p^%o) [%o s]\n", 2*h - 105, N, Cputime(started);
if #badq eq 0 then
    E7N := RealMatrix([Mons(z[1], exps7) : z in lifted]);
    co7 := SolN(E7N, Matrix(P7v))[1];
    printf "S32|P7 is a septic form on C (all %o conditions hold mod p^%o) [%o s]\n", 2*h - 195, N, Cputime(started);
else
    co7 := Vector(ZN, [0 : i in [1..195]]);
end if;

// ---- recognition ----
M := p^N; bitsM := Log(2, M); rnd := Round(bitsM/2);
function Rat2(v)
    L := LLL(Matrix(ZZ, [[M, 0], [ZZ!v, 1]]));
    nu := L[1, 1]; de := L[1, 2];
    if de lt 0 then nu := -nu; de := -de; end if;
    return nu, de, Max(Ilog2(Abs(nu) + 1), Ilog2(Abs(de) + 1));
end function;
function Pivot(co) return Min([i : i in [1..Ncols(co)] | (ZZ!co[i]) mod p ne 0]); end function;
procedure Report(name, vals, ~rats, ~allok)
    bits := []; rats := []; allok := true;
    for v in vals do
        nu, de, b := Rat2(v);
        Append(~bits, b); Append(~rats, de eq 0 select QQ!0 else nu/de);
        if b ge 0.9*rnd then allok := false; end if;
    end for;
    sb := Sort(bits);
    printf "S32|%o: %o numbers; bits min %o, median %o, max %o (random: %o); below 0.9*random: %o\n", name, #vals, sb[1], sb[(#sb + 1) div 2], sb[#sb], rnd, #[b : b in bits | b lt 0.9*rnd];
    if allok and #vals gt 1 then
        printf "S32|%o: all recognized; common denominator %o bits\n", name, Ilog2(LCM([Denominator(q) : q in rats])) + 1;
    end if;
end procedure;
i4 := Pivot(co4); a1 := co4[i4];
PrintFile(OUT, Sprintf("cc_p := %o;\ncc_N := %o;\ncc_G := %o;\ncc_exps4 := %o;\ncc_exps7 := %o;", p, N, Gq, exps4, exps7) : Overwrite := true);
PrintFile(OUT, Sprintf("cc_co4 := %o;\ncc_co7 := %o;", [ZZ!c : c in Eltseq(co4)], [ZZ!c : c in Eltseq(co7)]));
r4 := []; ok4 := false;
Report("A4/a1", [co4[i]*a1^-1 : i in [1..105]], ~r4, ~ok4);
PrintFile(OUT, Sprintf("cc_i4 := %o;\ncc_ok4 := %o;\ncc_A4 := %o;", i4, ok4, r4));
if #badq eq 0 then
    i7 := Pivot(co7); p1 := co7[i7];
    r7 := []; ok7 := false;
    Report("P7/p1", [co7[i]*p1^-1 : i in [1..195]], ~r7, ~ok7);
    rj := []; okj := false;
    Report("j = p1^2/a1^3", [p1^2*a1^-3], ~rj, ~okj);
    PrintFile(OUT, Sprintf("cc_i7 := %o;\ncc_ok7 := %o;\ncc_P7 := %o;\ncc_okj := %o;\ncc_j := %o;", i7, ok7, r7, okj, rj[1]));
end if;
printf "DONE|32_CANONICAL_CUBIC [%o s]\n", Cputime(started);
quit;
