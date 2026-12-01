// D178: independent check of the exact cubic of Y over C (script 34 output,
// cx_in.m): number of points of the smooth model over F_(p^e), to be compared
// with the Hecke prediction. Uses only the exact data: C (91 quadrics), D17,
// B3, P32 and the cubic  jj*Z^3 - 3*A*Z - P/ell = 0.
// Fibres: above B3 one point (total ramification), above D17 and P32 two
// points, elsewhere the number of roots of the cubic in k((t)) (the cover is
// unramified there), computed by Newton polygons when the fibre of the
// equation is degenerate.
// Env: P, E, EXPECTED (optional). Files: exact_lists.m, cx_in.m.
SetQuitOnError(true); SetColumns(0); SetSeed(35);
started := Cputime();
p := StringToInteger(GetEnv("P")); e := StringToInteger(GetEnv("E"));
load "exact_lists.m";
load "cx_in.m";
k := GF(p^e); QQ := Rationals();
function ToK(x) x := QQ!x; return (k!Numerator(x))/(k!Denominator(x)); end function;
R := PolynomialRing(k, 16); P15 := ProjectiveSpace(R);
mon := [R.(pr[1])*R.(pr[2]) : pr in pairs];
polys := [&+[ToK(r[t])*mon[t] : t in [1..136]] : r in rows];
d17q := [&+[ToK(r[t])*mon[t] : t in [1..136]] : r in D17_extra_rows];
b3l := [&+[ToK(r[t])*R.t : t in [1..16]] : r in B3_linear_rows];
ell := b3l[1];
function Mono(ex) return &*[R.i^ex[i] : i in [1..16]]; end function;
A := &+[ToK(cx_A[i])*Mono(cx_exps4[i]) : i in [1..#cx_A]];
PP := &+[ToK(cx_P[i])*Mono(cx_exps7[i]) : i in [1..#cx_P]];
jj := ToK(cx_j); assert jj ne 0;
p32 := [ToK(c) : c in P32_coordinates]; a0 := Min([i : i in [1..16] | p32[i] ne 0]); p32 := [c/p32[a0] : c in p32];
IC := ideal<R | polys>;
assert Dimension(IC + ideal<R | R.15, R.16>) eq 0;
pointset := {}; nf := 0;
for a in k do
    S := Scheme(P15, IC + ideal<R | R.15 - a*R.16>);
    pointset join:= {Eltseq(x) : x in Points(S)};
    nf +:= 1;
    if nf mod 200 eq 0 then printf "S35|fibres %o, points %o [%o s]\n", nf, #pointset, Cputime(started); end if;
end for;
S := Scheme(P15, IC + ideal<R | R.16>);
pointset join:= {Eltseq(x) : x in Points(S)}; points := Setseq(pointset);
printf "S35|#C(F_%o^%o) = %o [%o s]\n", p, e, #points, Cputime(started);

PREC := 60;
function LocalCoordinates(pt)
    anchor := Min([i : i in [1..16] | pt[i] ne 0]);
    pt := [x/pt[anchor] : x in pt]; vars := [i : i in [1..16] | i ne anchor];
    J := Matrix(k, [[Evaluate(Derivative(z, j), pt) : j in vars] : z in polys]);
    assert Rank(J) eq 14;
    inds := []; rowlist := [];
    for i in [1..#polys] do
        trial := rowlist cat [Eltseq(J[i])];
        if Rank(Matrix(k, trial)) gt #rowlist then Append(~rowlist, Eltseq(J[i])); Append(~inds, i); end if;
        if #inds eq 14 then break; end if;
    end for;
    parameter := 0;
    for candidate in vars do
        deps := [j : j in vars | j ne candidate];
        mat := Matrix(k, [[Evaluate(Derivative(polys[i], j), pt) : j in deps] : i in inds]);
        if Determinant(mat) ne 0 then parameter := candidate; break; end if;
    end for;
    assert parameter ne 0;
    PS<t> := PowerSeriesRing(k, PREC);
    xs := [PS!x + O(t^PREC) : x in pt]; xs[parameter] +:= t;
    for n in [1..PREC-1] do
        rhs := Vector(k, [-Coefficient(Evaluate(polys[i], xs), n) : i in inds]);
        corr := Solution(Transpose(mat), rhs);
        for j in [1..14] do xs[deps[j]] +:= corr[j]*t^n; end for;
    end for;
    return xs;
end function;
LS<tt> := LaurentSeriesRing(k, PREC); PL<SS> := PolynomialRing(LS); Uk<T> := PolynomialRing(k);
// number of roots in k((t)) of f (coefficients cs[1..n+1], Laurent series) with valuation >= emin
function CountRoots(cs, emin, depth)
    n := #cs - 1;
    error if depth gt 12, "CountRoots: recursion too deep";
    I := [i : i in [0..n] | not IsWeaklyZero(cs[i+1])];
    error if not 0 in I, "CountRoots: constant term vanishes to the working precision";
    v := [i in I select Valuation(cs[i+1]) else 0 : i in [0..n]];
    cand := {Integers()|};
    for i in I do for j in I do
        if i lt j and (v[i+1] - v[j+1]) mod (j - i) eq 0 then Include(~cand, (v[i+1] - v[j+1]) div (j - i)); end if;
    end for; end for;
    total := 0;
    for ev in cand do
        if ev lt emin then continue; end if;
        m := Min([v[i+1] + i*ev : i in I]);
        on := [i : i in I | v[i+1] + i*ev eq m];
        if #on lt 2 then continue; end if;
        g := &+[Coefficient(cs[i+1], v[i+1])*T^i : i in on];
        g := g div T^Min(on);
        for rt in Roots(g) do
            if rt[2] eq 1 then total +:= 1;
            else
                f := &+[cs[i+1]*tt^(i*ev - m)*(rt[1] + SS)^i : i in I];
                total +:= CountRoots([Coefficient(f, i) : i in [0..n]], 1, depth + 1);
            end if;
        end for;
    end for;
    return total;
end function;
total := 0; counts := [0, 0, 0, 0]; exceptional := 0; nb3 := 0; nd17 := 0; np32 := 0;
for idx in [1..#points] do
    pt := points[idx];
    onB3 := &and[Evaluate(z, pt) eq 0 : z in b3l];
    onD17 := &and[Evaluate(z, pt) eq 0 : z in d17q];
    a1 := Min([i : i in [1..16] | pt[i] ne 0]);
    isP32 := [c/pt[a1] : c in pt] eq p32;
    if onB3 then amount := 1; nb3 +:= 1;
    elif onD17 or isP32 then amount := 2; if onD17 then nd17 +:= 1; else np32 +:= 1; end if;
    else
        av := Evaluate(A, pt); lv := Evaluate(ell, pt); pv := Evaluate(PP, pt);
        if lv ne 0 and 4*jj*(3*av)^3 - 27*jj^2*(pv/lv)^2 ne 0 then
            // discriminant of jj*T^3 - 3*a*T - b: 4*jj*(3a)^3 - 27*jj^2*b^2
            amount := #Roots(jj*T^3 - 3*av*T - pv/lv);
        else
            exceptional +:= 1;
            xs := [LS!x : x in LocalCoordinates(pt)];
            as := Evaluate(A, xs); ls := Evaluate(ell, xs); ps := Evaluate(PP, xs);
            amount := CountRoots([-ps/ls, -3*as, LS!0, LS!jj], -10^6, 0);
        end if;
    end if;
    total +:= amount; counts[amount+1] +:= 1;
end for;
printf "S35|points of C on B3: %o, on D17: %o, at P32: %o; exceptional fibres: %o\n", nb3, nd17, np32, exceptional;
printf "S35|fibres with 0, 1, 2, 3 points: %o\n", counts;
ex := GetEnv("EXPECTED");
printf "S35|#Y(F_%o^%o) = %o%o [%o s]\n", p, e, total, ex eq "" select "" else Sprintf("; Hecke prediction %o; match %o", ex, IntegerToString(total) eq ex), Cputime(started);
print "DONE|35_VERIFY_CUBIC";
quit;
