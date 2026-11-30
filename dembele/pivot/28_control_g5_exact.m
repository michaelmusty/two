// D175, control, step A: exact value of the evaluation map at a rational
// 2-torsion point of a genus-5 curve. C = Q1 = Q2 = Q3 = 0 in P^4 with Q1, Q2 of
// rank 3: div(x3) = 2A, div(x4) = 2B (A, B effective of degree 4), so
// x = A - B is a rational 2-torsion class. P = (1:1:1:1:1). As on the
// genus-16 curve: s_x spans H^0(x + 2K - (3g-4)P) (degree g), f_x = s_x^2 in
// H^0(4K - (6g-8)P), r(x) = c_(6g-7)/c_(6g-8), Taylor coefficients at P in the
// parameter t = x_PAR/x_1 - 1, f_x divided by x_1^4.
SetQuitOnError(true); SetColumns(0);
QQ := Rationals(); P4<x1, x2, x3, x4, x5> := ProjectiveSpace(QQ, 4);
Q1 := x1*x3 - x2^2; Q2 := x2*x4 - x5^2;
Q3 := x1^2 + x3^2 + x4^2 - x2*x5 + x1*x4 - 3*x2*x3;
C := Curve(P4, [Q1, Q2, Q3]);
printf "S28|irreducible %o, nonsingular %o, genus %o\n", IsIrreducible(C), IsNonsingular(C), Genus(C);
g := 5; FF := FunctionField(C);
P := Place(C![1, 1, 1, 1, 1]);
f1 := FF!(x1/x1); u := [FF!(x1/x1), FF!(x2/x1), FF!(x3/x1), FF!(x4/x1), FF!(x5/x1)];
H := Divisor(C, Scheme(P4, x1));                 // hyperplane section = canonical divisor
D3 := Divisor(C, Scheme(P4, x3)); D5 := Divisor(C, Scheme(P4, x4));
A := D3 div 2; B := D5 div 2;
assert 2*A eq D3 and 2*B eq D5 and Degree(A) eq 4 and Degree(B) eq 4;
printf "S28|dim L(K) = %o, dim L(A - B) = %o, dim L(2A - 2B) = %o\n", Dimension(RiemannRochSpace(H)), Dimension(RiemannRochSpace(A - B)), Dimension(RiemannRochSpace(2*A - 2*B));
D := A - B + 2*H - (3*g - 4)*P;
V, m := RiemannRochSpace(D);
printf "S28|degree %o, dim H^0(x + 2K - %oP) = %o\n", Degree(D), 3*g - 4, Dimension(V);
assert Genus(C) eq 5 and Dimension(V) eq 1;
phi := m(V.1);
psi := phi^2*u[3]/u[4];
ord := 6*g - 8;
printf "S28|valuation of f_x at P: %o (expected %o)\n", Valuation(psi, P), ord;
for par in [2..5] do
    t := u[par] - 1;
    if Valuation(t, P) ne 1 then printf "S28|parameter %o: not a uniformizer\n", par; continue; end if;
    h := psi/t^ord; c0 := Evaluate(h, P); c1 := Evaluate((h - c0)/t, P); c2 := Evaluate(((h - c0)/t - c1)/t, P);
    r := QQ!(c1/c0); r2 := QQ!(c2/c0);
    printf "S28|parameter %o: r1 = %o\n", par, r;
    printf "S28|parameter %o: r1 bits %o / %o; r2 = %o\n", par, Ilog2(Abs(Numerator(r)) + 1), Ilog2(Denominator(r)), r2;
    printf "S28|parameter %o: denominator of r1 = %o\n", par, Factorization(Denominator(r));
end for;
printf "DONE|28_CONTROL_EXACT [%o s]\n", Cputime();
quit;
