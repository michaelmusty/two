// Produce primitive lattices of sections of A+K, C+K within 3K.
SetQuitOnError(true); SetColumns(0); SetSeed(392);
load "exact_lists.m"; load "ring4.m";
ZZ:=Integers(); QQ:=Rationals();
function Prim(v)
    d:=LCM([Denominator(QQ!x):x in v]);
    w:=[ZZ!(d*x):x in v]; g:=GCD(w);
    return [c div g:c in w];
end function;
function Tensor(v,w)
    return Vector(ZZ,[v[t[1]]*w[t[2]]:t in pairs]);
end function;
pt:=Vector(ZZ,Prim(Eltseq(P32_coordinates)));
Q:=Matrix(ZZ,[Prim(Eltseq(r)):r in rows]);
I:=IdentityMatrix(ZZ,16);
T:=KernelMatrix(Matrix([(Tensor(pt,x)+Tensor(x,pt))*Transpose(Q):x in Rows(I)]));
assert Nrows(T) eq 2;
L:=LLL(KernelMatrix(Transpose(T)));
assert Nrows(L) eq 14;
function ann(M)
    return Transpose(LLL(KernelMatrix(Transpose(M))));
end function;
function lin(v,d)
    return &+[v[i]*ir_X[d][i]:i in [1..16]];
end function;
function sec(M)
    return LLL(KernelMatrix(M));
end function;
Z:=Matrix(ZZ,[Prim(row):row in D17_extra_rows])*Transpose(ir_N2);
Z3:=VerticalJoin([Z*X:X in ir_X[2]]);
RZ:=ann(Z3);
assert Ncols(RZ) eq 17;
B:=Matrix(ZZ,[Prim(row):row in B3_linear_rows]);
B2:=VerticalJoin([B*lin(b,1):b in Rows(B)]);
B3:=VerticalJoin([B2*lin(b,2):b in Rows(B)]);
RB:=ann(B3);
assert Ncols(RB) eq 27;
// A-C = -K+3B+3P. Check a necessary condition for coincident
// base classes in characteristic 3, even before imposing 3P.
k:=GF(3);
mod3:=func<M|ChangeRing(M,k)>;
triples:=HorizontalJoin([mod3(ir_X[1][i])*mod3(ir_X[2][j])*mod3(RB):i,j in [1..16]]);
assert Rank(triples) eq 16;
print "No canonical section through 3B modulo 3";
function point(d)
    x:=pt;
    for j in [1..d-1] do
        m:=VerticalJoin(ir_X[j]);
        v:=Vector(ZZ,&cat[Eltseq(t*x):t in Eltseq(pt)]);
        x:=Solution(Transpose(m),v);
    end for;
    return Transpose(Matrix(x));
end function;
C:=sec(HorizontalJoin(HorizontalJoin(RZ,RB),point(3)));
assert Nrows(C) eq 30;
t:=L[1]; R:=ann(Z3*lin(t,3));
assert Ncols(R) eq 47;
A:=sec(HorizontalJoin(RZ,lin(L[2],3)*R));
for i in [3..14] do
    if Nrows(A) eq 30 then break; end if;
    A:=LLL(sec(A*lin(L[i],3)*R)*A);
end for;
assert Nrows(A) eq 30;
printf "Primitive base matrices %o and %o, ranks %o, %o\n",Nrows(A),Nrows(C),Rank(ChangeRing(A,GF(3))),Rank(ChangeRing(C,GF(3)));
for W in [A,C] do
    assert ElementaryDivisors(W) eq [1:i in [1..30]];
    PrintFile(W eq A select "baseA.txt" else "baseC.txt",Join([IntegerToString(i):i in Eltseq(W)]," "):Overwrite:=true);
end for;
print "DONE|BASE";
quit;
