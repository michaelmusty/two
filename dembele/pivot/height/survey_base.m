// Base-curve determinant survey for dK - aZ - bB - eE - jP.
// Generate ring4.m with script 37 at DMAX=4 in the same directory.
SetQuitOnError(true); SetColumns(0); SetSeed(217);
load "raw.m"; rawVer := veronese_section_rows;
load "exact_lists.m";
load "ring4.m";
ZZ := Integers(); QQ := Rationals();
function Prim(v)
    d := LCM([Denominator(QQ!c) : c in v]);
    w := [ZZ!(d*QQ!c) : c in v];
    g := GCD(w);
    return [c div g : c in w];
end function;
A := Matrix(ZZ, [Prim(Eltseq(r)) : r in rows]);
pt := Vector(ZZ, Prim(Eltseq(P32_coordinates)));
function Tensor(v, w)
    return Vector(BaseRing(v), [v[t[1]]*w[t[2]] : t in pairs]);
end function;
function Diff(v, w)
    return Tensor(v,w)+Tensor(w,v);
end function;
E := IdentityMatrix(ZZ,16);
J := Matrix([Eltseq(Diff(pt,x)*Transpose(A)) : x in Rows(E)]);
T := KernelMatrix(J); assert Nrows(T) eq 2 and ElementaryDivisors(T) eq [1,1];
c := Solution(T,pt);
g,a,b := Xgcd(c[1],c[2]); assert g eq 1;
v := -b*T[1]+a*T[2];
function Ext(a,M)
    return &+[a[i]*M[i] : i in [1..16] | a[i] ne 0];
end function;
function Mul2(q)
    return &+[q[t]*(ir_X[2][pairs[t][1]]*ir_X[3][pairs[t][2]]) : t in [1..136] | q[t] ne 0];
end function;
// Use one modular minor for speed. Check the kernel on all rows over Z.
function Small(U)
    X := ChangeRing(U,GF(1000003));
    Q := EchelonForm(Transpose(X));
    keep := [Min([i : i in [1..Ncols(Q)] | v[i] ne 0]):v in Rows(Q) | not IsZero(v)];
    M := Matrix([U[k]:k in keep]);
    K := KernelMatrix(Transpose(M));
    assert IsZero(U*Transpose(K));
    return LLL(KernelMatrix(Transpose(K)));
end function;
function Cut(M)
    return Transpose(LLL(KernelMatrix(Transpose(M))));
end function;
function Down(S,d)
    R := Cut(S);
    F := HorizontalJoin([ir_X[d][i]*R : i in [1..16]]);
    return LLL(KernelMatrix(F));
end function;
function Up(S,d)
    return Small(VerticalJoin([S*ir_X[d][i] : i in [1..16]]));
end function;
function Multiply2(S,W)
    X := Solution(Transpose(ir_N2),W);
    return Small(VerticalJoin([S*Mul2(x): x in Rows(X)]));
end function;
function Product1(S,W,d)
    return Small(VerticalJoin([S*Ext(x,ir_X[d]) : x in Rows(W)]));
end function;
Z1 := Small(Matrix(ZZ,[Prim(r):r in D17_extra_rows])*Transpose(ir_N2));
B := Small(Matrix(ZZ,B3_linear_rows));
function Mon(v,w)
    return [t[1] eq t[2] select v[t[1]]*w[t[2]] else v[t[1]]*w[t[2]]+v[t[2]]*w[t[1]] : t in pairs];
end function;
// Move the Veronese coordinates from the original model to the odd-prime model.
function GetE(v)
    M := ChangeRing(change_of_basis,QQ)^-1;
    co := Matrix(QQ,[Mon(M[x[1]],M[x[2]]):x in pairs]);
    ff := [Vector(ZZ,Prim(Eltseq(Vector(QQ,v[i])*co))) : i in [1..3]];
    K := IdentityMatrix(ZZ,45);
    for i in [2,3] do
        F := VerticalJoin(K*Mul2(ff[i]),-Mul2(ff[1]));
        K := ColumnSubmatrix(KernelMatrix(F),1,Nrows(K))*K;
    end for;
    return Small(K);
end function;
EQ := GetE(rawVer);
printf "Generators %o %o %o [%o]\n",Nrows(Z1),Nrows(B),Nrows(EQ),Cputime();
assert Nrows(Z1) eq 28 and Nrows(B) eq 7 and Nrows(EQ) eq 27;
ZZ4 := Multiply2(Z1,Z1);
Z22 := Down(Down(ZZ4,3),2);
printf "double Z %o\n",Nrows(Z22);
Z4 := [*Up(Up(Z1,2),3),ZZ4,Multiply2(Z1,Z22),Multiply2(Z22,Z22)*];
assert Nrows(Z22) eq 11;
B4 := [*Up(Up(Up(B,1),2),3)*];
for i in [2..8] do
    S := Down(B4[#B4],3);
    V := Product1(S,B,3);
    printf "power %o B %o [%o]\n",i,Nrows(V),Cputime();
    assert Nrows(V) eq 105-9*i;
    Append(~B4,V);
end for;
E4 := [*Up(Up(EQ,2),3)*];
printf "spaces %o %o %o [%o]\n",[Nrows(t) :t in Z4],[Nrows(t) :t in B4],Nrows(E4[1]),Cputime();


// Extend the primitive tangent vector without introducing odd denominators.
function JetSeries(n)
    pad := Transpose(Solution(Transpose(T),IdentityMatrix(ZZ,2)));
    assert T*pad eq IdentityMatrix(ZZ,2);
    H := HorizontalJoin(J,pad);
    xy := [ChangeRing(pt,QQ),ChangeRing(v,QQ)];
    for j in [2..n-1] do
        f := &+[Tensor(xy[i+1],xy[j-i+1]) : i in [1..j-1]];
        rhs := -f*Transpose(ChangeRing(A,QQ));
        w := Solution(ChangeRing(H,QQ),Vector(QQ,Eltseq(rhs) cat [0,0]));
        Append(~xy,w);
    end for;
    return Matrix(xy);
end function;
function JetTables(n)
    xy := JetSeries(n);
    tabs := [*xy*];
    for d in [1..3] do
        V := ChangeRing(VerticalJoin(ir_X[d]),QQ);
        E := EchelonForm(Transpose(ChangeRing(VerticalJoin(ir_X[d]),GF(1000003))));
        piv := [Min([i : i in [1..Ncols(E)] | w[i] ne 0]) : w in Rows(E)];
        M := Matrix([V[i]:i in piv]);
        last := tabs[d];
        a := Ncols(last);
        W := Matrix(QQ,[[&+[xy[h+1,1+(i-1) div a]*last[j-h,1+(i-1) mod a] : h in [0..j-1]] : i in piv] : j in [1..n]]);
        L := Transpose(M^-1*Transpose(W));
        // Check the full convolution for each coordinate.
        for k in [1..16] do
            C := Matrix(QQ,[[j le h select xy[h-j+1,k] else 0 : j in [1..n]] : h in [1..n]]);
            assert L*Transpose(ChangeRing(ir_X[d][k],QQ)) eq C*last;
        end for;
        assert Denominator(L) eq 2^Valuation(Denominator(L),2);
        Append(~tabs,L);
        printf "JETS|%o|%o|%o [%o]\n",d+1,n,Ilog2(Denominator(L)),Cputime();
    end for;
    return tabs;
end function;

function Components(LL,n,d)
    F := [*IdentityMatrix(ZZ,30*d-15)*];
    for j in [1..Min(#LL,(30*d-15) div n)] do
        V := LL[j];
        for r := 3 to d by -1 do V := Down(V,r); end for;
        printf "Power|%o|%o|%o|%o [%o]\n",d,n,j,Nrows(V),Cputime();
        assert Nrows(V) eq 30*d-15-j*n;
        Append(~F,V);
    end for;
    return F;
end function;
function Odd(x)
    if x eq 0 then return 0; end if;
    return Abs(x) div (2^Valuation(x,2)*3^Valuation(x,3));
end function;
procedure Survey(d,Z4,B4,E4,L)
    n := 30*d-15;
    Z := Components(Z4,17,d); B := Components(B4,9,d); F := Components(E4,18,d);
    printf "lengths|%o|%o|%o|%o\n",d,#Z,#B,#F;
    W := [*ZeroMatrix(ZZ,n,0)*];
    for i in [1..Nrows(L)] do
        M := RowSubmatrix(L,1,i);
        Append(~W,Transpose(LLL(ChangeRing(Denominator(M)*M,ZZ))));
    end for;
    ZX := [*Cut(t):t in Z*]; BX := [*Cut(t):t in B*]; FX := [*Cut(t):t in F*];
    for a in [0..#Z-1], b in [0..#B-1], e in [0..#F-1] do
        j := n-17*a-9*b-18*e;
        if j lt 0 or j gt Nrows(L) then continue; end if;
        J0 := HorizontalJoin(HorizontalJoin(ZX[a+1],BX[b+1]),HorizontalJoin(FX[e+1],W[j+1]));
        assert Ncols(J0) eq n;
        if d eq 2 and b eq 5 then
            // H^0(2K-5B) has rank zero over Q. Recover the index
            // of the restriction using multiplication into degree three.
            R := Cut(Down(B4[5],3)); assert Ncols(R) eq 45;
            M := HorizontalJoin([ir_X[2][i]*R : i in [1..16]]);
            v := Odd(Determinant(RowSubmatrix(HermiteForm(Transpose(M)),1,45)));
        else
            v := Odd(Determinant(J0));
        end if;
        assert v gt 0;
        if <d,a,b,e> eq <2,1,3,0> then assert v eq 7*29*3023*3821; end if;
        printf "BASE|%o|%o|%o|%o|%o|%o\n",d,a,b,e,j,v;
    end for;
end procedure;

L := JetTables(24);
for d in [2..4] do Survey(d,Z4,B4,E4,L[d]); end for;
print "DONE|BASE";
quit;
