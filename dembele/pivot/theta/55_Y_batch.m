// D187. Append to the setup of 54_Y_lift.m via build_batch.py.
// Each batch shares the lifted curve, W2, W3 and interpolation matrices.
// Check all changes of pencil in the residue field before lifting the kernel.
W2ik := ChangeRing(Red(W2inv),K);
W3ik := ChangeRing(Red(W3inv),K);
R2k := ChangeRing(Red(R2),K);
Sk := ChangeRing(Red(S),K);
ix := [1..66]; iy := [67..132]; iz := [133..198];
function Minor(H,J)
    h := WToField(H)[1]; j := WToField(J)[1];
    if &or[j[i] eq 0 : i in pc] then return [],[]; end if;
    r := Vector(K,[h[i]/j[i] : i in pc]);
    M := Matrix(K,132,3*NF,[(r[i]*j[t]-h[t])*R2k[i,t] :
                    t in [1..3*NF], i in [1..132]]);
    I := IndRows(M);
    if #I ne 66 then return [],[]; end if;
    cols := PivCols(Rows_(M,I));
    Vp := Matrix(Basis(Nullspace(Cols_(M,cols))));
    U := Vp*DiagK(r)*W2ik;
    if Rank(Cols_(U,iy)) ne 66 then return [],[]; end if;
    C := Cols_(Sk,pc3)*DiagonalMatrix(K,[j[i] : i in pc3])*W3ik;
    if Rank(Cols_(C,iz)) ne 66 then return [],[]; end if;
    return I,cols;
end function;
function Pencil(G,H,J,first)
    // A' = A+lB, B' = B+mA.
    for n in [first..6] do
        l := n; m := n eq 0 select 0 else n+1;
        assert (1-l*m) mod p ne 0;
        Gn := WAdd(G,WAdd(WScal(2*l,H),WScal(l^2,J)));
        Hn := WAdd(WScal(1+l*m,H),WAdd(WScal(m,G),WScal(l,J)));
        Jn := WAdd(J,WAdd(WScal(2*m,H),WScal(m^2,G)));
        I,cols := Minor(Hn,Jn);
        if #I eq 66 then return Gn,Hn,Jn,I,cols,n; end if;
    end for;
    error "No admissible twisted pencil in the tested list";
end function;
// Evaluate with the same 33 points as witt_lib. Column factors are only
// evaluated once, and the difference is interpolated once per block.
function ScaleDiff(X,j,Y,h)
    ej := WEvalM(j); eh := WEvalM(h);
    c := Ncols(X[1]);
    for b in [0,22,44] do
        rows := [b+1..b+22];
        ex := WUnflat(WEvalM(WRows(X,rows)),22,c);
        ey := WUnflat(WEvalM(WRows(Y,rows)),22,c);
        vals := Matrix(ZN,NEVP,22*c,
            &cat[Eltseq(ScaleP(ex[t],ej[t])-ScaleP(ey[t],eh[t])) : t in [1..NEVP]]);
        if not WIsZero(WInterpM(vals,22,c)) then return false; end if;
    end for;
    return true;
end function;
function Coordinates(G,H,J,I,cols)
    // Only form the chosen columns at high precision. Check the resulting
    // relations and JS coordinates at every evaluation point.
    r := WHad(WCols(H,pc),WInvVec(WCols(J,pc)));
    rJ := WMul(Wt(r),WCols(J,cols));
    Jm := [Matrix(ZN,132,66,[(rJ[s][i,t]-H[s][1,cols[t]])*R2[i,cols[t]]
                    : t in [1..66], i in [1..132]]) : s in [1..WD]];
    Ic := [i : i in [1..132] | i notin I];
    X := WMul(WRows(Jm,Ic),InvW(WRows(Jm,I)));
    ord := I cat Ic;
    Id := WOne(ZN,66);
    Vp := WCols([HorizontalJoin(-X[s],Id[s]) : s in [1..WD]],
                [Index(ord,i) : i in [1..132]]);
    Up := WScale(Vp,r);
    U := WRightZ(Up,W2inv); V := WRightZ(Vp,W2inv);
    Ue := WRightZ(U,W2); Ve := WRightZ(V,W2);
    assert ScaleDiff(Ue,J,Ve,H);
    assert ScaleDiff(Ue,H,Ve,G);
    JS := [ScaleP(S,v[1]) : v in J];
    C := WRightZ(WCols(JS,pc3),W3inv);
    assert WIsZero(WSub(WRightZ(C,W3),JS));
    return U,V,C;
end function;
// INSERT_WQ
function DetQ(A)
    n := Nrows(A); assert Ncols(A) eq n;
    d := WQ!1;
    for i in [1..n] do
        j := i;
        while j le n and &and[(ZZ!c) mod p eq 0 : c in Coefficients(PWZ!A[j,i])] do
            j +:= 1;
        end while;
        assert j le n;
        if i ne j then SwapRows(~A,i,j); d := -d; end if;
        x := UnitInv(A[i,i]); d *:= A[i,i];
        for j in [i+1..n] do AddRow(~A,-A[j,i]*x,i,j); end for;
    end for;
    return d;
end function;
// Test a nonzero nonunit pivot, a row swap and the sign.
assert DetQ(Matrix(WQ,2,2,[WQ!p,1,1,0])) eq -1;
// INSERT_EVAL
function Value(rec,first)
    t := Cputime();
    g,gp,h := LiftRecord(rec);
    t1 := Cputime();
    G,H,J,I,cols,mv := Pencil(WCols(g,fc),WCols(h,fc),WCols(gp,fc),first);
    U,V,C := Coordinates(G,H,J,I,cols);
    t2 := Cputime();
    ans := Eval(U,V,C);
    coeff := [ZZ!c : c in PadTo(Coefficients(PWZ!ans),WD)];
    return coeff, mv, t1-t, t2-t1, Cputime(t2), Cputime(t);
end function;
assert phiZ eq Parent(phiZ).1^17 + Parent(phiZ).1 + 131;
body := Read(VB);
i0 := Position(body,"<"); j0 := #body;
while body[j0] ne ">" do j0 -:= 1; end while;
recs := eval ("[* " cat body[i0..j0] cat " *]");
assert 1 le FIRST and FIRST le LAST and LAST le #recs;
printf "S55|setup %o s, records %o..%o\n",Cputime(started),FIRST,LAST;
for ri in [FIRST..LAST] do
    rec := recs[ri];
    first := GetEnv("MOVE") eq "1" and ri eq FIRST select 1 else 0;
    coeff,mv,tn,tk,td,ttot := Value(rec,first);
    // PrintFile closes the file each time, so all prior records can be
    // validated if a later record is interrupted.
    PrintFile(OUT,Sprintf("V|%o|%o|%o|%o|%o|%o|%o|%o|%o|%o",N,ri,rec[1],rec[2],
                         mv,tn,tk,td,ttot,coeff));
    printf "S55|%o (%o,%o) move %o total %o [%o s]\n",ri,rec[1],rec[2],mv,ttot,Cputime(started);
end for;
print "DONE|55_Y_BATCH";
quit;
