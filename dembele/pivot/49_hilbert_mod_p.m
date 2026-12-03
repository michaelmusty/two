// D181 (review of the written proof): for the primes at which a script
// computes on the scheme cut out by the 91 quadrics modulo p (3, 31, 673),
// that scheme is Proj(L/pL). Method: F_p[x]/(quadrics mod p) maps onto L/pL,
// whose Hilbert series is (1 + 14 t + 14 t^2 + t^3)/(1 - t)^2 (L_d is free of
// rank 30 d - 15 for d >= 2, 16 for d = 1). If the two Hilbert series are
// equal the map is an isomorphism. The quadrics are made primitive first,
// as in the other scripts.
// File: exact_lists.m (either model). Env PRIMES (default "3,31,673").
SetQuitOnError(true); SetColumns(0);
load "exact_lists.m";
QQ := Rationals(); ZZ := Integers();
s := GetEnv("PRIMES"); if #s eq 0 then s := "3,31,673"; end if;
primes := [StringToInteger(u) : u in Split(s, ",")];
function Prim(v) d := LCM([Denominator(QQ!c) : c in v]); w := [ZZ!(d*QQ!c) : c in v]; g := GCD(w); return [c div g : c in w]; end function;
quad := [Prim(Eltseq(r)) : r in rows];
PS<t> := FunctionField(QQ);
want := (1 + 14*t + 14*t^2 + t^3)/(1 - t)^2;
for p in primes do
    k := GF(p); R := PolynomialRing(k, 16, "grevlex");
    mon := [R.(pr[1])*R.(pr[2]) : pr in pairs];
    polys := [&+[k!q[j]*mon[j] : j in [1..136]] : q in quad];
    rk := Rank(Matrix(k, [[k!c : c in q] : q in quad]));
    Ip := ideal<R | polys>; Groebner(Ip);
    H := PS!HilbertSeries(Ip);
    printf "S49|p = %o: rank of the 91 quadrics mod p %o; Hilbert series equals (1+14t+14t^2+t^3)/(1-t)^2: %o; largest degree in the Groebner basis %o [%o s]\n", p, rk, H eq want, Max([TotalDegree(g) : g in GroebnerBasis(Ip)]), Cputime();
    assert rk eq 91 and H eq want;
end for;
print "DONE|49_HILBERT_MOD_P";
quit;
