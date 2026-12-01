// D180, stage 4 (route B), the prime 3: genus of the curve over F_3 with
// function field F_3(C)[z] / (2 z^3 + 2 B z^2 + A1 z + A0/ell), the
// reduction of the integral cubic of script 45 (Z = B + 3 z). If the genus
// is 64 = g(Y), then Y has good reduction at 3: the normalization of the
// smooth model of C in Q(Y) contains the order defined by this cubic, its
// special fibre is reduced (the cubic is separable modulo 3) of arithmetic
// genus 64 and its normalization is this curve.
// Files: exact_lists.m, three.m.
SetQuitOnError(true); SetColumns(0);
load "exact_lists.m";
load "three.m";
QQ := Rationals(); k := GF(3);
ToK := func<x | (k!Numerator(QQ!x))/(k!Denominator(QQ!x))>;
R := PolynomialRing(k, 16); P15 := ProjectiveSpace(R);
mon := [R.(pr[1])*R.(pr[2]) : pr in pairs];
polys := [&+[ToK(r[t])*mon[t] : t in [1..136]] : r in rows];
Mono := func<ex | &*[R.i^ex[i] : i in [1..16]]>;
B := &+[k!t3_B[i]*Mono(t3_exps2[i]) : i in [1..#t3_B]];
A1 := &+[k!t3_A1[i]*Mono(t3_exps4[i]) : i in [1..#t3_A1]];
A0 := &+[k!t3_A0[i]*Mono(t3_exps7[i]) : i in [1..#t3_A0]];
ell := &+[ToK(B3_linear_rows[1][i])*R.i : i in [1..16]];
C := Curve(P15, polys);
t0 := Cputime();
FC := FunctionField(C);
printf "S45b|function field of C over F_3 [%o s]\n", Cputime(t0);
ev := func<F, d | FC!(F/R.16^d)>;
b := ev(B, 2); a1 := ev(A1, 4); a0 := ev(A0, 7)/ev(ell, 1);
printf "S45b|coefficients in the function field [%o s]\n", Cputime(t0);
AFC, mp := AlgorithmicFunctionField(FC);
printf "S45b|genus of C mod 3: %o [%o s]\n", Genus(AFC), Cputime(t0);
PZ<z> := PolynomialRing(AFC);
f := 2*z^3 + 2*mp(b)*z^2 + mp(a1)*z + mp(a0);
printf "S45b|discriminant nonzero: %o; irreducible: %o [%o s]\n", Discriminant(f) ne 0, IsIrreducible(f), Cputime(t0);
FY := FunctionField(f);
printf "S45b|genus of the cubic modulo 3: %o [%o s]\n", Genus(FY), Cputime(t0);
printf "DONE|45b [%o s]\n", Cputime();
quit;
