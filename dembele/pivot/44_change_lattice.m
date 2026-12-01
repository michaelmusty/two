// D180, stage 4 (route B): at p = 5, 13, 139, 311, 137126333 the model of C
// in P^15 reduces to a cone: all 91 quadrics are singular at one point P of
// P^15(F_p). This is the flat limit of a canonical curve under
// x -> (x_1, p x_2, ..., p x_16): the lattice spanned by the coordinates has
// index p^15 in the right lattice of differentials. Repair: new coordinates
// y = B x with B a basis of {linear forms lambda : lambda(P) = 0 mod p}
// (determinant p), new quadrics = saturated lattice of the transformed ones.
// The step is repeated while a vertex exists (at most STEPS times).
// Output: the new quadrics (rows, same monomial order `pairs`) and the
// accumulated matrix B (y = B x).
// With several primes (env P = "5,13,17") the steps are done one prime after
// the other; the result is one global model. With OUT2 the script also
// writes a file in the format of exact_lists.m for the new coordinates
// (pairs, rows, P32_coordinates, B3_linear_rows, D17_extra_rows,
// rational_numerator, rational_denominator, change_of_basis), so that
// scripts 37, 38b-d and 43 run on the new model unchanged.
// Env P, OUT, OUT2, STEPS (default 6). File: exact_lists.m.
SetQuitOnError(true); SetColumns(0); SetSeed(44);
plist := [StringToInteger(x) : x in Split(GetEnv("P"), ",")];
STEPS := 6; s := GetEnv("STEPS"); if #s gt 0 then STEPS := StringToInteger(s); end if;
load "exact_lists.m";
QQ := Rationals(); ZZ := Integers();
function Prim(v) d := LCM([Denominator(QQ!c) : c in v]); w := [ZZ!(d*QQ!c) : c in v]; g := GCD(w); return [c div g : c in w]; end function;
cur := Matrix(ZZ, [Prim(Eltseq(r)) : r in rows]);
Btot := IdentityMatrix(ZZ, 16);
pidx := AssociativeArray(); for t in [1..136] do pidx[<pairs[t][1], pairs[t][2]>] := t; pidx[<pairs[t][2], pairs[t][1]>] := t; end for;
function SymMat(q)    // symmetric matrix S with q(x) = x S x^T (entries 2*S integral)
    S := ZeroMatrix(QQ, 16, 16);
    for t in [1..136] do a := pairs[t][1]; b := pairs[t][2];
        if a eq b then S[a, a] := q[t]; else S[a, b] := q[t]/2; S[b, a] := q[t]/2; end if; end for;
    return S;
end function;
function FromSym(S) return [pairs[t][1] eq pairs[t][2] select S[pairs[t][1], pairs[t][1]] else 2*S[pairs[t][1], pairs[t][2]] : t in [1..136]]; end function;
for p in plist do k := GF(p);
for step in [1..STEPS] do
    // vertex: P with (2S_q) P = 0 for all q, modulo p
    M := VerticalJoin([ChangeRing(2*SymMat(Eltseq(cur[i])), k) : i in [1..91]]);
    K := KernelMatrix(Transpose(M));
    printf "S44|step %o: quadrics of rank %o modulo %o; common singular points: projective dimension %o\n", step, Rank(ChangeRing(cur, k)), p, Nrows(K) - 1;
    if Nrows(K) eq 0 then break; end if;
    // lattice of linear forms vanishing on the vertex space modulo p
    Kz := Matrix(ZZ, [[ZZ!c : c in Eltseq(K[i])] : i in [1..Nrows(K)]]);
    // lambda with lambda . v = 0 mod p for all vertex vectors v
    N := KernelMatrix(Transpose(ChangeRing(Kz, k)));     // linear forms over F_p vanishing on the vertex
    Nz := Matrix(ZZ, [[ZZ!c : c in Eltseq(N[i])] : i in [1..Nrows(N)]]);
    B := HermiteForm(VerticalJoin(Nz, p*IdentityMatrix(ZZ, 16))); B := Submatrix(B, 1, 1, 16, 16);
    assert Abs(Determinant(B)) eq p^Nrows(K);
    Bi := ChangeRing(B, QQ)^-1;      // x = Bi y  (column vectors), so q'(y) = q(Bi y): S' = Bi^T S Bi
    newrows := [FromSym(Transpose(Bi)*SymMat(Eltseq(cur[i]))*Bi) : i in [1..91]];
    cur := LLL(Saturation(Matrix(ZZ, [Prim(r) : r in newrows])));
    Btot := B*Btot;
    printf "S44|  new quadrics: largest coefficient %o bits; det of the accumulated change %o\n", Ilog2(Max([Abs(c) : c in Eltseq(cur)])) + 1, Factorization(Abs(Determinant(Btot)));
end for;
end for;
out := GetEnv("OUT");
if #out gt 0 then PrintFile(out, Sprintf("cl_p := %m;\ncl_rows := %m;\ncl_B := %m;\n", plist, [Eltseq(cur[i]) : i in [1..91]], Btot) : Overwrite := true); end if;
out2 := GetEnv("OUT2");
if #out2 gt 0 then
    Bq := ChangeRing(Btot, QQ); Bi := Bq^-1;
    TQ := func<q | FromSym(Transpose(Bi)*SymMat(q)*Bi)>;
    p32 := Eltseq(Bq*Matrix(QQ, 16, 1, [QQ!c : c in P32_coordinates]));
    b3 := [Prim(Eltseq(Vector(QQ, [QQ!c : c in r])*Bi)) : r in B3_linear_rows];
    d17 := [Prim(TQ([QQ!c : c in r])) : r in D17_extra_rows];
    PrintFile(out2, Sprintf("// model of C after the change of lattice of script 44 at %o; y = change_of_basis * x\npairs := %m;\nrows := %m;\nP32_coordinates := %m;\nB3_linear_rows := %m;\nD17_extra_rows := %m;\nrational_numerator := %m;\nrational_denominator := %m;\nchange_of_basis := %m;\n",
        plist, pairs, [Eltseq(cur[i]) : i in [1..91]], p32, b3, d17, TQ([QQ!c : c in rational_numerator]), TQ([QQ!c : c in rational_denominator]), Btot) : Overwrite := true);
end if;
printf "DONE|44_CHANGE_LATTICE [%o s]\n", Cputime();
quit;
