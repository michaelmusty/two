// Coordinates in the same integral 4K basis at every sample prime.
// The conversion is checked against every multiplication matrix.
load "good.m";
load "ring4.m";
Y1 := Series(ChangeRing(change_of_basis,k)*Jets(u));
Y4 := Y1;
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
end for;
function Project(X,A,D)
    Y := Jets(Times(Y4,D));
    assert Rank(Y) eq 105;
    res := Solution(Y,Jets(Times(X,A)));
    assert Rank(res) eq #X;
    return EchelonForm(res);
end function;

for m in [0,1] do
    W,h := Space(2,3*m,0,1+3*m,m,20);
    U,j := Space(3,3*m,0,4+3*m,m,40);
    H,l := Space(2,3*m-1,1,1+3*m,m,29);
    // The quotient z1/q is a nonconstant section of O(Z).
    // Find 5Z by requiring multiplication by its fifth power to be regular.
    q := Pick(Z);
    Z0 := Cut(K[2],K[2],Pick(Z),q);
    assert #Z0 eq 2;
    z1 := Pick(Z0);
    if m eq 0 then
        V := Mult(K[3],B,96);
    else
        V := u;
        for i in [1..4] do V := Mult(V,B,15+21*i); end for;
    end if;
    V := Cut(V,K[4+m],Tr(z1^5,TT),Tr(q^5,TT));
    assert #V eq 11+3*m;
    V := Series(KernelMatrix(ColumnSubmatrix(Jets(V),1,10+3*m))*Jets(V));
    assert #V eq 1;
    c := V[1];
    VW := Project(W,F7*c,ell*G^3*h);
    VU := Project(U,F4*c,G^2*j);
    VH := Project(H,S9*c,ell*G^3*nn*l);
    // Use sampling primes at which all 89 rows are independent.
    assert Rank(VerticalJoin(VerticalJoin(VW,VU),VH)) eq 89;
    nums := &cat[[Integers()!a : a in Eltseq(X)] : X in [*VW,VU,VH*]];
    printf "ROW|%o|%o|%o\n",p,m,nums;
end for;
print "DONE|PROJECT";
quit;
