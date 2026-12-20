// D186. Appended to the script 25 lift by build.py.
// M = 2K - 43P, D = K + 2P - D17, degree 15. V = H^0(D+M).
// Use the untwisted pencil (a,b) in M and the twisted pencil (A,B)
// in M+T. The lift gives their products G=A^2, H=A*B, J=B^2.
// All section computations are jets at P, with the forced order removed.
verify := GetEnv("VERIFY") eq "1";
more := Split(Read("results/c16_N2.m"), ";");
assert quad eq eval Split(more[1], "=")[2];
assert pairs4 eq eval Split(more[2], "=")[2];
assert c16_modulus eq eval Split(more[3], "=")[2];
morecs := eval Split(more[4], "=")[2];
recs cat:= morecs;
assert #recs eq 30;
function Jets(fs, start, len)
    return Matrix(ZN, [[Coefficient(f, i) : i in [start..start+len-1]] : f in fs]);
end function;
function SectionBasis(fs, expected, vanish, prec)
    R := Jets(fs, 0, PT);
    U := BasisN(R);
    assert Nrows(U) eq expected;
    B := KerN(ColumnSubmatrix(U,1,vanish))*U;
    assert Nrows(B) eq expected-vanish;
    return [PZ!Eltseq(r) : r in Rows(ColumnSubmatrix(B,vanish+1,prec))];
end function;
ab := SectionBasis(s2,45,43,84);
a := ab[1]; b := ab[2];
mon := [Trunc(xpol[t[1]]*xpol[t[2]]) : t in pairs];
dq := [&+[(ZN!r[i])*mon[i] : i in [1..136]] : r in D17_extra_rows];
// Build 58 independent cubics through D17. The rank is bounded by
// h^0(3K - D17) = 58 over Q. Stop when reduction already reaches it.
cubs := [];
for z in xpol do
    cubs cat:= [Trunc(q*z) : q in dq];
    if Rank(Red(Jets(cubs,0,PT))) eq 58 then break; end if;
end for;
Vs := SectionBasis(cubs,58,41,84);
assert #Vs eq 17;
// Explicit block order independent of the host's comprehension order.
W2 := [a*v : v in Vs] cat [b*v : v in Vs];
W3 := [a^2*v : v in Vs] cat [a*b*v : v in Vs] cat [b^2*v : v in Vs];
assert Rank(Red(Jets(W2,0,50))) eq 34;
Z3 := Jets(W3,0,67);
pc := PivCols(Red(Z3)); assert #pc eq 51;
Z3inv := InvN(Cols_(Z3,pc));
LV := Level(N); W := LV[3]; PW := LV[4];
function EncW(u) return WSeqL(u,LV); end function;
function Mod31(u) return K![Fp!c : c in EncW(u)]; end function;
function UnInv(u)
    w := Mod31(u); assert w ne 0;
    v := ToL([ZZ!c : c in Eltseq(w^-1)],LV); e := 1;
    while e lt N do v *:= 2-u*v; e *:= 2; end while;
    assert u*v eq 1; return v;
end function;
function KMat(A)
    return Matrix(K,Nrows(A),Ncols(A),[Mod31(u) : u in Eltseq(A)]);
end function;
function DetW(A)
    n := Nrows(A); assert n eq Ncols(A);
    d := W!1;
    for i in [1..n] do
        j := i;
        while j le n and Mod31(A[j,i]) eq 0 do j +:= 1; end while;
        assert j le n;
        if j ne i then SwapRows(~A,i,j); d := -d; end if;
        d *:= A[i,i];
        if i lt n then
            c := UnInv(A[i,i]);
            for j in [i+1..n] do AddRow(~A,-A[j,i]*c,i,j); end for;
        end if;
    end for;
    return d;
end function;
// Left kernel over W. Lift the inverse of the minor by Newton.
function Relations(A)
    Ak := KMat(A); I := IndRows(Ak); assert #I eq 51;
    J := PivCols(Rows_(Ak,I));
    Z := [i : i in [1..68] | not i in I];
    M := Cols_(Rows_(A,I),J);
    Mki := KMat(M)^-1;
    Y := Matrix(W,51,51,[ToL([ZZ!c : c in Eltseq(u)],LV) : u in Eltseq(Mki)]);
    e := 1;
    while e lt N do Y := Y*(ScalarMatrix(W,51,2)-M*Y); e *:= 2; end while;
    R := HorizontalJoin(-Cols_(Rows_(A,Z),J)*Y,IdentityMatrix(W,17));
    ords := I cat Z;
    R := Cols_(R,[Position(ords,i) : i in [1..68]]);
    assert IsZero(R*A); return R;
end function;
function WP(f)
    return PW![W!c : c in Coefficients(f)];
end function;
W2p := [WP(f) : f in W2]; Vp := [WP(f) : f in Vs];
function CoefMat(fs, n)
    return Matrix(W,[[Coefficient(f,i) : i in [0..n-1]] : f in fs]);
end function;
function Weil(G,H,J)
    // J*U = H*V characterizes U=A*s, V=B*s for s in H^0(D+M+T).
    R := Relations(CoefMat([J*w : w in W2p] cat [-H*w : w in W2p],84));
    assert IsZero(R*CoefMat([H*w : w in W2p] cat [-G*w : w in W2p],84));
    U := ColumnSubmatrix(R,1,34); V := ColumnSubmatrix(R,35,34);
    // C gives B^2*Vs in the basis (a^2,ab,b^2)*Vs.
    P3 := CoefMat([J*v : v in Vp],67);
    C := Cols_(P3,pc)*ChangeRing(Z3inv,W);
    assert C*ChangeRing(Z3,W) eq P3;
    Z := ZeroMatrix(W,17,17);
    Q := VerticalJoin(VerticalJoin(HorizontalJoin(U,Z),HorizontalJoin(Z,U)),C);
    d := DetW(VerticalJoin(U,V));
    e := DetW(ColumnSubmatrix(V,18,17));
    return (e*UnInv(d))^2*DetW(Q)*UnInv(DetW(ColumnSubmatrix(C,35,17)));
end function;
aw := WP(a); bw := WP(b);
assert Weil(aw^2,aw*bw,bw^2) eq 1;
printf "S50|N=%o untwisted dimensions 2,17,34,51; U_0=1 [%o s]\n",N,Cputime();
for ri in [FIRST..Min(LAST,30)] do
    rec := recs[ri]; G,H,J,tm := LiftRecord(rec,LV);
    assert &and[Coefficient(G*J-H^2,i) eq 0 : i in [0..66]];
    G *:= PW.1^2; H *:= PW.1;
    assert &and[Coefficient(G*J-H^2,i) eq 0 : i in [0..68]];
    val := Weil(G,H,J);
    if verify then
        // (A,B) -> (A+B,A+2B) and a change of the trivialization of 2T.
        assert Weil(3*(G+2*H+J),3*(G+3*H+2*J),3*(G+4*H+4*J)) eq val;
    end if;
    printf "S50|%o,%o lift %o s, pencil check %o [%o s]\n",rec[1],rec[2],tm,verify,Cputime();
    printf "VALUE|%o|%o|%o|%o\n",N,rec[1],rec[2],EncW(val);
end for;
print "DONE|50_C_WEIL";
quit;
