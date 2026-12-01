// D180, stage 1: the Gaussian cubics W_ab of C, exactly, without the
// integer nullspace of script 38.
// Computation: modulo NP primes near 2^30, W_ab is the solution of
// W_ab*theta_ref = W_ref*theta_ab in Omega'_5 (script 38); Chinese remainder
// and rational reconstruction.
// Exact verification (independent of how the W_ab were found):
//   (1) W_ab = -W_ba;
//   (2) x_e W_ab - x_b W_ae + x_a W_be = 0 in L_4 for all a, b, e. Then
//       W_ab = x_a v_b - x_b v_a for a vector v of rational functions;
//   (3) sum_i (dq/dx_i) W_ib = 0 in L_4 for the 91 quadrics q and all b.
//       Then v is tangent to the cone, so (W_ab(P)) is the Pluecker vector
//       of the tangent line at P times a function f; f*W^true integral for
//       all a, b and the true Gaussian cubics without common zero force f
//       constant.
// Then I_W = index of the span of the W_ab in L_3 (or of W*L_1 in L_4).
// Files: ring_in.m, exact_lists.m. Env NP (default 40), OUT.
SetQuitOnError(true); SetColumns(0); SetSeed(383);
load "exact_lists.m";
load "ring_in.m";
QQ := Rationals(); ZZ := Integers(); X := ir_X; n3 := 75; n4 := 105;
NP := 40; s := GetEnv("NP"); if #s gt 0 then NP := StringToInteger(s); end if;
function Prim(v) d := LCM([Denominator(QQ!c) : c in v]); w := [ZZ!(d*QQ!c) : c in v]; g := GCD(w); return [c div g : c in w]; end function;
quad := [Prim(Eltseq(r)) : r in rows];
function DQ(q, i)
    l := [ZZ | 0 : j in [1..16]];
    for t in [1..136] do
        if q[t] ne 0 then a := pairs[t][1]; b := pairs[t][2];
            if a eq i then l[b] +:= q[t]; end if;
            if b eq i then l[a] +:= q[t]; end if;
        end if;
    end for;
    return l;
end function;
MQ := [[&+[l[j]*X[3][j] : j in [1..16] | l[j] ne 0] + ZeroMatrix(ZZ, n3, n4) where l is DQ(q, i) : i in [1..16]] : q in quad];
Rel := VerticalJoin([HorizontalJoin(MQ[t]) : t in [1..91]]);
printf "S38c|Rel built [%o s]\n", Cputime();
ra := 15; rb := 16;
pairsW := [<a, b> : b in [a + 1..16], a in [1..16]];
res := [];  // per prime: 120 vectors of length 75
primes := []; pp := 2^30; piv := 0;
while #primes lt NP do
    pp := PreviousPrime(pp); Fp := GF(pp);
    Relp := ChangeRing(Rel, Fp);
    if Rank(Relp) ne 1380 then continue; end if;
    Ktp := Transpose(KernelMatrix(Transpose(Relp))); assert Ncols(Ktp) eq 300;
    Xp := [ChangeRing(X[3][i], Fp) : i in [1..16]];
    function TKp(a, b)
        v := ZeroMatrix(Fp, n3, 16*n4);
        InsertBlock(~v, Xp[b], 1, (a - 1)*n4 + 1);
        InsertBlock(~v, -Xp[a], 1, (b - 1)*n4 + 1);
        return v*Ktp;
    end function;
    Aref := TKp(ra, rb); cur := []; wref := 0; ok := true;
    for pr in pairsW do
        if pr eq <ra, rb> then Append(~cur, 0); continue; end if;
        Kk := KernelMatrix(VerticalJoin(Aref, -TKp(pr[1], pr[2])));
        if Nrows(Kk) ne 1 then ok := false; break; end if;
        wab := Vector(Fp, [Kk[1][i] : i in [1..n3]]); wr := Vector(Fp, [Kk[1][n3 + i] : i in [1..n3]]);
        if piv eq 0 then piv := Min([i : i in [1..n3] | wr[i] ne 0]); end if;
        if wr[piv] eq 0 then ok := false; break; end if;
        sc := 1/wr[piv]; wab := sc*wab; wr := sc*wr;
        if wref cmpeq 0 then wref := wr; elif wr ne wref then ok := false; break; end if;
        Append(~cur, wab);
    end for;
    if not ok then printf "S38c|prime %o skipped\n", pp; continue; end if;
    cur[Index(pairsW, <ra, rb>)] := wref;
    Append(~res, [[ZZ!c : c in Eltseq(v)] : v in cur]); Append(~primes, pp);
    if #primes mod 5 eq 0 then printf "S38c|%o primes done [%o s]\n", #primes, Cputime(); end if;
end while;
Mod := &*primes;
Wq := []; mx := 0; good := true;
for t in [1..#pairsW] do
    v := [];
    for i in [1..n3] do
        c := CRT([res[j][t][i] : j in [1..#primes]], primes);
        f, r := RationalReconstruction(Integers(Mod)!c);
        if not f then good := false; r := 0; end if;
        Append(~v, r); mx := Max(mx, Ilog2(Abs(Numerator(r)) + 1) + Ilog2(Denominator(r)) + 1);
    end for;
    Append(~Wq, v);
end for;
printf "S38c|rational reconstruction: %o; largest height %o bits of %o available\n", good, mx, Ilog2(Mod);
assert good and 2*mx + 20 lt Ilog2(Mod);
den := LCM([Denominator(c) : c in v, v in Wq]);
Wz := [[ZZ!(den*c) : c in v] : v in Wq]; g := GCD([c : c in v, v in Wz]); Wz := [[c div g : c in v] : v in Wz];
W := AssociativeArray();
for t in [1..#pairsW] do a := pairsW[t][1]; b := pairsW[t][2]; W[<a, b>] := Vector(ZZ, Wz[t]); W[<b, a>] := -W[<a, b>]; end for;
for a in [1..16] do W[<a, a>] := Vector(ZZ, [0 : i in [1..n3]]); end for;
printf "S38c|120 cubics, primitive as a family, coordinates at most %o bits [%o s]\n", Max([Ilog2(Abs(c) + 1) : c in v, v in Wz]), Cputime();
// exact verification
c2 := 0;
for a in [1..16] do for b in [a + 1..16] do for e in [b + 1..16] do
    assert IsZero(W[<a, b>]*X[3][e] - W[<a, e>]*X[3][b] + W[<b, e>]*X[3][a]); c2 +:= 1;
end for; end for; end for;
printf "S38c|(2) x_e W_ab - x_b W_ae + x_a W_be = 0 in L_4: %o triples [%o s]\n", c2, Cputime();
c3 := 0;
for t in [1..91] do for b in [1..16] do
    assert IsZero(&+[W[<i, b>]*MQ[t][i] : i in [1..16]]); c3 +:= 1;
end for; end for;
printf "S38c|(3) sum_i (dq/dx_i) W_ib = 0 in L_4: %o identities [%o s]\n", c3, Cputime();
out := GetEnv("OUT");
if #out gt 0 then PrintFile(out, Sprintf("gw_W := %m;\n", [[Eltseq(W[<a, b>]) : b in [1..16]] : a in [1..16]]) : Overwrite := true); end if;
G3 := Matrix(ZZ, Wz);
r3 := Rank(ChangeRing(G3, GF(1000003)));
printf "S38c|span of the W_ab in L_3: rank %o of %o\n", r3, n3;
function Rep(N)
    N := Abs(N); f := [];
    for q in PrimesUpTo(10^6) do v := Valuation(N, q); if v gt 0 then Append(~f, <q, v>); N div:= q^v; end if; end for;
    return f, N;
end function;
if r3 eq n3 then
    H := HermiteForm(G3); IW := Abs(Determinant(Submatrix(H, 1, 1, n3, n3)));
    f, c := Rep(IW); printf "S38c|index I_W of the span of the W_ab in L_3: %o, cofactor %o\n", f, c;
end if;
G4 := VerticalJoin([G3*X[3][i] : i in [1..16]]);
r4 := Rank(ChangeRing(G4, GF(1000003)));
printf "S38c|W*L_1 in L_4: rank %o of %o\n", r4, n4;
if r4 eq n4 then
    H := HermiteForm(G4); IW4 := Abs(Determinant(Submatrix(H, 1, 1, n4, n4)));
    f, c := Rep(IW4); printf "S38c|index of W*L_1 in L_4: %o, cofactor %o\n", f, c;
end if;
printf "DONE|38c [%o s]\n", Cputime();
quit;
