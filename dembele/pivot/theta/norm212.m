// D212. Append before Data in the D186 pairing script.
// Prove Norm(T)=0 on C for the two chosen generators.
L43 := Matrix(Basis(Nullspace(ColumnSubmatrix(jets,1,1))))*L;
assert Rank(L43) eq 28;
L131 := SpanProducts(L88,L43,116,"131P");
L66 := ChangeRing(SpanProducts(L,L22,51,"66P"),K);
L65 := ChangeRing(SpanProducts(L43,L22,50,"65P"),K);
idx := [[1,1],[1,2],[1,3],[2,2],[2,3],[3,3]];
function Triple(v)
    return Vector(K,[&*[v[3*j-t] : t in [0..2]] : j in [1..nf]]);
end function;
function NormCheck(i)
    body := Read(Sprintf("../../pivot_tors/vb_%o.txt",i));
    rec := eval body[Position(body,"<")..Position(body,">")];
    assert [rec[1],rec[2]] eq (i eq 0 select [1,0] else [0,1]);
    co := Matrix(K,[[DecKE(c) : c in row] : row in rec[3]]);
    gv := co*ChangeRing(Y,K);
    M := ZeroMatrix(K,3,3);
    for n in [1..6] do
        t := gv[n];
        v := Vector(K,[&+[t[3*j-h] : h in [0..2]] : j in [1..nf]]);
        a := Solution(ChangeRing(L,K),v);
        c := (a*ChangeRing(jets,K))[1];
        M[idx[n][1],idx[n][2]] := c;
        M[idx[n][2],idx[n][1]] := c;
    end for;
    assert Rank(M) eq 2;
    x := Basis(Nullspace(M))[1];
    rr := Vector(K,[(b[1] eq b[2] select 1 else 2)*x[b[1]]*x[b[2]] : b in idx])*gv;
    r1 := x[1]*gv[1]+x[2]*gv[2]+x[3]*gv[3];
    assert Prod(rr,gv[1]) eq Prod(r1,r1);
    target := Triple(rr);
    cross := Triple(r1);
    assert &and[c ne 0 : c in Eltseq(target)];
    // N(r)^2 and N(r)*N(s1) must be in the ratio of N(r) and N(s1).
    eqs := VerticalJoin(Scale(L65,cross),-Scale(L66,target));
    ker := Basis(Nullspace(eqs));
    assert #ker eq 1;
    U := Vector(K,Eltseq(ker[1])[1..50])*L65;
    assert U[1] ne 0;
    assert target eq (target[1]/U[1]^2)*Prod(U,U);
    return true;
end function;
for i in [0,15] do
    assert NormCheck(i);
    printf "NORM|%o|square verified\n",i;
end for;
print "DONE|212";
quit;
