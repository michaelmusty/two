// D179: are the large coefficients of the exact cubic (D178) intrinsic?
// The coordinates of A (quartic) and P (septic) in D178 are taken in a basis
// of monomials of Q[x]_d / I_d. That basis is not a basis of the lattice
// L_d = image of Z[x]_d: at every prime dividing jj the monomials are
// dependent mod p and A, P vanish on C mod p (checked for the primes below
// 10^6). Here: L_d for d = 1..7 in the coordinates of the standard monomials
// S_d of a Groebner basis over Q, built degree by degree,
//     L_(d+1) = sum_i x_i * L_d,
// with multiplication matrices; the lattice Z^n + (span of the generators)
// is found from random integer combinations of the generators and then all
// generators are tested for membership. Then: the largest N_A, N_P with
// A in N_A*L_4, P in N_P*L_7, the coordinates of F4 = A/N_A, F7 = P/N_P in
// LLL-reduced bases, and the constant of the rescaled cubic
//     jj'*Z^3 - 3*F4*Z - F7/ell = 0,   jj' = jj*N_P^2/N_A^3.
// Files: exact_lists.m, cx_in.m. Env OUT (optional).
SetQuitOnError(true); SetColumns(0); SetSeed(36);
load "exact_lists.m";
load "cx_in.m";
QQ := Rationals(); ZZ := Integers();
R := PolynomialRing(QQ, 16, "grevlex");
mon := [R.(pr[1])*R.(pr[2]) : pr in pairs];
polys := [&+[QQ!r[t]*mon[t] : t in [1..136]] : r in rows];
I := ideal<R | polys>; Groebner(I);
LM := [LeadingMonomial(g) : g in GroebnerBasis(I)];
printf "S36|Groebner basis over Q: %o elements [%o s]\n", #LM, Cputime();
dims := [16, 45, 75, 105, 135, 165, 195];
S := [[R.i : i in [1..16]]];
for d in [2..7] do
    cand := Sort(Setseq({s*R.i : s in S[d - 1], i in [1..16]}));
    Append(~S, [m : m in cand | forall{l : l in LM | not IsDivisibleBy(m, l)}]);
    assert #S[d] eq dims[d];
end for;
function Vec(f, ms)
    v := Vector(QQ, [MonomialCoefficient(f, m) : m in ms]);
    assert #Monomials(f) eq #[c : c in Eltseq(v) | c ne 0];
    return v;
end function;
Bs := [* IdentityMatrix(QQ, 16) *]; Hs := [* <IdentityMatrix(ZZ, 16), 1> *];
for d in [1..6] do
    n := dims[d + 1];
    X := [Matrix(QQ, [Eltseq(Vec(NormalForm(s*R.i, I), S[d + 1])) : s in S[d]]) : i in [1..16]];
    Y := VerticalJoin([Bs[d]*X[i] : i in [1..16]]);
    Dn := LCM([Denominator(c) : c in Eltseq(Y)]);
    printf "S36|degree %o: %o generators, denominator %o bits [%o s]\n", d + 1, Nrows(Y), Ilog2(Dn) + 1, Cputime();
    extra := ZeroMatrix(QQ, 0, n);
    repeat
        Rm := Matrix(QQ, n + 30, Nrows(Y), [Random(-3, 3) : k in [1..(n + 30)*Nrows(Y)]]);
        G := VerticalJoin(<Dn*IdentityMatrix(QQ, n), Dn*Rm*Y, Dn*extra>);
        H := HermiteForm(ChangeRing(G, ZZ)); H := Submatrix(H, 1, 1, n, n);
        Bq := ChangeRing(H, QQ)/Dn;
        W := Y*Bq^-1;
        badrows := [k : k in [1..Nrows(W)] | exists{c : c in Eltseq(W[k]) | Denominator(c) ne 1}];
        printf "S36|  generators outside the lattice: %o [%o s]\n", #badrows, Cputime();
        if #badrows gt 0 then extra := VerticalJoin(extra, Matrix(QQ, [Eltseq(Y[k]) : k in badrows[1..Min(40, #badrows)]])); end if;
    until #badrows eq 0;
    idx := ZZ!Abs(Dn^n/Determinant(H));
    Append(~Bs, Bq); Append(~Hs, <H, Dn>);
    printf "S36|L_%o: index of the standard monomials %o bits, primes below 10^5: %o [%o s]\n", d + 1, Ilog2(idx) + 1, [q : q in PrimesUpTo(10^5) | idx mod q eq 0], Cputime();
end for;
Mono := func<ex | &*[R.i^ex[i] : i in [1..16]]>;
A := &+[cx_A[i]*Mono(cx_exps4[i]) : i in [1..#cx_A]];
PP := &+[cx_P[i]*Mono(cx_exps7[i]) : i in [1..#cx_P]];
vA := Vec(NormalForm(A, I), S[4]); vP := Vec(NormalForm(PP, I), S[7]);
cA := vA*Bs[4]^-1; cP := vP*Bs[7]^-1;
assert forall{c : c in Eltseq(cA) cat Eltseq(cP) | Denominator(c) eq 1};
NA := GCD([ZZ!c : c in Eltseq(cA)]); NP := GCD([ZZ!c : c in Eltseq(cP)]);
printf "S36|A = N_A*F4 with F4 primitive in L_4: N_A %o bits; P = N_P*F7 with F7 primitive in L_7: N_P %o bits [%o s]\n", Ilog2(NA) + 1, Ilog2(NP) + 1, Cputime();
j2 := cx_j*NP^2/NA^3;
function Sm(N)
    N := Abs(N); f := [];
    for q in PrimesUpTo(10^6) do v := Valuation(N, q); if v gt 0 then Append(~f, <q, v>); N div:= q^v; end if; end for;
    return f, N;
end function;
fn, cn := Sm(Numerator(j2)); fd, cd := Sm(Denominator(j2));
printf "S36|jj' = jj*N_P^2/N_A^3: numerator %o bits = %o * (cofactor of %o bits); denominator %o bits = %o * (cofactor of %o bits)\n", Ilog2(Abs(Numerator(j2))) + 1, fn, Ilog2(cn) + 1, Ilog2(Denominator(j2)) + 1, fd, Ilog2(cd) + 1;
printf "S36|jj' = %o\n", j2;
Bt := func<s | Max([Ilog2(Abs(c) + 1) : c in s])>;
for d in [4, 7] do
    HL := LLL(Hs[d][1] : Delta := 0.75); Bs[d] := ChangeRing(HL, QQ)/Hs[d][2];
    printf "S36|L_%o reduced: basis entries (in standard monomials, times the denominator) at most %o bits [%o s]\n", d, Bt(Eltseq(HL)), Cputime();
    if d eq 4 then F4 := [ZZ!c div NA : c in Eltseq(vA*Bs[4]^-1)]; printf "S36|F4 coordinates in the reduced basis at most %o bits (D178: %o bits)\n", Bt(F4), Bt(cx_A);
    else F7 := [ZZ!c div NP : c in Eltseq(vP*Bs[7]^-1)]; printf "S36|F7 coordinates in the reduced basis at most %o bits (D178: %o bits)\n", Bt(F7), Bt(cx_P); end if;
end for;
out := GetEnv("OUT");
if out cmpne "" and #out gt 0 then
    PrintFile(out, Sprintf("ci_S4 := %m;\nci_B4 := %m;\nci_S7 := %m;\nci_B7 := %m;\nci_F4 := %m;\nci_F7 := %m;\nci_j := %m;\n", [Exponents(m) : m in S[4]], Bs[4], [Exponents(m) : m in S[7]], Bs[7], F4, F7, j2) : Overwrite := true);
end if;
printf "DONE|36_INTEGRAL [%o s]\n", Cputime();
quit;
