// D180, stage 2 (route B), simple ramification. Claim over Q:
//     -3 * Delta * n * d = kappa * S^2,   Delta = 2 F4^3 ell^2 + F7^2,
// S a form of degree 9 on C, kappa a rational constant, w^2 = n/d the double
// cover X of D76. Then the quadratic resolvent of the cubic is X (up to the
// constant kappa) and the odd-order zeros of Delta are those of n*d.
// Here S is found p-adically: power series of the coordinates at the
// rational point P32 over Z/p^m (Newton iteration on 14 quadrics), series of
// Delta*n*d, its square root (unique up to sign), coordinates of S on 255
// monomials (a basis of the degree-9 forms modulo p), rational
// reconstruction. The exact verification of the identity is script 42.
// Env P (default 31), M (p-adic precision), T (series length, default 300),
// OUT. Files: exact_lists.m, cx_in.m, ci_N.m.
SetQuitOnError(true); SetColumns(0); SetSeed(41);
p := 31; s := GetEnv("P"); if #s gt 0 then p := StringToInteger(s); end if;
m := StringToInteger(GetEnv("M"));
TT := 300; s := GetEnv("T"); if #s gt 0 then TT := StringToInteger(s); end if;
load "exact_lists.m";
load "cx_in.m";
load "ci_N.m";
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
for d in [2..9] do
    cand := Sort(Setseq({s0*Rk.i : s0 in S[d - 1], i in [1..16]}));
    Append(~S, [mm : mm in cand | forall{l : l in LM | not IsDivisibleBy(mm, l)}]);
    assert #S[d] eq 30*d - 15;
end for;
exps9 := [Exponents(mm) : mm in S[9]];
printf "S41|255 standard monomials of degree 9 modulo %o [%o s]\n", p, Cputime();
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
    printf "S41|series of the coordinates to %o terms [%o s]\n", kk, Cputime();
end while;
pr2 := Prods(u, TT);
assert forall{i : i in [1..91] | IsZero(&+[rz[i][j]*pr2[j] : j in [1..136] | rz[i][j] ne 0])};
printf "S41|all 91 quadrics vanish on the series modulo p^%o, t^%o\n", m, TT;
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
F4, cache := Form(cx_A, cx_exps4, cache); F4 *:= ToQ(1/ci_NA);
F7, cache := Form(cx_P, cx_exps7, cache); F7 *:= ToQ(1/ci_NP);
pexps := [[(i eq pr[1] select 1 else 0) + (i eq pr[2] select 1 else 0) : i in [1..16]] : pr in pairs];
nn, cache := Form(rational_numerator, pexps, cache); dd, cache := Form(rational_denominator, pexps, cache);
ell := &+[ToQ(B3_linear_rows[1][i])*u[i] : i in [1..16]];
Dl := Tr(2*Tr(Tr(F4*F4, TT)*F4, TT)*Tr(ell*ell, TT) + F7*F7, TT);
Tser := Tr(-3*Tr(Dl*nn, TT)*dd, TT);
vD := Min([i : i in [0..TT - 1] | Coefficient(Dl, i) ne 0]);
vT := Min([i : i in [0..TT - 1] | Coefficient(Tser, i) ne 0]);
c0 := Coefficient(Tser, vT);
printf "S41|order at P32: Delta %o, n %o, d %o, -3*Delta*n*d %o; leading coefficient a unit: %o [%o s]\n", vD, Min([i : i in [0..TT-1] | Coefficient(nn, i) ne 0]), Min([i : i in [0..TT-1] | Coefficient(dd, i) ne 0]), vT, IsUnit(c0), Cputime();
assert vT mod 2 eq 0 and IsUnit(c0);
mons := [];
for e in exps9 do mm, cache := Mon(e, cache); Append(~mons, mm); end for;
printf "S41|255 monomials evaluated [%o s]\n", Cputime();
ncoef := TT - vT;   // S = t^(vT/2)*sv with ncoef coefficients of sv known
nall := vT div 2 + ncoef;
Bfull := Matrix(Zq, [[Coefficient(mm, i) : i in [0..nall - 1]] : mm in mons]);
E := EchelonForm(ChangeRing(Bfull, k)); assert Rank(E) eq 255;
piv := [Min([j : j in [1..nall] | E[i, j] ne 0]) : i in [1..255]];
Binv := Submatrix(Bfull, [1..255], piv)^-1;
printf "S41|coordinate matrix inverted [%o s]\n", Cputime();
Zp := pAdicRing(p, m);
out := GetEnv("OUT"); found := false;
for kappa in [1, -1, 2, -2, 3, -3, 6, -6] do
    cc := Zq!kappa*c0;
    if not IsSquare(k!cc) then continue; end if;
    s0 := Zq!ZZ!Sqrt(Zp!ZZ!cc);
    assert s0^2 eq cc;
    g := [Zq!kappa*Coefficient(Tser, vT + i) : i in [0..ncoef - 1]];
    sv := [s0]; h := (2*s0)^-1;
    for n in [1..ncoef - 1] do Append(~sv, (g[n + 1] - &+[Zq | sv[i + 1]*sv[n - i + 1] : i in [1..n - 1]])*h); end for;
    sfull := Vector(Zq, [Zq | 0 : i in [1..vT div 2]] cat sv);
    co := Vector(Zq, [sfull[j] : j in piv])*Binv;
    okp := IsZero(co*Bfull - sfull);
    rec := []; okr := true; mx := 0;
    for c in Eltseq(co) do
        f, r := RationalReconstruction(c);
        if not f then okr := false; break; end if;
        Append(~rec, r); mx := Max(mx, Ilog2(Abs(Numerator(r)) + 1) + Ilog2(Denominator(r)) + 2);
    end for;
    printf "S41|kappa = %o: sqrt in degree 9 modulo p^%o (all %o series coefficients): %o; rational reconstruction: %o", kappa, m, nall, okp, okr;
    if okr then printf ", largest height %o bits of %o available", mx, Ilog2(p^m); end if;
    printf " [%o s]\n", Cputime();
    // the identity is verified exactly afterwards (script 42), so a successful
    // reconstruction is accepted without a margin on the heights
    if okp and okr then
        found := true;
        if #out gt 0 then PrintFile(out, Sprintf("sq_kappa := %m;\nsq_exps := %m;\nsq_S := %m;\n", kappa, exps9, rec) : Overwrite := true); end if;
        printf "S41|S recognized with kappa = %o; common denominator %o bits\n", kappa, Ilog2(LCM([Denominator(r) : r in rec])) + 1;
    end if;
end for;
printf "S41|recognized: %o\n", found;
printf "DONE|41_SQRT [%o s]\n", Cputime();
quit;
