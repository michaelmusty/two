// D180: the integral coordinate ring of C in small integers, and the cubic
// of Y in it. L_d = image of Z[x]_d in Q[x]_d / I_d.
//   L_2 = Z^136 / sat(91 quadrics): coordinates = an LLL-reduced basis of the
//         integer nullspace of the quadrics.
//   L_(d+1) = (L_1 tensor L_d) / sat(relations), where the relations are
//         x_i (x_j c) = x_j (x_i c), c in a basis of L_(d-1). Over Q these
//         span the kernel of multiplication because the ideal is generated
//         by quadrics (checked here through the dimensions 30d - 15).
//         Coordinates = LLL-reduced basis of the integer nullspace.
// Output: multiplication matrices X[d][i] : L_d -> L_(d+1) (integers), the
// coordinates of A and P of D178, N_A, N_P, F4 = A/N_A, F7 = P/N_P, and the
// constant jj*N_P^2/N_A^3.
// Files: exact_lists.m, cx_in.m. Env: DMAX (default 7), OUT.
SetQuitOnError(true); SetColumns(0); SetSeed(37);
load "exact_lists.m";
load "cx_in.m";
QQ := Rationals(); ZZ := Integers();
DMAX := 7; s := GetEnv("DMAX"); if #s gt 0 then DMAX := StringToInteger(s); end if;
Bt := func<M | Max([Ilog2(Abs(c) + 1) : c in Eltseq(M)])>;
function Prim(v) d := LCM([Denominator(QQ!c) : c in v]); w := [ZZ!(d*QQ!c) : c in v]; g := GCD(w); return [c div g : c in w]; end function;
R2 := Matrix(ZZ, [Prim(Eltseq(r)) : r in rows]);
N2 := LLL(KernelMatrix(Transpose(R2)));
assert Nrows(N2) eq 45 and ElementaryDivisors(N2) eq [1 : i in [1..45]];
printf "S37|L_2: coordinates of the 136 monomials at most %o bits [%o s]\n", Bt(N2), Cputime();
pidx := AssociativeArray(); for t in [1..136] do pidx[<pairs[t][1], pairs[t][2]>] := t; pidx[<pairs[t][2], pairs[t][1]>] := t; end for;
N2t := Transpose(N2);
X := [* [Matrix(ZZ, [Eltseq(N2t[pidx[<i, j>]]) : j in [1..16]]) : i in [1..16]] *];
dims := [16, 45];
for d in [2..DMAX - 1] do
    nd := dims[d]; nm := dims[d - 1]; ncol := 16*nd;
    rel := [];
    for i in [1..16] do for j in [i + 1..16] do
        for c in [1..nm] do
            v := [ZZ | 0 : k in [1..ncol]];
            a := X[d - 1][j][c]; b := X[d - 1][i][c];
            for k in [1..nd] do v[(i - 1)*nd + k] +:= a[k]; v[(j - 1)*nd + k] -:= b[k]; end for;
            Append(~rel, v);
        end for;
    end for; end for;
    Rel := Matrix(ZZ, rel); delete rel; nrel := Nrows(Rel);
    // a full-rank subset of the relations is enough: the nullspace over Q is
    // the same, and the integer nullspace is saturated
    Fq := GF(1000003); rk := Rank(ChangeRing(Rel, Fq)); cnt := Ceiling(1.1*rk);
    repeat
        idx := Sort(Setseq(RandomSubset({1..nrel}, Min(cnt, nrel)))); Sub := Matrix(ZZ, [Eltseq(Rel[k]) : k in idx]); cnt +:= 50;
    until Rank(ChangeRing(Sub, Fq)) eq rk;
    N := KernelMatrix(Transpose(Sub));
    assert IsZero(Rel*Transpose(N));
    assert Nrows(N) eq 30*(d + 1) - 15 and ncol - rk eq Nrows(N);
    N := LLL(N);
    Append(~dims, Nrows(N));
    Nt := Transpose(N);
    Append(~X, [Matrix(ZZ, [Eltseq(Nt[(i - 1)*nd + k]) : k in [1..nd]]) : i in [1..16]]);
    printf "S37|L_%o: rank %o, %o relations of rank %o, multiplication matrices at most %o bits [%o s]\n", d + 1, Nrows(N), nrel, rk, Bt(N), Cputime();
    delete Rel, Sub, N, Nt;
end for;
function MonoVec(ex)
    vars := &cat[[i : k in [1..ex[i]]] : i in [1..16]];
    if #vars eq 1 then return Vector(ZZ, [i eq vars[1] select 1 else 0 : i in [1..16]]); end if;
    v := X[1][vars[1]][vars[2]];
    for k in [3..#vars] do v := v*X[k - 1][vars[k]]; end for;
    return v;
end function;
F4 := []; F7 := []; j2 := 0; ell := Prim(Eltseq(B3_linear_rows[1]));
if DMAX ge 7 then
vA := &+[ZZ!cx_A[i]*MonoVec(cx_exps4[i]) : i in [1..#cx_A]];
vP := &+[ZZ!cx_P[i]*MonoVec(cx_exps7[i]) : i in [1..#cx_P]];
NA := GCD(Eltseq(vA)); NP := GCD(Eltseq(vP));
F4 := [c div NA : c in Eltseq(vA)]; F7 := [c div NP : c in Eltseq(vP)];
j2 := cx_j*NP^2/NA^3;
printf "S37|N_A %o bits, N_P %o bits; F4 coordinates at most %o bits, F7 coordinates at most %o bits\n", Ilog2(NA) + 1, Ilog2(NP) + 1, Bt(F4), Bt(F7);
printf "S37|constant jj*N_P^2/N_A^3 = %o; ell = %o\n", j2, ell;
end if;
out := GetEnv("OUT");
if #out gt 0 then
    PrintFile(out, Sprintf("ir_N2 := %m;\nir_X := [* 0 : d in [1..%o] *];\n", N2, #X) : Overwrite := true);
    for d in [1..#X] do PrintFile(out, Sprintf("ir_X[%o] := %m;\n", d, [X[d][i] : i in [1..16]])); end for;
    PrintFile(out, Sprintf("ir_F4 := %m;\nir_F7 := %m;\nir_ell := %m;\nir_j := %m;\n", F4, F7, ell, j2));
end if;
printf "DONE|37_INTEGRAL_RING [%o s]\n", Cputime();
quit;
