// Continue the expansion from script 41 in the good coordinates.
Y1 := u; Y4 := u; K := [u];
for d in [1..3] do
    M := VerticalJoin([ChangeRing(x,k):x in ir_X[d]]);
    es := EchelonForm(Transpose(M));
    ix := [Min([i : i in [1..Ncols(es)] | v[i] ne 0]) : v in Rows(es)];
    V := Matrix([M[i] : i in ix]);
    L := #Y4;
    YY := Y4;
    Y4 := Series(V^-1*Jets([Tr(Y4[1+(i-1) mod L]*Y1[1+(i-1) div L],TT): i in ix]));
    for i in [1..16] do
        assert ChangeRing(ir_X[d][i],k)*Jets(Y4) eq Jets(Times(YY,Y1[i]));
    end for;
    Append(~K,Y4);
end for;

for j in [5..8] do Append(~K,Mult(K[j-1],u,30*j-15)); end for;
Z := Subs(Matrix(k,D17_extra_rows)*Jets(pr2));
B := Subs(Matrix(k,B3_linear_rows)*Jets(u));
assert #Z eq 28 and #B eq 7;
q := Pick(Z);
Z0 := Cut(K[2],K[2],Pick(Z),q);
assert #Z0 eq 2;
z1 := Pick(Z0); assert Rank(Jets([z1,q])) eq 2;
qb := Pick(B); rb := Pick(B);
assert Rank(Jets([qb,rb])) eq 2;
// The image in 4K of the three common spaces.
ambient := [* *];
for i in [1..3] do
    txt := Read(Sprintf("lift-%o-0.txt",i));
    T := Matrix(k,[36,56,45][i],105,[StringToInteger(s) : s in Split(txt," \n")]);
    assert Rank(T) eq Nrows(T);
    Append(~ambient,T);
end for;
// H^0(dK - bB) for positive b. For negative b use the
// complementary divisor of qb instead, with degree 21.
function MinusB(d,b)
    if b eq 0 then return K[d]; end if;
    if b lt 0 then
        return Cut(K[d],K[d],Tr(rb^(-b),TT),Tr(qb^(-b),TT));
    end if;
    if b ge d then
        V := B;
        for i in [2..b] do V := Mult(V,B,21*i-15); end for;
        if b gt d then
            assert b eq d+1;
            for s in [1..10] do
                test := Pick(u);
                X := Cut(K[d],V,test,PZ!1);
                if #X eq 30*d-15-9*b then break; end if;
            end for;
            return X;
        end if;
    else
        V := K[d-b];
        for i in [1..b] do V := Mult(V,B,30*(d-b)+21*i-15); end for;
    end if;
    return V;
end function;
function Residual(d,a,b,j)
    V := MinusB(d,b);
    assert #V eq 30*d-15-(b ge 0 select 9*b else -21*b);
    if a gt 0 then V := Cut(V,K[d],Tr(z1^a,TT),Tr(q^a,TT)); end if;
    V := Series(KernelMatrix(ColumnSubmatrix(Jets(V),1,j))*Jets(V));
    assert #V in [1,31] and Rank(Jets(V)) eq #V;
    return V;
end function;
function Conditions(d,a,b,j)
    // Negative b uses the residual of qb in K-B.
    d +:= Max(-b,0);
    C := Residual(d,a,b,j); F := Residual(d+1,a,b,j);
    assert #C eq 1 and #F eq 31;
    // Divide by the section C[1] with residual zero divisor J.
    // All sections vanishing along J must satisfy this condition.
    V := Cut(Y4,K[5],Pick(F),C[1]);
    assert #V eq 89;
    coord := Solution(Jets(Y4),Jets(V));
    assert Rank(coord) eq 89;
    return Transpose(KernelMatrix(Transpose(coord)));
end function;
printf "READY|%o [%o]\n",p,Cputime();
// D = d K - a Z - b B - j P. The suffix s uses K-D.
points := [<"A",1,1,0,-2>,<"C",2,1,3,1>,<"D",2,2,1,2>,<"F",4,4,4,1>,
           <"G",2,0,5,0>,<"H",4,3,6,0>,<"B",1,0,2,-3>];
for pt in points do
    name,d,a,b,j := Explode(pt);
    assert 30*d-17*a-9*b-j eq 15;
    for other in [false,true] do
        if other then d := 1-d; a := -a; b := -b; j := -j; name cat:= "s"; end if;
        H := Conditions(3+d,4+a,1+b,12+j);
        cols := []; V := [];
        for i in [1..3] do
            X := ambient[i]; r := Nrows(X)-16;
            M := EchelonForm(KernelMatrix(X*H));
            assert Nrows(M) eq r;
            assert ColumnSubmatrix(M,1,r) eq IdentityMatrix(k,r);
            cols cat:= [ZZ!x : x in Eltseq(ColumnSubmatrix(M,r+1,16))];
            V cat:= Rows(M*X);
        end for;
        assert Rank(Matrix(V)) eq 89;
        printf "SAMPLE|%o|%o|%o\n",name,p,cols;
        printf "OK|%o [%o]\n",name,Cputime();
    end for;
end for;
print "DONE|SURVEY";
quit;
