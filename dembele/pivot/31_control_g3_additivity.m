// D176: do the heights of the values at different torsion points add?
// Plane quartic q^2 = l1*l2*l3*l4 (genus 3) with rational bitangents l_i,
// P = (0:0:1). div(l_i) = 2*A_i; the three rational 2-torsion points are
// x_j = A_1 - A_j, j = 2, 3, 4. Map of lowest order: s spanning
// H^0(x + K - P) (order k = g - 2 = 1), f = s^2, r = c_3/c_2 at P.
// Printed: each r(x_j), the factored denominators, and the sum.
SetQuitOnError(true); SetColumns(0); SetSeed(1);
QQ := Rationals(); P2<x, y, z> := ProjectiveSpace(QQ, 2); R := CoordinateRing(P2);
BD := 3; done := 0;
function B2(q) return <Ilog2(Abs(Numerator(q)) + 1), Ilog2(Denominator(q))>; end function;
while done lt 4 do
    l := [Random(-BD, BD)*x + Random(-BD, BD)*y + z : i in [1..4]];
    q := &+[Random(-BD, BD)*m : m in [x^2, x*y, y^2, x*z, y*z]] + z^2;
    F := q^2 - &*l;
    C := Curve(P2, F);
    if not IsIrreducible(C) or not IsNonsingular(C) then continue; end if;
    FF := FunctionField(C); P := Place(C![0, 0, 1]); t := FF!(x/z);
    if Valuation(t, P) ne 1 then continue; end if;
    H := Divisor(C, Scheme(P2, z)); A := [Divisor(C, Scheme(P2, l[i])) div 2 : i in [1..4]];
    rs := []; ok := true;
    for j in [2..4] do
        V, m := RiemannRochSpace(A[1] - A[j] + H - P);
        if Dimension(V) ne 1 then ok := false; break; end if;
        ps := m(V.1)^2*FF!(l[1]/l[j]);
        if Valuation(ps, P) ne 2 then ok := false; break; end if;
        h := ps/t^2; c0 := Evaluate(h, P); c1 := Evaluate((h - c0)/t, P);
        Append(~rs, QQ!(c1/c0));
    end for;
    if not ok then continue; end if;
    done +:= 1;
    printf "S31|curve %o: l = %o, q = %o\n", done, l, q;
    for r in rs do printf "S31|  r = %o  (%o / %o bits), denominator %o\n", r, B2(r)[1], B2(r)[2], Factorization(Denominator(r)); end for;
    s := &+rs; printf "S31|  sum: %o / %o bits, denominator %o\n", B2(s)[1], B2(s)[2], Factorization(Denominator(s));
end while;
printf "DONE|31_ADDITIVITY [%o s]\n", Cputime();
quit;
