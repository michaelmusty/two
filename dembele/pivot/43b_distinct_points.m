// D180, stage 3 and 4 (route B): the certificate G27 of script 43 alone (the
// 27 branch points D17, B3, P32 are distinct modulo p), for any model of C
// given in the format of exact_lists.m. Used on the model of script 44.
// File: exact_lists.m.
SetQuitOnError(true); SetColumns(0); SetSeed(43);
load "exact_lists.m";
QQ := Rationals(); ZZ := Integers();
RQ := PolynomialRing(QQ, 16, "grevlex"); PT<T> := PolynomialRing(QQ);
monQ := [RQ.(pr[1])*RQ.(pr[2]) : pr in pairs];
polysQ := [&+[QQ!r[t]*monQ[t] : t in [1..136]] : r in rows];
d17Q := [&+[QQ!r[t]*monQ[t] : t in [1..136]] : r in D17_extra_rows];
b3Q := [&+[QQ!r[t]*RQ.t : t in [1..16]] : r in B3_linear_rows];
function Rep(N)
    N := Abs(N); f := [];
    for q in PrimesUpTo(10^6) cat [137126333] do v := Valuation(N, q); if v gt 0 then Append(~f, <q, v>); N div:= q^v; end if; end for;
    if N gt 1 and N lt 2^300 then f cat:= [<t[1], t[2]> : t in Factorization(N)]; N := 1; end if;
    return f, N;
end function;
ND := func<r | Abs(Numerator(r))*Denominator(r)>;
x0 := [QQ!cc : cc in P32_coordinates];
x0 := [cc*LCM([Denominator(y) : y in x0]) : cc in x0]; x0 := [cc/GCD([ZZ!y : y in x0]) : cc in x0];
// ---- G27 ----
G27 := 0;
for b in [16, 15, 1, 2, 7, 11] do
    data := [* *];
    for extra in [* d17Q, b3Q *] do
        J := ideal<RQ | polysQ cat extra cat [RQ.b - 1]>; Groebner(J);
        Bm := [RQ!m : m in MonomialBasis(RQ/J)];
        Mat := func<f | Matrix(QQ, [[MonomialCoefficient(NormalForm(f*m, J), mm) : mm in Bm] : m in Bm])>;
        Append(~data, [Mat(RQ.i) : i in [1..16]]);
    end for;
    assert Nrows(data[1][1]) eq 17 and Nrows(data[2][1]) eq 9 and x0[b] ne 0;
    den := LCM([LCM([Denominator(co) : co in Coefficients(CharacteristicPolynomial(data[u][i]))]) : i in [1..16], u in [1..2]])*ZZ!Abs(x0[b]);
    for trial in [1..3] do
        lam := [Random(-5, 5) : i in [1..16]];
        f := &*[PT!CharacteristicPolynomial(&+[lam[i]*data[u][i] : i in [1..16]]) : u in [1..2]]*(T - &+[lam[i]*x0[i] : i in [1..16]]/x0[b]);
        ds := Discriminant(f);
        if ds eq 0 then continue; end if;
        G27 := GCD(G27, den*ND(ds));
    end for;
    printf "S43|chart %o: denominators %o bits; gcd so far %o bits [%o s]\n", b, Ilog2(den) + 1, Ilog2(G27) + 1, Cputime();
end for;
f, cof := Rep(G27);
printf "S43|G27 = %o * (cofactor of %o bits)\n", f, Ilog2(cof) + 1;
printf "DONE|43b [%o s]\n", Cputime();
quit;
