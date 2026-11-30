// D176, search for a function of small height on the torsion, exact testbed.
// Same curves as script 29 (same seed, same acceptance tests, so the same
// sequence of curves). For the rational 2-torsion point x = A - B and each
// curve, the heights of:
//  (a) r_j = c_(2k+1)/c_(2k) of f = s^2, s spanning H^0(x + j*K - k*P),
//      k = j*(2g-2) - g = 3, 11, 19, 27 for j = 1..4 (j = 2 is the map of
//      D174/D175). Tests how the height depends on the vanishing order at P.
//  (b) no base point: W_x = image of Sym^2 H^0(K + x) in H^0(2K) (dimension
//      10 in 12); Pluecker coordinates of its annihilator in the monomial
//      basis of H^0(2K) (primitive integer vector, largest entry), and one
//      ratio of two of them.
//  (c) no base point: T = trace(M1 * M0^-1), M_i = lambda_i(s_a s_b) for a
//      basis s_a of H^0(K + x) and two fixed functionals on H^0(2K).
SetQuitOnError(true); SetColumns(0); SetSeed(1);
QQ := Rationals(); ZZ := Integers(); P4<x1, x2, x3, x4, x5> := ProjectiveSpace(QQ, 4);
R := CoordinateRing(P4); g := 5; mons := [m : m in MonomialsOfDegree(R, 2)];
function B2(q) return <Ilog2(Abs(Numerator(q)) + 1), Ilog2(Denominator(q))>; end function;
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
        done +:= 1;
        printf "S30|BD %o curve %o (model %o bits)\n", BD, done, Ilog2(Max([Abs(c) : c in co]) + 1);
        // (a)
        for j in [1..4] do
            k := j*(2*g - 2) - g;
            Vj, mj := RiemannRochSpace(A - B + j*H - k*P);
            if Dimension(Vj) ne 1 then printf "S30|  (a) j = %o: dimension %o, skipped\n", j, Dimension(Vj); continue; end if;
            ps := mj(Vj.1)^2*FF!(x3/x4);
            if Valuation(ps, P) ne 2*k then printf "S30|  (a) j = %o: valuation %o, skipped\n", j, Valuation(ps, P); continue; end if;
            h := ps/t^(2*k); c0 := Evaluate(h, P); c1 := Evaluate((h - c0)/t, P);
            b := B2(QQ!(c1/c0));
            printf "S30|  (a) j = %o, order k = %o: r numerator %o bits, denominator %o bits [%o s]\n", j, k, b[1], b[2], Cputime();
        end for;
        // coordinates on H^0(2K) = L(2H) in a monomial basis
        V2, m2 := RiemannRochSpace(2*H);
        assert Dimension(V2) eq 12;
        rows := [Eltseq((FF!(mm/x1^2)) @@ m2) : mm in mons];
        sel := []; Mcur := Matrix(QQ, 0, 12, []);
        for i in [1..#mons] do
            Mnew := VerticalJoin(Mcur, Matrix(QQ, 1, 12, rows[i]));
            if Rank(Mnew) gt Nrows(Mcur) then Mcur := Mnew; Append(~sel, i); end if;
        end for;
        assert #sel eq 12; Binv := Mcur^-1;
        V1, m1 := RiemannRochSpace(A - B + H);
        assert Dimension(V1) eq 4;
        bas := [m1(V1.i) : i in [1..4]];
        // reduce the basis: its coordinates are not canonical, so only invariants are measured
        prodc := AssociativeArray();
        for a in [1..4] do for b in [a..4] do
            prodc[<a, b>] := Vector(QQ, Eltseq((bas[a]*bas[b]*FF!(x3/x4)) @@ m2))*Binv;
        end for; end for;
        // (b)
        W := Matrix(QQ, [Eltseq(prodc[<a, b>]) : b in [a..4], a in [1..4]]);
        if Rank(W) ne 10 then printf "S30|  (b) rank %o, skipped\n", Rank(W);
        else
            N := Basis(Kernel(Transpose(W)));       // annihilator, 2 x 12
            pl := [N[1][i]*N[2][j] - N[1][j]*N[2][i] : j in [i+1..12], i in [1..12]];
            d := LCM([Denominator(c) : c in pl]); pz := [ZZ!(d*c) : c in pl]; gg := GCD(pz); pz := [c div gg : c in pz];
            nz := [c : c in pz | c ne 0];
            b := B2(nz[2]/nz[1]);
            printf "S30|  (b) Pluecker point: largest coordinate %o bits (%o nonzero of 66); one ratio %o / %o bits\n", Max([Ilog2(Abs(c) + 1) : c in pz]), #nz, b[1], b[2];
        end if;
        // (c)
        l0 := Vector(QQ, [1 : i in [1..12]]); l1 := Vector(QQ, [(-1)^i*i : i in [1..12]]);
        M0 := Matrix(QQ, 4, 4, [InnerProduct(prodc[<Min(a, b), Max(a, b)>], l0) : b in [1..4], a in [1..4]]);
        M1 := Matrix(QQ, 4, 4, [InnerProduct(prodc[<Min(a, b), Max(a, b)>], l1) : b in [1..4], a in [1..4]]);
        if Determinant(M0) eq 0 then printf "S30|  (c) M0 singular, skipped\n";
        else
            b := B2(Trace(M1*M0^-1)); b2 := B2(Determinant(M1)/Determinant(M0));
            printf "S30|  (c) trace(M1 M0^-1): %o / %o bits; det(M1)/det(M0): %o / %o bits [%o s]\n", b[1], b[2], b2[1], b2[2], Cputime();
        end if;
    end while;
end for;
printf "DONE|30_CANDIDATES [%o s]\n", Cputime();
quit;
