// D174, package 6: recognition per Frobenius orbit over F. Under the Hecke
// structure assumed in D174 each N_i is 2-dimensional over F_16 and the image
// of G_F on it is dihedral of order 34 containing Frobenius at 31 (order 17);
// the reflection fixes every C_17-orbit, so each of the 30 Frobenius orbits
// is a G_F-orbit and its degree-17 polynomial has coefficients in F. For each
// record of script 25: e_k of the 17 conjugates of r_j = c_(88+j)/c_88, then
// lattices with numerators in Z[b] (b a root of the octic in Z_31, all 8
// roots tried) and one denominator in Z: random level M^(n/(8n+1)).
// Env: PREC, LIST, KMAX, SET (0, 1 or 2).
SetQuitOnError(true); SetColumns(0);
started := Cputime();
N := StringToInteger(GetEnv("PREC")); KMAX := StringToInteger(GetEnv("KMAX")); SET := StringToInteger(GetEnv("SET"));
p := 31; Fp := GF(p); ZN := Integers(p^N); ZZ := Integers(); AEXT := 17; K := GF(p, AEXT);
phiZ := PolynomialRing(ZZ)![ZZ!c : c in Coefficients(DefiningPolynomial(K))];
PWZ<yy> := PolynomialRing(ZN);
WQ<om> := quo<PWZ | PWZ!phiZ>;
function WElt(seq) return WQ!(PWZ!seq); end function;
function WSeq(x) s := Coefficients(PWZ!x); return [ZN!c : c in s] cat [ZN!0 : i in [#s+1..AEXT]]; end function;
trs := [ZN!0 : i in [1..AEXT]]; pw := WQ!1;
// traces of om^i from the regular representation
for i in [0..AEXT-1] do
    trs[i+1] := &+[WSeq(pw*om^j)[j+1] : j in [0..AEXT-1]]; pw *:= om;
end for;
function WTrace(x) s := WSeq(x); return &+[s[i]*trs[i] : i in [1..AEXT]]; end function;
function WInv(x)
    xk := K![Fp!(ZZ!c) : c in WSeq(x)];
    assert xk ne 0;
    y := WElt([ZZ!c : c in Eltseq(xk^-1)]); e := 1;
    while e lt N do y := y*(2 - x*y); e *:= 2; end while;
    assert x*y eq 1;
    return y;
end function;
NR := 5; M := p^N;
function Newt(ps)
    e := [ZN!1];
    for k in [1..KMAX] do
        Append(~e, (ZN!k)^-1 * &+[(-1)^(i-1)*e[k-i+1]*ps[i] : i in [1..k]]);
    end for;
    return [ZZ!e[k+1] : k in [1..KMAX]];
end function;
orbs := [* *]; seen := {};
for fn in Split(GetEnv("LIST"), ",") do
    body := Read(fn);
    i0 := Position(body, "\n<");
    if i0 eq 0 then continue; end if;
    i0 +:= 1;
    j0 := #body; while body[j0] ne ">" do j0 -:= 1; end while;
    for rec in eval ("[* " cat body[i0..j0] cat " *]") do
        if SET ne 0 and rec[1] ne SET then continue; end if;
        assert not <rec[1], rec[2]> in seen; Include(~seen, <rec[1], rec[2]>);
        ci := WInv(WElt(rec[3][1])); es := [];
        for j in [1..NR] do
            r := WElt(rec[3][j+1])*ci; rp := WQ!1; ps := [];
            for k in [1..KMAX] do rp *:= r; Append(~ps, WTrace(rp)); end for;
            Append(~es, Newt(ps));
        end for;
        Append(~orbs, <rec[1], rec[2], es>);
    end for;
end for;
printf "S27|SET %o: orbits %o; N = %o [%o s]\n", SET, #orbs, N, Cputime(started);
bitsM := Log(2, M);
function Bits(v) return Max([Ilog2(Abs(c) + 1) : c in Eltseq(v)]); end function;
procedure Report(tag, L, rnd)
    v := L[1]; b := Bits(v);
    printf "S27|%o: shortest vector max bits %o, denominator bits %o (random: %o)%o [%o s]\n", tag, b, Ilog2(Abs(v[Ncols(L)]) + 1), Round(rnd),
        (b lt rnd - 40 and v[Ncols(L)] ne 0) select " BELOW RANDOM" else "", Cputime(started);
    if b lt rnd - 40 and v[Ncols(L)] ne 0 then printf "S27VEC|%o|%o\n", tag, Eltseq(v); end if;
end procedure;
function LatQ(vs)
    n := #vs;
    B := [[i eq j select M else 0 : j in [1..n+1]] : i in [1..n]] cat [vs cat [1]];
    return LLL(Matrix(ZZ, B));
end function;
// numerators in Z + Z*w_1 + ... + Z*w_d (ws = p-adic values of w_1..w_d), denominator in Z
function LatW(vs, ws)
    n := #vs; d := #ws; dim := n*(d+1) + 1; B := [];
    for i in [1..n] do
        row := [0 : c in [1..dim]]; row[i] := M; Append(~B, row);
        for m in [1..d] do
            row := [0 : c in [1..dim]]; row[i] := -ws[m] mod M; row[n + (m-1)*n + i] := 1; Append(~B, row);
        end for;
    end for;
    Append(~B, vs cat [0 : c in [1..n*d]] cat [1]);
    return LLL(Matrix(ZZ, B));
end function;
P8<x> := PolynomialRing(ZZ); oct := x^8 - 8*x^6 + 20*x^4 - 16*x^2 + 2;
roots8 := [];
for rt in Roots(PolynomialRing(Fp)!oct) do
    b := ZN!(ZZ!rt[1]); e := 1;
    while e lt N do b := b - Evaluate(oct, b)*(Evaluate(Derivative(oct), b))^-1; e *:= 2; end while;
    assert Evaluate(oct, b) eq 0; Append(~roots8, b);
end for;
assert #roots8 eq 8;
s2 := ZZ!(roots8[1]^4 - 4*roots8[1]^2 + 2);
for o in orbs do
    es := o[3];
    sets := [* <"e_1 of ratio 1", [es[1][1]]>, <"e_1 of ratios 1..5", [es[j][1] : j in [1..NR]]>, <Sprintf("e_1..e_%o of ratio 1", KMAX), es[1]> *];
    for s in sets do
        n := #s[2];
        for ib in [1..8] do
            Report(Sprintf("orbit (%o,%o), F embedding %o, %o (n = %o)", o[1], o[2], ib, s[1], n), LatW(s[2], [ZZ!(roots8[ib]^m) : m in [1..7]]), bitsM*n/(8*n+1));
        end for;
    end for;
end for;
printf "DONE|27_C_RECOGNIZE_ORBITS [%o s]\n", Cputime(started);
quit;
