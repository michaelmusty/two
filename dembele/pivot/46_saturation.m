// D181 (route B, written proof): L/pL is Cohen-Macaulay for every odd
// prime p, where L = image of Z[x] in Q[x]/I is the integral coordinate ring
// of the model of C (script 37). Consequence: L/pL has no element killed by
// a power of the irrelevant ideal, so L_d/p -> H^0(C_p, O(d)) is injective
// and a form which is primitive in L_d does not vanish on C_p.
// Method: for linear forms l1, l2 the group L_d/(l1 L_(d-1) + l2 L_(d-1))
// has rank 1, 14, 14, 1, 0 for d = 0..4. If it has no p-torsion for d <= 4,
// then L/(p, l1, l2) has length 30 = degree of C, so (l1, l2) is a system
// of parameters of L/pL with length = multiplicity, and L/pL is
// Cohen-Macaulay (Serre). N(l1, l2) = product of the orders of the torsion
// groups; the gcd over several choices is printed.
// Second output: the contents of n and d (the quadrics of w^2 = n/d) in
// L_2.
// Files: ring_in.m, exact_lists.m. Env NCH (default 24).
SetQuitOnError(true); SetColumns(0); SetSeed(46);
load "exact_lists.m";
load "ring_in.m";
QQ := Rationals(); ZZ := Integers(); X := ir_X;
NCH := 24; s := GetEnv("NCH"); if #s gt 0 then NCH := StringToInteger(s); end if;
dims := [16, 45, 75, 105]; want := [14, 14, 1, 0];
function Mul(d, l) return &+[l[i]*X[d][i] : i in [1..16] | l[i] ne 0] + ZeroMatrix(ZZ, dims[d], dims[d + 1]); end function;
function Test(l1, l2)
    N := 1; ok := true;
    for d in [1..4] do
        if d eq 1 then M := Matrix(ZZ, [l1, l2]); else M := VerticalJoin(Mul(d - 1, l1), Mul(d - 1, l2)); end if;
        e := ElementaryDivisors(M);
        if dims[d] - #e ne want[d] then ok := false; break; end if;
        N *:= &*e;
    end for;
    return ok, N;
end function;
function Rep(N)
    N := Abs(N); f := [];
    for q in PrimesUpTo(10^6) cat [137126333] do v := Valuation(N, q); if v gt 0 then Append(~f, <q, v>); N div:= q^v; end if; end for;
    return f, N;
end function;
E := func<i | [j eq i select 1 else 0 : j in [1..16]]>;
choices := [<E(15), E(16)>, <E(1), E(2)>, <E(7), E(8)>, <E(3), E(12)>];
while #choices lt NCH do Append(~choices, <[Random(-2, 2) : i in [1..16]], [Random(-2, 2) : i in [1..16]]>); end while;
G := 0; ng := 0;
for c in choices do
    ok, N := Test(c[1], c[2]);
    if not ok then printf "S46|choice %o: not a system of parameters over Q\n", c; continue; end if;
    ng +:= 1; G := GCD(G, N);
    f, r := Rep(G);
    printf "S46|choice %o: N has %o bits; gcd so far %o, cofactor %o [%o s]\n", ng, Ilog2(N) + 1, f, r, Cputime();
end for;
f, r := Rep(G);
printf "S46|gcd of N over %o choices: %o, cofactor %o\n", ng, f, r;
// contents of n and d in L_2
function Prim(v) d := LCM([Denominator(QQ!c) : c in v]); w := [ZZ!(d*QQ!c) : c in v]; g := GCD(w); return [c div g : c in w]; end function;
for nm in ["rational_numerator", "rational_denominator"] do
    v := nm eq "rational_numerator" select rational_numerator else rational_denominator;
    v := Eltseq(v);
    den := LCM([Denominator(QQ!c) : c in v]);
    w := Vector(ZZ, [ZZ!(den*QQ!c) : c in v]);
    co := Eltseq(w*Transpose(ir_N2));
    g := GCD(co);
    printf "S46|%o: %o coefficients, common denominator %o, content in L_2 of the cleared form %o; so the form is %o times a primitive element of L_2\n", nm, #v, Rep(den), Rep(g), g/den;
end for;
print "DONE|46_SATURATION";
quit;
