
// Build the common images again from the functions on the cubic.
// No lifted bases or modular samples enter this test.
function Embed(V,a,b)
    M := Jets(Times(Y4,b));
    assert Rank(M) eq 105;
    X := Solution(M,Jets(Times(V,a)));
    assert Rank(X) eq #V;
    return X;
end function;
function Base(l,n,b,j)
    V := MinusB(l,b);
    V := Cut(V,K[l],Tr(z1^n,TT),Tr(q^n,TT));
    return Series(KernelMatrix(ColumnSubmatrix(Jets(V),1,j))*Jets(V));
end function;
W0 := Base(4,3,1,9);
U0 := Base(4,2,1,6);
H0 := Base(6,3,2,9);
assert #W0 eq 36 and #U0 eq 56 and #H0 eq 87;
qe := Pick(QE); all0 := H0;
for i in [1..3] do H0 := Cut(H0,all0,Pick(QE),qe); end for;
assert #H0 eq 45;
ambient := [*Embed(W0,F7,ell*G^3),Embed(U0,F4,G^2),Embed(H0,S9,ell*G^3*nn*qe)*];
full := Rank(Matrix(&cat[Rows(X) : X in ambient]));
printf "COMMON|%o|%o\n",p,full;
assert full eq 105;
// Reimpose the residual divisor before forgetting the forced zeros.
// This also works when the residual divisor meets a forced zero.
spaces := [* *];
plus := [* *];
for X in ambient do
    W := Series(X*Jets(Y4));
    Append(~spaces,W);
    Append(~plus,Mult(W,u,#W+30));
end for;
function Direct(d,a,b,j)
    d +:= Max(-b,0);
    C := Residual(d,a,b,j); F := Residual(d+1,a,b,j);
    assert #C eq 1 and #F eq 31;
    V := [];
    for i in [1..3] do
        X := spaces[i];
        r := #X-16;
        for attempt in [1..5] do
            X := Cut(X,plus[i],Pick(F),C[1]);
            if #X eq r then break; end if;
        end for;
        assert #X eq r;
        V cat:= X;
    end for;
    return Rank(Jets(V));
end function;
