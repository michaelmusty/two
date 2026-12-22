// Quotient of symmetric-square determinants on the same 198 points.
assert phiZ eq Parent(phiZ).1^17 + Parent(phiZ).1 + 131;
function Echelon(S,pts)
    S0 := Cols_(S,pts);
    E := InvN(Cols_(S0,[1..66]))*S0;
    assert ColumnSubmatrix(E,1,66) eq IdentityMatrix(ZN,66);
    return E;
end function;
function Stack3(S,v,w)
    return VerticalJoin(VerticalJoin(ScaleP(S,Prod(v,v)),ScaleP(S,Prod(v,w))),ScaleP(S,Prod(w,w)));
end function;
a := Pull(Full(L22)); b := Pull(Full(L22));
W := [Stack3(S,a,b) : S in [SA,SC]];
keep := [i : i in [1..3*NF] | i lt 4 or i gt 6];
pts := [keep[i] : i in PivCols(Red(Cols_(W[1],keep)))];
assert #pts eq 198;
assert &and[Rank(Red(Cols_(w,pts))) eq 198 : w in W];
av := Vector(ZN,[a[i] : i in pts]); bv := Vector(ZN,[b[i] : i in pts]);
E := [Echelon(S,pts) : S in [SA,SC]];
base := [Determinant(Stack3(e,av,bv)) : e in E];
L := [ChangeRing(ColumnSubmatrix(e,67,132),WQ) : e in E];
function Reduced(M,r)
    D := DiagonalMatrix(WQ,[r[i] : i in [67..198]]);
    R := M*D-DiagonalMatrix(WQ,[r[i] : i in [1..66]])*M;
    return DetQ(VerticalJoin(R*D,R));
end function;
function Ratio(G,H,J)
    assert WIsZero(WSub(WHad(G,J),WHad(H,H)));
    r := WHad(H,WInvVec(J));
    assert WIsZero(WSub(WHad(r,J),H));
    x := ToQ(r)[1];
    return Reduced(L[2],x)*base[1]*UnitInv(Reduced(L[1],x)*base[2]);
end function;
assert Reduced(L[1],ChangeRing(Vector(ZN,[av[i]/bv[i] : i in [1..198]]),WQ))*base[2]
    eq Reduced(L[2],ChangeRing(Vector(ZN,[av[i]/bv[i] : i in [1..198]]),WQ))*base[1];
body := Read(VB);
i0 := Position(body,"<"); j0 := #body;
while body[j0] ne ">" do j0 -:= 1; end while;
recs := eval ("[* " cat body[i0..j0] cat " *]");
assert 1 le FIRST and FIRST le LAST and LAST le #recs;
printf "RATIO|setup %o s, records %o..%o\n",Cputime(started),FIRST,LAST;
for ri in [FIRST..LAST] do
    rec := recs[ri];
    t := Cputime(); g,gp,h := LiftRecord(rec);
    tn := Cputime(t);
    idxs := [fc[i] : i in pts];
    G := WCols(g,idxs); H := WCols(h,idxs); J := WCols(gp,idxs);
    if GetEnv("MOVE") eq "1" then
        A := WAdd(G,WAdd(WScal(2,H),J));
        B := WAdd(G,WAdd(WScal(3,H),WScal(2,J)));
        C := WAdd(G,WAdd(WScal(4,H),WScal(4,J)));
        G := WScal(3,A); H := WScal(3,B); J := WScal(3,C);
    end if;
    v := Ratio(G,H,J);
    coeff := [ZZ!c : c in PadTo(Coefficients(PWZ!v),WD)];
    PrintFile(OUT,Sprintf("R|%o|%o|%o|%o|%o|%o|%o",N,ri,rec[1],rec[2],tn,Cputime(t),coeff));
    printf "RATIO|%o (%o,%o) Newton %o s, total %o s\n",ri,rec[1],rec[2],tn,Cputime(t);
end for;
print "DONE|RATIO";
quit;
