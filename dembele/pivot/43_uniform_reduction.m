// D180, stage 3 (route B): good reduction of Y at the primes p >= 5 at which
// C is smooth, by the theory of tame covers. The Galois closure Z -> C of
// Y -> C has group S3 and branch divisor D17 + P32 + B3 over Q (stage 2).
// If p >= 5, C mod p is smooth, the 27 branch points are distinct modulo p
// and the cubic is separable modulo p (Delta not identically 0 on C mod p),
// then the normalization of the smooth model of C in Q(Z) is tamely
// ramified along a divisor with normal crossings and unramified along the
// fibre, hence smooth (Grothendieck-Murre; Abhyankar's lemma), and Jac(Y),
// an isogeny factor of Jac(Z), has good reduction at p.
// Certificates computed here:
//   G27: for charts b and integer linear forms lambda, f = product of the
//        characteristic polynomials of lambda/x_b on D17, B3 and P32; if p
//        does not divide the denominators of the coordinates on the chart
//        nor the discriminant of f, the 27 points are distinct modulo p.
//        G27 = gcd over (b, lambda) of denominators * disc.
//   GDelta: from exact power series at P32 (chart b, parameter x_a/x_b):
//        gcd of the numerators of the first coefficients of Delta; if the
//        series is p-integral and p does not divide it, Delta is not
//        identically 0 modulo p. GDelta = gcd over (a, b).
// An earlier version used norms of derivatives of the discriminant of the
// cubic at the branch points; those depend on the equation (zeros of G,
// double zeros of Delta) and keep cofactors of 1153 to 18056 bits
// (s43_gauge.out, s43_norms.out on Chatelet).
// Files: exact_lists.m, cx_in.m, ci_N.m, ring_in.m, gw.m.
SetQuitOnError(true); SetColumns(0); SetSeed(43);
load "exact_lists.m";
load "cx_in.m";
load "ci_N.m";
load "ring_in.m";
load "gw.m";
QQ := Rationals(); ZZ := Integers(); X := ir_X;
RQ := PolynomialRing(QQ, 16, "grevlex"); PT<T> := PolynomialRing(QQ);
monQ := [RQ.(pr[1])*RQ.(pr[2]) : pr in pairs];
polysQ := [&+[QQ!r[t]*monQ[t] : t in [1..136]] : r in rows];
d17Q := [&+[QQ!r[t]*monQ[t] : t in [1..136]] : r in D17_extra_rows];
b3Q := [&+[QQ!r[t]*RQ.t : t in [1..16]] : r in B3_linear_rows];
MonoQ := func<ex | &*[RQ.i^ex[i] : i in [1..16]]>;
AQ := (&+[cx_A[i]*MonoQ(cx_exps4[i]) : i in [1..#cx_A]])/ci_NA;
PQ := (&+[cx_P[i]*MonoQ(cx_exps7[i]) : i in [1..#cx_P]])/ci_NP;
ellQ := b3Q[1];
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
// ---- GDelta ----
m3 := [m : m in MonomialsOfDegree(RQ, 3)];
function Vec3(m) e := Exponents(m); v := &cat[[i : j in [1..e[i]]] : i in [1..16]]; return X[1][v[1]][v[2]]*X[2][v[3]]; end function;
Fq := GF(1000003); sel := []; cur := ZeroMatrix(Fq, 0, 75);
for m in m3 do
    t := VerticalJoin(cur, ChangeRing(Matrix(Vec3(m)), Fq));
    if Rank(t) gt Nrows(cur) then cur := t; Append(~sel, m); end if;
    if #sel eq 75 then break; end if;
end for;
C3i := Matrix(QQ, [Eltseq(Vec3(m)) : m in sel])^-1;
function WPoly(a, b) c := Vector(QQ, gw_W[a][b])*C3i; return &+[c[j]*sel[j] : j in [1..75]]; end function;
PRECQ := 6; PS<t> := PowerSeriesRing(QQ, PRECQ);
function SeriesAt(b, a)
    pt := [cc/x0[b] : cc in x0]; vars := [i : i in [1..16] | i ne b]; deps := [j : j in vars | j ne a];
    Jm := Matrix(QQ, [[Evaluate(Derivative(z, j), pt) : j in deps] : z in polysQ]);
    if Rank(Jm) lt 14 then return false, _; end if;
    inds := []; rl := [];
    for i in [1..91] do
        tr := rl cat [Eltseq(Jm[i])];
        if Rank(Matrix(QQ, tr)) gt #rl then rl := tr; Append(~inds, i); end if;
        if #inds eq 14 then break; end if;
    end for;
    mat := Matrix(QQ, rl);
    xs := [PS!x + O(t^PRECQ) : x in pt]; xs[a] +:= t;
    for n in [1..PRECQ - 1] do
        rhs := Vector(QQ, [-Coefficient(Evaluate(polysQ[i], xs), n) : i in inds]);
        corr := Solution(Transpose(mat), rhs);
        for j in [1..14] do xs[deps[j]] +:= corr[j]*t^n; end for;
    end for;
    return true, xs;
end function;
GD := 0; cnt := 0;
for b in [16, 15, 1, 2] do for a in [3, 4, 5, 6] do
    wab := Evaluate(WPoly(a, b), x0)/x0[b]^3;
    if x0[b] eq 0 or wab eq 0 then continue; end if;
    ok, xs := SeriesAt(b, a);
    if not ok then continue; end if;
    // the series is p-integral when p does not divide x_b(P32) and W_ab(P32)/x_b^3 is a p-unit (du_a generates)
    Ds := 2*Evaluate(AQ, xs)^3*Evaluate(ellQ, xs)^2 + Evaluate(PQ, xs)^2;
    cs := [Coefficient(Ds, i) : i in [1..PRECQ - 1]];
    g := GCD([Numerator(c) : c in cs]);
    GD := GCD(GD, ZZ!Abs(x0[b])*ND(wab)*g*LCM([Denominator(c) : c in cs])); cnt +:= 1;
end for; end for;
f, cof := Rep(GD);
printf "S43|GDelta (from %o charts and parameters) = %o * (cofactor of %o bits) [%o s]\n", cnt, f, Ilog2(cof) + 1, Cputime();
printf "DONE|43_UNIFORM [%o s]\n", Cputime();
quit;
