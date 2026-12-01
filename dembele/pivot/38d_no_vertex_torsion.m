// D180, stage 1: Omega'_5 tensor Q has no element that vanishes at the
// generic point of C. Method: modulo a prime P at which Rel has full rank
// 1380, evaluate the 1680 generators e_k dx_i of Omega'_5 in the fibres
// (k^16 / <dq(Q)>, of dimension 2) at the points Q of C(F_P); the rank of
// the evaluation matrix is at most 300 = rank of Omega'_5, and rank 300
// modulo P implies that an integral element which is zero at the generic
// point over Q is torsion. With script 38c this gives E_abc = 0 in
// Omega'_5 tensor Q.
// Env P (default 673). Files: ring_in.m, exact_lists.m, cx_in.m (for a list
// of 105 quartic monomials).
SetQuitOnError(true); SetColumns(0); SetSeed(384);
p := 673; s := GetEnv("P"); if #s gt 0 then p := StringToInteger(s); end if;
load "exact_lists.m";
load "ring_in.m";
load "cx_in.m";
QQ := Rationals(); ZZ := Integers(); X := ir_X; n3 := 75; n4 := 105; k := GF(p);
function Prim(v) d := LCM([Denominator(QQ!c) : c in v]); w := [ZZ!(d*QQ!c) : c in v]; g := GCD(w); return [c div g : c in w]; end function;
quad := [Prim(Eltseq(r)) : r in rows];
function DQ(q, i)
    l := [ZZ | 0 : j in [1..16]];
    for t in [1..136] do
        if q[t] ne 0 then a := pairs[t][1]; b := pairs[t][2];
            if a eq i then l[b] +:= q[t]; end if;
            if b eq i then l[a] +:= q[t]; end if;
        end if;
    end for;
    return l;
end function;
DL := [[DQ(q, i) : i in [1..16]] : q in quad];
Rel := VerticalJoin([HorizontalJoin([&+[l[j]*X[3][j] : j in [1..16] | l[j] ne 0] + ZeroMatrix(ZZ, n3, n4) where l is DL[t][i] : i in [1..16]]) : t in [1..91]]);
Relp := ChangeRing(Rel, k); assert Rank(Relp) eq 1380;
function MonoVec(ex)
    vars := &cat[[i : j in [1..ex[i]]] : i in [1..16]];
    v := X[1][vars[1]][vars[2]];
    for j in [3..#vars] do v := v*X[j - 1][vars[j]]; end for;
    return v;
end function;
C105 := ChangeRing(Matrix(ZZ, [Eltseq(MonoVec(e)) : e in cx_exps4]), k); Cinv := C105^-1;
R := PolynomialRing(k, 16); P15 := ProjectiveSpace(R);
mon := [R.(pr[1])*R.(pr[2]) : pr in pairs];
polys := [&+[k!quad[i][t]*mon[t] : t in [1..136]] : i in [1..91]];
IC := ideal<R | polys>;
pointset := {};
for a in k do
    pointset join:= {Eltseq(x) : x in Points(Scheme(P15, IC + ideal<R | R.15 - a*R.16>))};
end for;
pointset join:= {Eltseq(x) : x in Points(Scheme(P15, IC + ideal<R | R.16>))};
points := Setseq(pointset);
printf "S38d|#C(F_%o) = %o [%o s]\n", p, #points, Cputime();
cols := [];
for pt in points do
    J := Matrix(k, 91, 16, [[&+[k!DL[t][i][j]*pt[j] : j in [1..16]] : i in [1..16]] : t in [1..91]]);
    N := KernelMatrix(Transpose(J));        // vectors v with J*v = 0
    assert Nrows(N) eq 2;
    ev := Vector(k, [&*[pt[i]^e[i] : i in [1..16]] : e in cx_exps4])*Transpose(Cinv);   // values of the basis of L_4 at pt
    for r in [1..2] do
        c := [k | 0 : j in [1..16*n4]];
        // generator e_kk dx_i has index (i-1)*n4 + kk, as in Rel
        for i in [1..16] do for kk in [1..n4] do c[(i - 1)*n4 + kk] := ev[kk]*N[r][i]; end for; end for;
        Append(~cols, c);
    end for;
end for;
Ev := Transpose(Matrix(k, cols));
printf "S38d|evaluation matrix %o x %o; Rel*Ev = 0: %o; rank %o (rank of Omega'_5: 300) [%o s]\n", Nrows(Ev), Ncols(Ev), IsZero(Relp*Ev), Rank(Ev), Cputime();
printf "DONE|38d [%o s]\n", Cputime();
quit;
