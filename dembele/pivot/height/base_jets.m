// Evaluate the first few jets at P32 on the integral model of script 44.
// Generate ring4.m with script 37 at DMAX=4 in the same directory.
SetQuitOnError(true); SetColumns(0); SetSeed(217);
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
    return Vector(ZZ, [v[t[1]]*w[t[2]] : t in pairs]);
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
rhs := -Tensor(v,v)*Transpose(A);
w := Solution(ChangeRing(J,QQ),ChangeRing(rhs,QQ));
// L stores constant, linear and d times quadratic Taylor coefficients.
d := Denominator(w); ww := ChangeRing(w*d,ZZ);
s0 := Tensor(pt,pt); s1 := Diff(pt,v);
s2 := Diff(pt,ww)+d*Tensor(v,v);
assert IsZero(Matrix([s0,s1,s2])*Transpose(A));
L := Transpose(Matrix(QQ,[Eltseq(Solution(ir_N2,u)) : u in [s0,s1,s2]]));
function Multiply(q)
    return &+[q[t]*(ir_X[2][pairs[t][1]]*ir_X[3][pairs[t][2]]) : t in [1..136] | q[t] ne 0];
end function;

// For E=Z, 2B use the pencil q,r in H^0(2K-E).
// The left kernel gives (q*h,r*h). Divide its jet determinant by
// q(P)^k. Explicitly check the dimensions at the primes of interest.
procedure Probe(S,k,bad,expected)
    checks := bad cat [31,673];
    for trial in [1..2] do
        attempts := 0;
        repeat
            attempts +:= 1; assert attempts le 100;
            qr := Matrix(ZZ,2,Nrows(S),[Random(-2,2) : i in [1..2*Nrows(S)]])*S;
            q := qr[1]; r := qr[2];
            q0 := &+[q[t]*s0[t] : t in [1..136]];
            F := VerticalJoin(Multiply(r),-Multiply(q));
        until Gcd(q0,&*checks) eq 1 and &and[Rank(ChangeRing(F,GF(p))) eq 90-k : p in checks];
        K := KernelMatrix(F);
        assert Nrows(K) eq k and ElementaryDivisors(K) eq [1 : j in [1..k]];
        M := ColumnSubmatrix(K,1,45)*ColumnSubmatrix(L,1,k);
        z := Abs(Determinant(M)/(q0^k*(k eq 3 select d else 1)));
        assert Numerator(z) eq expected;
        for p in checks do
            assert k eq 2 or d mod p ne 0;
            assert Rank(ChangeRing(M,GF(p))) eq k-(p in bad select 1 else 0);
        end for;
    end for;
    printf "k=%o normalized determinant %o, rank drops by one at %o, full at 31 and 673\n",k,z,bad;
end procedure;
Z := Matrix(ZZ,[Prim(Eltseq(r)) : r in D17_extra_rows]);
b3 := Matrix(ZZ,[Prim(Eltseq(r)) : r in B3_linear_rows]);
// The rows for B must encode coefficients of linear products.
function Pair(v,w)
    return [t[1] eq t[2] select v[t[1]]*w[t[2]] else v[t[1]]*w[t[2]]+v[t[2]]*w[t[1]] : t in pairs];
end function;
B := Matrix(ZZ, [Pair(v,w) : v,w in Rows(b3)]);

function Ext(a, M)
    return &+[a[i]*M[i] : i in [1..16] | a[i] ne 0];
end function;

Probe(Z,2,[7,701,1783867],7*701*1783867);
Probe(B,3,[42649,171805409],42649*171805409);

// Compute the space of quadrics through 3B by multiplying by each
// linear coordinate. A cubic vanishing along 3B lies in the span of
// triple products here, by the checked rank 48.
function Cut(M)
    return Transpose(KernelMatrix(Transpose(M)));
end function;
Z2 := Z*Transpose(ir_N2);
B3 := Matrix([x*Ext(y,ir_X[2]) : x in Rows(B*Transpose(ir_N2)),y in Rows(b3)]);
assert Rank(Z2) eq 28 and Rank(B3) eq 48;
RZ := Cut(Z2); R3 := Cut(B3);
C3 := HorizontalJoin([ir_X[2][j]*R3 : j in [1..16]]);
assert Rank(C3) eq 27;
C3sat := Cut(KernelMatrix(C3));
U := HorizontalJoin(RZ,C3sat);
N := KernelMatrix(U);
assert Nrows(N) eq 1 and ElementaryDivisors(N) eq [1];
z := Abs((N*ColumnSubmatrix(L,1,1))[1,1]);
assert z eq 2^12*7*29*3023*3821;
W := HorizontalJoin(U,ChangeRing(ColumnSubmatrix(L,1,1),ZZ));
for p in [7,29,3023,3821,31,673] do
    assert Rank(ChangeRing(U,GF(p))) eq 44;
    assert Rank(ChangeRing(W,GF(p))) eq (p in [31,673] select 45 else 44);
end for;
printf "2K-Z-3B at P gives %o, rank drops at 7, 29, 3023, 3821, full at 31 and 673\n",z;

// Write a basis for H^0(2K-3B) in the original D186 coordinates.
function Lift(M)
    A := Solution(Transpose(ir_N2),M);
    assert A*Transpose(ir_N2) eq M;
    return A;
end function;
QQ3 := LLL(KernelMatrix(C3));
Q3 := Lift(QQ3);
C := change_of_basis;

tr := Matrix(ZZ,[Pair(C[t[1]],C[t[2]]) : t in pairs]);
orig := LLL(Saturation(Q3*tr));
assert Nrows(orig) eq 18;
assert Rank(ChangeRing(orig,GF(31))) eq 18;
PrintFile("cubicsB.m",Sprintf("threeB := %m;\n",[Eltseq(r) : r in Rows(orig)]) : Overwrite:=true);
print "DONE|JET_BASES";
quit;
