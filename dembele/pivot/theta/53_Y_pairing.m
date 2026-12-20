// Append to script 51 just before function Weil. For a twisted pencil
// (A,B), compute norms of quadrics on the divisor of B without splitting.
function DecKE(c)
    s := Intseq(c,p); s cat:= [0 : j in [#s+1..17]];
    return K!s;
end function;
function Data(i,alt)
    body := Read(Sprintf("../../pivot_tors/vb_%o.txt",i));
    rec := eval body[Position(body,"<")..Position(body,">")];
    assert [rec[1],rec[2]] eq (i eq 0 select [1,0] else [0,1]);
    co := Matrix(K,[[DecKE(c) : c in rec[3][j]] : j in [1,2,4]]);
    gv := co*ChangeRing(Y,K);
    G := gv[1]; H := gv[2]; J := gv[3];
    if alt then
        J := G+2*H+J; H := G+H;
    end if;
    assert Prod(G,J) eq Prod(H,H);
    W := ChangeRing(W2,K);
    rel := Matrix(Basis(Nullspace(VerticalJoin(Scale(W,J),-Scale(W,H)))));
    assert Nrows(rel) eq 66;
    assert IsZero(rel*VerticalJoin(Scale(W,H),-Scale(W,G)));
    V := ColumnSubmatrix(rel,133,132);
    JS := Scale(ChangeRing(S,K),J);
    C := JS*ChangeRing(Transpose(right),K);
    assert C*ChangeRing(W3,K) eq JS;
    // Quotient by a B S' and b B S'. The projection has blocks I, P, P^2.
    P := -ColumnSubmatrix(V,67,66)^-1*ColumnSubmatrix(V,1,66);
    assert Determinant(P) ne 0;
    proj := Stack(IdentityMatrix(K,66),P,P^2);
    assert IsZero(HorizontalJoin(V,ZeroMatrix(K,66,66))*proj);
    assert IsZero(HorizontalJoin(ZeroMatrix(K,66,66),V)*proj);
    assert IsZero(C*proj);
    return <C,proj,Determinant(P)^2,Determinant(ColumnSubmatrix(C,1,66)),
            Determinant(ColumnSubmatrix(C,133,66))>;
end function;
function Fr(W)
    return Matrix(K,Nrows(W),Ncols(W),[Frobenius(c) : c in Eltseq(W)]);
end function;
function Shift(d)
    return <Fr(d[1]),Fr(d[2]),Frobenius(d[3]),Frobenius(d[4]),Frobenius(d[5])>;
end function;
function Pair(T,S)
    // div(J_T/b^2) = 2(B_T - b), div(J_S/a^2) = 2(B_S - a).
    z := Determinant(T[1]*S[2])*S[4]/(S[3]*T[5]*Determinant(S[1]*T[2]));
    assert z in {K!1,K!(-1)};
    return z eq 1 select 0 else 1;
end function;
function Signs(T,S,same)
    v := [];
    for j in [0..16] do
        if same and j eq 0 then Append(~v,0);
        else Append(~v,Pair(T,S)); end if;
        S := Shift(S);
    end for;
    return v;
end function;
T := Data(0,false); S := Data(15,false);
xx := Signs(T,T,true); yy := Signs(S,S,true); xy := Signs(T,S,false);
assert &and[xx[i] eq xx[19-i] and yy[i] eq yy[19-i] : i in [2..9]];
printf "PAIR|xx|%o\nPAIR|yy|%o\nPAIR|xy|%o\n",xx,yy,xy;
// Move both divisors, now disjoint even for the diagonal.
assert Signs(T,Data(0,true),false) eq xx;
assert Signs(S,Data(15,true),false) eq yy;
assert Signs(Data(0,true),Data(15,true),false) eq xy;
printf "S53|changes of representatives passed [%o s]\n",Cputime(t0);
print "DONE|53_Y_PAIRING";
quit;
