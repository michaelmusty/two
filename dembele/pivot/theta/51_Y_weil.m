// D186. One point of V_b in characteristic 673, using scripts 07, 12, 16.
// Run in prec_5. Only reductions modulo p are used.
SetQuitOnError(true); SetColumns(0); SetSeed(186);
t0 := Cputime();
load "exact_lists.m";
load "ymodel_in.m";
load "ly_in.m";
p := ly_p; assert p eq 673 and ym_p eq p;
k := GF(p); K := GF(p,17);
fibs := ly_fibs; nf := #fibs; assert nf eq 116;
fc := &cat fibs; assert #SequenceToSet(fc) eq 3*nf;
Y44 := Matrix(k,ly_G44);
assert &+[Integers()!c : c in Eltseq(Y44)] eq 15772820;
Y := Matrix(k,[[v[j] : j in fc] : v in Rows(Y44)]);
L := Matrix(k,ly_Lfib); jets := Matrix(k,ly_Laur);
X := Transpose(Matrix(k,[ym_points[ly_good[f[1]]][1..16] : f in fibs]));
assert Rank(Y) eq 69 and Rank(L) eq 29 and Rank(X) eq 16;
function Scale(A,v)
    return Matrix(BaseRing(A),[[r[i]*v[i] : i in [1..Ncols(A)]] : r in Rows(A)]);
end function;
function Prod(a,b)
    return Vector(BaseRing(a),[a[j]*b[j] : j in [1..#Eltseq(a)]]);
end function;
function Stack(A,B,C)
    return VerticalJoin(VerticalJoin(A,B),C);
end function;
function Pull(v)
    return Vector(k,[v[(j+2) div 3] : j in [1..3*nf]]);
end function;
function Full(A)
    for i in [1..100] do
        v := Random(RowSpace(A));
        if 0 notin Eltseq(v) then return v; end if;
    end for;
    error "Could not avoid the evaluation points";
end function;
function Check(A,r,name)
    printf "S51|%o rank %o, expected %o\n",name,Rank(A),r;
    assert Rank(A) eq r;
    return Matrix(Basis(RowSpace(A)));
end function;
// The products are sections of a bundle of known h^0. Rank is a
// lower bound, so enough independent products suffice.
function SpanProducts(A,B,r,name)
    W := RowSpace(Scale(B,Random(RowSpace(A))));
    for i in [1..20] do
        if Dimension(W) ge r then break; end if;
        W +:= RowSpace(Scale(B,Random(RowSpace(A))));
    end for;
    return Check(Matrix(Basis(W)),r,name);
end function;
function Equations(A)
    return Transpose(Matrix(Basis(Nullspace(Transpose(A)))));
end function;
function QuotSpace(V,A,B,r,name)
    eqs := Equations(B);
    for a in Rows(A) do
        M := Scale(V,a)*eqs;
        if not IsZero(M) then
            assert Rank(M) lt Nrows(M);
            V := Matrix(Basis(Nullspace(M)))*V;
        end if;
    end for;
    return Check(V,r,name);
end function;
// P = P32, Z = D17, R = reduced preimage of the degree-nine B3.
// D = pi^*(K_C + 2P - Z) + 2R, M = pi^*(22P).
// D+M = pi^*(L0) - R, where L0 = K_C + 24P - Z + B3.
L20 := Check(Matrix(Basis(Nullspace(ColumnSubmatrix(jets,1,24))))*L,5,"20P");
L22 := Check(Matrix(Basis(Nullspace(ColumnSubmatrix(jets,1,22))))*L,7,"22P");
L64 := SpanProducts(L,L20,49,"64P");
L88 := SpanProducts(L,L,73,"88P");
Y88 := SpanProducts(Y,Y,201,"pullback 88P");
KB := Check(Matrix(k,B3_linear_rows)*X,7,"K-B3");
X2 := Matrix([Prod(X[t[1]],X[t[2]]) : t in pairs]);
assert IsZero(Matrix(k,rows)*X2);
QZ := Check(Matrix(k,D17_extra_rows)*X2,28,"2K-Z");
E := SpanProducts(L64,KB,70,"64P+K-B3");
Ep := SpanProducts(L64,X,79,"64P+K");
q := Full(QZ);
U := QuotSpace(E,QZ,Scale(E,q),27,"88P-L0");
Up := QuotSpace(Ep,QZ,Scale(Ep,q),36,"88P-L0+B3");
u := Full(U);
assert u in RowSpace(Up);
// The common evaluation factor u/q cancels everywhere below.
Sbig := QuotSpace(Y88,Matrix([Pull(v) : v in Rows(U)]),
                  Scale(Y88,Pull(u)),75,"pullback L0");
T0 := QuotSpace(L88,Up,Scale(L88,u),22,"L0-B3");
// Trace on complete fibres. At total ramification this tests
// vanishing at R because the residue trace there is 3 times evaluation.
tr := Matrix(k,[[v[3*i-2]+v[3*i-1]+v[3*i] : i in [1..nf]] : v in Rows(Sbig)]);
S := Check(Matrix(Basis(Nullspace(tr*Equations(T0))))*Sbig,66,"D+M");
a := Pull(Full(L22)); b := Pull(Full(L22));
aa := Prod(a,a); ab := Prod(a,b); bb := Prod(b,b);
W2 := VerticalJoin(Scale(S,a),Scale(S,b));
W3 := Stack(Scale(S,aa),Scale(S,ab),Scale(S,bb));
printf "S51|untwisted ranks %o %o [%o s]\n",Rank(W2),Rank(W3),Cputime(t0);
assert Rank(W2) eq 132 and Rank(W3) eq 198;
// A right inverse over k for the 198 coordinates.
right := Solution(Transpose(W3),IdentityMatrix(k,198));
assert W3*Transpose(right) eq IdentityMatrix(k,198);
function Weil(G,H,J)
    F := BaseRing(G); t := Cputime();
    assert Prod(G,J) eq Prod(H,H);
    W := ChangeRing(W2,F);
    rel := Matrix(Basis(Nullspace(VerticalJoin(Scale(W,J),-Scale(W,H)))));
    assert Nrows(rel) eq 66;
    assert IsZero(rel*VerticalJoin(Scale(W,H),-Scale(W,G)));
    U := ColumnSubmatrix(rel,1,132); V := ColumnSubmatrix(rel,133,132);
    JS := Scale(ChangeRing(S,F),J);
    C := JS*ChangeRing(Transpose(right),F);
    assert C*ChangeRing(W3,F) eq JS;
    t1 := Cputime(t);
    Z := ZeroMatrix(F,66,66);
    Q := Stack(HorizontalJoin(U,Z),HorizontalJoin(Z,U),C);
    d := Determinant(VerticalJoin(U,V));
    e := Determinant(ColumnSubmatrix(V,67,66));
    c := Determinant(ColumnSubmatrix(C,133,66));
    assert c*d ne 0;
    w := (e/d)^2*Determinant(Q)/c;
    printf "S51|relations and coordinates %o s, total %o s\n",t1,Cputime(t);
    return w;
end function;
assert Weil(aa,ab,bb) eq 1;
print "S51|U_0=1";
body := Read("../../pivot_tors/vb_0.txt");
i0 := Position(body,"<"); j0 := Position(body,">");
rec := eval body[i0..j0];
assert rec[1] eq 1 and rec[2] eq 0;
function DecKE(c)
    s := Intseq(c,p); s cat:= [0 : j in [#s+1..17]];
    return K!s;
end function;
co := Matrix(K,[[DecKE(c) : c in rec[3][i]] : i in [1,2,4]]);
gv := co*ChangeRing(Y,K);
G := gv[1]; H := gv[2]; J := gv[3];
w := Weil(G,H,J);
printf "S51|modulus %o\n", [Integers()!c : c in Coefficients(DefiningPolynomial(K))];
printf "VALUE|673|1|0|%o\n", [Integers()!c : c in Eltseq(w)];
assert w ne 0 and Frobenius(w) ne w;
assert Weil(3*(G+2*H+J),3*(G+3*H+2*J),3*(G+4*H+4*J)) eq w;
function Fr(v) return Vector(K,[Frobenius(c) : c in Eltseq(v)]); end function;
assert Weil(Fr(G),Fr(H),Fr(J)) eq Frobenius(w);
printf "S51|pencil, scaling and Frobenius passed [%o s]\n",Cputime(t0);
print "DONE|51_Y_WEIL";
quit;
