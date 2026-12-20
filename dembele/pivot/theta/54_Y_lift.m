// D186. After the Newton step of script 17, before the third section.
// Use all three points on each of the 116 split fibres, as in script 51.
load "ymodel_in.m";
load "exact_lists.m";
// LiftC of script 16 fixes a rational parameter. All C-points are rational,
// so any auxiliary unramified quadratic extension gives the same lifts.
st_p := 673; st_modulus := [-5,0,1];
load "padic_points.m";
assert N le ly_N and p eq ly_p and ym_p eq p and NF eq 116;
fc := &cat fibs;
pts := [];
for f in fibs do
    z := ym_points[ly_good[f[1]]][1..16];
    assert &and[c lt p : c in z];
    ok,xp := LiftC([k4!(Fp!c) : c in z]); assert ok;
    Append(~pts,xp);
end for;
XC := RatMatrix(pts);
function Full(A)
    for i in [1..100] do
        v := RandSec(A);
        if 0 notin Eltseq(Red(Matrix(v))) then return v; end if;
    end for;
    error "Could not avoid evaluation points";
end function;
function Pull(v)
    return Vector(ZN,[v[(j+2) div 3] : j in [1..3*NF]]);
end function;
function Prod(a,b) return ScaleP(Matrix(a),b)[1]; end function;
L20 := KerN(ColumnSubmatrix(LaurN,1,24))*LfibN;
L22 := KerN(ColumnSubmatrix(LaurN,1,22))*LfibN;
assert Nrows(L20) eq 5 and Nrows(L22) eq 7;
L64 := ProductP(LfibN,L20,49);
L88 := ProductP(LfibN,LfibN,73);
Y44 := Cols_(G44N,fc);
Y88 := ProductP(Y44,Y44,201);
KB := Matrix(ZN,B3_linear_rows)*XC;
X2 := Matrix([Prod(XC[t[1]],XC[t[2]]) : t in pairs]);
assert IsZero(Matrix(ZN,rows)*X2);
QZ := Matrix(ZN,D17_extra_rows)*X2;
assert Rank(Red(KB)) eq 7 and Rank(Red(QZ)) eq 28;
E := ProductP(L64,KB,70); Ep := ProductP(L64,XC,79);
q := Full(QZ);
Ux := QuotP(QZ,ScaleP(E,q),E,27);
Uxplus := QuotP(QZ,ScaleP(Ep,q),Ep,36);
u := Full(Ux);
assert SolN(Uxplus,Matrix(u))*Uxplus eq Matrix(u);
Sbig := QuotP(Matrix([Pull(v) : v in Rows(Ux)]),ScaleP(Y88,Pull(u)),Y88,75);
T0 := QuotP(Uxplus,ScaleP(L88,u),L88,22);
tr := Matrix(ZN,[[v[3*i-2]+v[3*i-1]+v[3*i] : i in [1..NF]] : v in Rows(Sbig)]);
S := KerN(tr*Transpose(KerN(Transpose(T0))))*Sbig;
assert Rank(Red(S)) eq 66 and Nrows(S) eq 66;
a := Pull(Full(L22)); b := Pull(Full(L22));
W2 := VerticalJoin(ScaleP(S,a),ScaleP(S,b));
W3 := VerticalJoin(VerticalJoin(ScaleP(S,Prod(a,a)),ScaleP(S,Prod(a,b))),ScaleP(S,Prod(b,b)));
// J=B^2 has two forced zeros on the second fibre. Exclude that fibre.
keep := [i : i in [1..3*NF] | i lt 4 or i gt 6];
pc := [keep[i] : i in PivCols(Red(Cols_(W2,keep)))]; assert #pc eq 132;
pc3 := PivCols(Red(W3)); assert #pc3 eq 198;
W2inv := InvN(Cols_(W2,pc)); W3inv := InvN(Cols_(W3,pc3));
R2 := W2inv*W2;
printf "S54|N=%o untwisted 66,132,198 [%o s]\n",N,Cputime(started);
function InvW(A)
    X := WFromField(WToField(A)^-1,Integers(p)); e := 1;
    while e lt N do
        e := Min(N,2*e); Re := Integers(p^e);
        X := WInvStep(WRing(A,Re),WRing(X,Re));
    end while;
    return WRing(X,ZN);
end function;
function Wt(A) return [Transpose(M) : M in A]; end function;
function WScale(A,v)
    // Scale columns of a W-matrix by a row of W-values.
    r := Nrows(A[1]); c := Ncols(A[1]);
    u := [Matrix(ZN,1,r*c,Eltseq(M)) : M in A];
    w := [Matrix(ZN,1,r*c,&cat[Eltseq(M) : j in [1..r]]) : M in v];
    return [Matrix(ZN,r,c,Eltseq(M)) : M in WHad(u,w)];
end function;
function Coordinates(G,H,J)
    // On 132 pivot points u = v*(H/J). Extend by interpolation and
    // impose Ju-Hv=0 everywhere. The remaining equation matrix has rank 66.
    r := WHad(WCols(H,pc),WInvVec(WCols(J,pc)));
    rJ := WMul(Wt(r),J);
    M := [Matrix(ZN,132,3*NF,[(rJ[s][i,j]-H[s][1,j])*R2[i,j]
                    : j in [1..3*NF], i in [1..132]]) : s in [1..WD]];
    Mk := WToField(M); I := IndRows(Mk); assert #I eq 66;
    Ic := [i : i in [1..132] | i notin I];
    cols := PivCols(Rows_(Mk,I));
    Jm := WCols(M,cols);
    X := WMul(WRows(Jm,Ic),InvW(WRows(Jm,I)));
    ord := I cat Ic;
    Id := WOne(ZN,66);
    Vp := WCols([HorizontalJoin(-X[s],Id[s]) : s in [1..WD]],
                [Index(ord,i) : i in [1..132]]);
    Up := WScale(Vp,r);
    U := WRightZ(Up,W2inv); V := WRightZ(Vp,W2inv);
    Ue := WRightZ(U,W2); Ve := WRightZ(V,W2);
    assert WIsZero(WSub(WScale(Ue,J),WScale(Ve,H)));
    assert WIsZero(WSub(WScale(Ue,H),WScale(Ve,G)));
    JS := [ScaleP(S,v[1]) : v in J];
    C := WRightZ(WCols(JS,pc3),W3inv);
    assert WIsZero(WSub(WRightZ(C,W3),JS));
    return U,V,C;
end function;
function ToQ(A)
    return &+[om^(i-1)*ChangeRing(A[i],WQ) : i in [1..WD]];
end function;
function UnitInv(x)
    z := K![Fp!(ZZ!c) : c in PadTo(Coefficients(PWZ!x),WD)];
    assert z ne 0;
    y := WQ!(PWZ![ZZ!c : c in Eltseq(z^-1)]);
    e := 1;
    while e lt N do y *:= 2-x*y; e *:= 2; end while;
    assert x*y eq 1;
    return y;
end function;
function DetQ(A)
    n := Nrows(A); assert Ncols(A) eq n;
    d := WQ!1;
    for i in [1..n] do
        // This bounded cost test requires unit leading pivots.
        x := UnitInv(A[i,i]);
        d *:= A[i,i];
        for j in [i+1..n] do AddRow(~A,-A[j,i]*x,i,j); end for;
    end for;
    return d;
end function;
function Eval(U,V,C)
    // Eliminate the first two block rows in Q and cancel det(U_b)^2.
    ix := [1..66]; iy := [67..132]; iz := [133..198];
    P := WScal(-1,WMul(InvW(WCols(U,iy)),WCols(U,ix)));
    Z := WAdd(WCols(C,ix),WMul(WAdd(WCols(C,iy),WMul(WCols(C,iz),P)),P));
    D := WAdd(WCols(V,ix),WMul(WCols(V,iy),P));
    return (DetQ(ToQ(WCols(V,iy)))*UnitInv(DetQ(ToQ(D))))^2*
           DetQ(ToQ(Z))*UnitInv(DetQ(ToQ(WCols(C,iz))));
end function;
body := Read(VB);
rec := eval body[Position(body,"<")..Position(body,">")];
assert rec[1] eq 1 and rec[2] eq 0;
t := Cputime();
g,gp,h := LiftRecord(rec);
printf "S54|Newton lift %o s\n",Cputime(t);
G := WCols(g,fc); H := WCols(h,fc); J := WCols(gp,fc);
t1 := Cputime();
U,V,C := Coordinates(G,H,J);
printf "S54|kernel and coordinates %o s\n",Cputime(t1);
t2 := Cputime();
ans := Eval(U,V,C);
coeff := [ZZ!c : c in PadTo(Coefficients(PWZ!ans),WD)];
printf "S54|four determinants and projection %o s, total per point %o s\n",Cputime(t2),Cputime(t);
printf "VALUE|%o|1|0|%o\n",N,coeff;
assert [c mod p : c in coeff] eq [297,614,219,248,130,170,536,386,649,302,98,434,644,303,635,196,617];
print "DONE|54_Y_LIFT";
quit;
