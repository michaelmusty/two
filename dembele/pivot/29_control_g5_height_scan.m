// D175, control, step A2: how the height of r(x) at the rational 2-torsion
// point x = A - B depends on the size of the model. Same family as script 28
// (Q1 = x1*x3 - x2^2, Q2 = x2*x4 - x5^2, P = (1:1:1:1:1)), Q3 random with
// coefficients of absolute value <= BD and Q3(P) = 0.
SetQuitOnError(true); SetColumns(0); SetSeed(1);
QQ := Rationals(); P4<x1, x2, x3, x4, x5> := ProjectiveSpace(QQ, 4);
R := CoordinateRing(P4); g := 5; mons := [m : m in MonomialsOfDegree(R, 2)];
for BD in [3, 30, 300, 3000, 30000] do
    done := 0;
    while done lt 3 do
        co := [Random(-BD, BD) : m in mons]; co[#co] -:= &+co;
        Q3 := &+[co[i]*mons[i] : i in [1..#mons]];
        C := Curve(P4, [x1*x3 - x2^2, x2*x4 - x5^2, Q3]);
        if not IsIrreducible(C) or not IsNonsingular(C) or Genus(C) ne 5 then continue; end if;
        FF := FunctionField(C); P := Place(C![1, 1, 1, 1, 1]);
        H := Divisor(C, Scheme(P4, x1)); A := Divisor(C, Scheme(P4, x3)) div 2; B := Divisor(C, Scheme(P4, x4)) div 2;
        V, m := RiemannRochSpace(A - B + 2*H - (3*g - 4)*P);
        t := FF!(x2/x1) - 1;
        if Dimension(V) ne 1 or Valuation(t, P) ne 1 then continue; end if;
        psi := m(V.1)^2*FF!(x3/x4); ord := 6*g - 8;
        if Valuation(psi, P) ne ord then continue; end if;
        h := psi/t^ord; c0 := Evaluate(h, P); c1 := Evaluate((h - c0)/t, P);
        r := QQ!(c1/c0);
        printf "S29|BD %o (model %o bits): r numerator %o bits, denominator %o bits\n", BD, Ilog2(Max([Abs(c) : c in co]) + 1), Ilog2(Abs(Numerator(r)) + 1), Ilog2(Denominator(r));
        done +:= 1;
    end while;
end for;
printf "DONE|29_HEIGHT_SCAN [%o s]\n", Cputime();
quit;
