// D180, stage 4 (route B), the prime 3. Modulo 3 the cubic
// 2 Z^3 + 3 F4 Z + F7/ell is Z^3 = F7/ell, inseparable. Good reduction at 3
// in the simplest shape: a quadric B with Z = B + 3 z and
//     2 z^3 + 2 B z^2 + A1 z + A0/ell = 0,
//     A1 = (2 B^2 + F4)/3,  A0 = (2 B^3 ell + 3 F4 B ell + F7)/27
// integral. Then B = F7/(ell F4) modulo 3 (linear in B). Here: power series
// at P32 over Z/3^m (m = 3-adic valuation of N_A, N_P plus 8), B modulo 3
// from B*ell*F4 = F7, then the congruences modulo 3, 9, 27, and A1, A0
// modulo 3 on standard monomials.
// Files: exact_lists.m, cx_in.m, ci_N.m. Env OUT.
SetQuitOnError(true); SetColumns(0); SetSeed(45);
p := 3;
TT := 240;
load "exact_lists.m";
load "cx_in.m";
load "ci_N.m";
eA := Valuation(ci_NA, 3); eP := Valuation(ci_NP, 3); m := Max(eA, eP) + 8;
QQ := Rationals(); ZZ := Integers(); k := GF(p);
Zq := Integers(p^m); PZ<t> := PolynomialRing(Zq);
ToQ := func<x | Zq!Numerator(QQ!x)*(Zq!Denominator(QQ!x))^-1>;
ToK := func<x | (k!Numerator(QQ!x))/(k!Denominator(QQ!x))>;
Tr := func<f, n | f mod t^n>;
// ---- standard monomials of degree 9 modulo p ----
Rk := PolynomialRing(k, 16, "grevlex");
monk := [Rk.(pr[1])*Rk.(pr[2]) : pr in pairs];
Ik := ideal<Rk | [&+[ToK(r[j])*monk[j] : j in [1..136]] : r in rows]>; Groebner(Ik);
LM := [LeadingMonomial(g) : g in GroebnerBasis(Ik)];
S := [[Rk.i : i in [1..16]]];
for d in [2..7] do
    cand := Sort(Setseq({s0*Rk.i : s0 in S[d - 1], i in [1..16]}));
    Append(~S, [mm : mm in cand | forall{l : l in LM | not IsDivisibleBy(mm, l)}]);
    assert #S[d] eq 30*d - 15;
end for;
exps2 := [Exponents(mm) : mm in S[2]]; exps4 := [Exponents(mm) : mm in S[4]]; exps7 := [Exponents(mm) : mm in S[7]];
// ---- series of the coordinates at P32 ----
x0 := [QQ!c : c in P32_coordinates];
a0 := Min([i : i in [1..16] | Valuation(x0[i], p) eq Min([Valuation(c, p) : c in x0])]);
x0 := [c/x0[a0] : c in x0]; vars := [i : i in [1..16] | i ne a0];
polysk := [&+[ToK(r[j])*monk[j] : j in [1..136]] : r in rows];
ptk := [ToK(c) : c in x0];
Jk := Matrix(k, [[Evaluate(Derivative(z, j), ptk) : j in vars] : z in polysk]);
assert Rank(Jk) eq 14;
inds := []; rowlist := [];
for i in [1..91] do
    trial := rowlist cat [Eltseq(Jk[i])];
    if Rank(Matrix(k, trial)) gt #rowlist then rowlist := trial; Append(~inds, i); end if;
    if #inds eq 14 then break; end if;
end for;
par := 0;
for cnd in vars do
    deps := [j : j in vars | j ne cnd];
    if Determinant(Matrix(k, [[Evaluate(Derivative(polysk[i], j), ptk) : j in deps] : i in inds])) ne 0 then par := cnd; break; end if;
end for;
assert par ne 0;
rz := [[ToQ(c) : c in Eltseq(rows[i])] : i in [1..91]];
u := [PZ | ToQ(c) : c in x0]; u[par] +:= t;
function Prods(u, n) return [Tr(u[pr[1]]*u[pr[2]], n) : pr in pairs]; end function;
function JacMat(u)
    Jm := ZeroMatrix(PZ, 14, 14);
    for a in [1..14] do i := inds[a];
        for j in [1..136] do c := rz[i][j]; if c eq 0 then continue; end if;
            x := pairs[j][1]; y := pairs[j][2];
            ix := Index(deps, x); iy := Index(deps, y);
            if ix ne 0 then Jm[a, ix] +:= c*u[y]; end if;
            if iy ne 0 then Jm[a, iy] +:= c*u[x]; end if;
        end for;
    end for;
    return Jm;
end function;
Jinv := ChangeRing(Matrix(Zq, 14, 14, [Coefficient(c, 0) : c in Eltseq(JacMat(u))])^-1, PZ);
kk := 1; I14 := IdentityMatrix(PZ, 14);
while kk lt TT do
    k2 := Min(2*kk, TT);
    pr2 := Prods(u, k2);
    Fv := Matrix(PZ, 14, 1, [&+[rz[i][j]*pr2[j] : j in [1..136] | rz[i][j] ne 0] : i in inds]);
    dl := Jinv*Fv;
    for b in [1..14] do u[deps[b]] := Tr(u[deps[b]] - dl[b, 1], k2); end for;
    if k2 lt TT then
        Jm := JacMat(u);
        E := 2*I14 - Matrix(PZ, 14, 14, [Tr(c, k2) : c in Eltseq(Jm*Jinv)]);
        Jinv := Matrix(PZ, 14, 14, [Tr(c, k2) : c in Eltseq(Jinv*E)]);
    end if;
    kk := k2;
    printf "S45|series of the coordinates to %o terms [%o s]\n", kk, Cputime();
end while;
pr2 := Prods(u, TT);
assert forall{i : i in [1..91] | IsZero(&+[rz[i][j]*pr2[j] : j in [1..136] | rz[i][j] ne 0])};
printf "S45|all 91 quadrics vanish on the series modulo p^%o, t^%o\n", m, TT;
// ---- monomials on the series ----
cache := AssociativeArray();
function Mon(ex, cache)
    if IsDefined(cache, ex) then return cache[ex], cache; end if;
    i := Max([j : j in [1..16] | ex[j] gt 0]);
    if &+ex eq 1 then r := u[i];
    else e2 := ex; e2[i] -:= 1; r0, cache := Mon(e2, cache); r := Tr(r0*u[i], TT); end if;
    cache[ex] := r; return r, cache;
end function;
function Form(co, exps, cache)
    r := PZ!0;
    for i in [1..#co] do mm, cache := Mon(exps[i], cache); r +:= ToQ(co[i])*mm; end for;
    return r, cache;
end function;
F4, cache := Form(cx_A, cx_exps4, cache);
F7, cache := Form(cx_P, cx_exps7, cache);
assert forall{i : i in [0..TT - 1] | Valuation(ZZ!Coefficient(F4, i), 3) ge eA} and forall{i : i in [0..TT - 1] | Valuation(ZZ!Coefficient(F7, i), 3) ge eP};
uA := Zq!(ci_NA div 3^eA); uP := Zq!(ci_NP div 3^eP);
Z81 := Integers(81); P81<tt> := PolynomialRing(Z81);
Red := func<f, e, un | P81![Z81!((ZZ!Coefficient(f, i)) div 3^e) : i in [0..TT - 1]]*(Z81!ZZ!un)^-1>;
F4 := Red(F4, eA, uA); F7 := Red(F7, eP, uP);
ell := P81![Z81!ZZ!c : c in Coefficients(&+[ToQ(B3_linear_rows[1][i])*u[i] : i in [1..16]])];
Tr81 := func<f | f mod tt^TT>;
printf "S45|3-adic valuations of N_A, N_P: %o, %o; F4, F7, ell as series modulo 81 [%o s]\n", eA, eP, Cputime();
function MonS(ex)
    mm := PZ!1; for i in [1..16] do for j in [1..ex[i]] do mm := Tr(mm*u[i], TT); end for; end for;
    return P81![Z81!ZZ!c : c in Coefficients(mm)];
end function;
q2 := [MonS(e) : e in exps2];
F3 := GF(3);
V := func<f, n | [F3!ZZ!Coefficient(f, i) : i in [0..n - 1]]>;
NN := TT - 5;
M1 := Matrix(F3, [V(Tr81(Tr81(q*ell)*F4), NN) : q in q2]);
ok, sol := IsConsistent(M1, Vector(F3, V(F7, NN)));
printf "S45|B*ell*F4 = F7 modulo 3 has a solution B in L_2: %o; solution space dimension %o\n", ok, ok select Dimension(Kernel(M1)) else -1;
if ok then
    B0 := &+[(Z81!ZZ!sol[j])*q2[j] : j in [1..45]];
    c1 := Tr81(B0*B0) - F4;
    printf "S45|B^2 = F4 modulo 3: %o\n", forall{i : i in [0..NN - 1] | ZZ!Coefficient(c1, i) mod 3 eq 0};
    c2 := Tr81(2*B0*B0) + F4;
    cc := Tr81(2*Tr81(Tr81(B0*B0)*B0)*ell + 3*Tr81(Tr81(F4*B0)*ell) + F7);
    v2 := Min([Valuation(ZZ!Coefficient(c2, i), 3) : i in [0..NN - 1]]);
    v0 := Min([Valuation(ZZ!Coefficient(cc, i), 3) : i in [0..NN - 1]]);
    printf "S45|3-adic valuation of 2B^2 + F4: %o (need >= 1); of 2B^3 ell + 3 F4 B ell + F7: %o (need >= 3)\n", v2, v0;
    out := GetEnv("OUT");
    if v2 ge 1 and v0 ge 3 then
        q4 := [MonS(e) : e in exps4]; q7 := [MonS(e) : e in exps7];
        A1 := [F3!((ZZ!Coefficient(c2, i)) div 3) : i in [0..NN - 1]]; A0 := [F3!((ZZ!Coefficient(cc, i)) div 27) : i in [0..NN - 1]];
        k1, s1 := IsConsistent(Matrix(F3, [V(q, NN) : q in q4]), Vector(F3, A1));
        k0, s0 := IsConsistent(Matrix(F3, [V(q, NN) : q in q7]), Vector(F3, A0));
        printf "S45|A1 in L_4 modulo 3: %o; A0 in L_7 modulo 3: %o\n", k1, k0;
        if k1 and k0 and #out gt 0 then PrintFile(out, Sprintf("t3_exps2 := %m;\nt3_exps4 := %m;\nt3_exps7 := %m;\nt3_B := %m;\nt3_A1 := %m;\nt3_A0 := %m;\n", exps2, exps4, exps7, [ZZ!c : c in Eltseq(sol)], [ZZ!c : c in Eltseq(s1)], [ZZ!c : c in Eltseq(s0)]) : Overwrite := true); end if;
    end if;
end if;
printf "DONE|45_PRIME_3 [%o s]\n", Cputime();
quit;
