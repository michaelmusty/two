// Lift the three pairs of subspaces from their modular row spaces.
// PART=1,2,3 handles each summand separately. PART=0 takes indices.
SetQuitOnError(true); SetColumns(0);
ZZ := Integers();
part := StringToInteger(GetEnv("PART"));
ranks := [20,40,29];
function File(i,j)
    return Sprintf("lift-%o-%o.txt",i,j);
end function;
function Numbers(file)
    return [StringToInteger(s) : s in Split(Read(file)," \n")];
end function;

if part eq 0 then
    for j in [0..2] do
        D := Matrix(ZZ, j eq 0 select 137 else 89, 105,
            &cat[Numbers(File(i,j)) : i in [1..3]]);
        if j ne 0 then D := Transpose(D); end if;
        H := HermiteForm(D);
        z := Abs(Determinant(RowSubmatrix(H,1,Ncols(D))));
        assert z ne 0;
        printf "INDEX|%o\n",IntegerToString(z,16);
    end for;
    print "DONE|PROJECT";
    quit;
end if;

ps := Numbers("primes.txt");
assert #ps eq 324 and #Seqset(ps) eq #ps and &and[IsPrime(p) : p in ps];
r := ranks[part];
R := r+16;
offset := [0,20,60][part]*105;
data := [* *];
for p in ps do
    nums := Numbers(Sprintf("rows-%o.txt",p));
    assert #nums eq 2*89*105;
    k := GF(p);
    rows := [Matrix(k,r,105,nums[o+1..o+105*r])
             where o is offset+j*89*105 : j in [0,1]];
    both := VerticalJoin(rows);
    assert Rank(both) eq R and &and[Rank(X) eq r : X in rows];
    Append(~data,<RowSubmatrix(EchelonForm(both),1,R),rows[1],rows[2]>);
end for;

// Reconstruct a basis of an integral subspace by CRT and lattice reduction.
// The echelon pivots and the outcome at every unused prime are checked.
function Recover(j,n,T)
    rank := j eq 0 select R else r;
    width := j eq 0 select 105 else R;
    M := &*ps[1..n];
    A := ZeroMatrix(ZZ,rank,width);
    for h in [1..n] do
        p := ps[h];
        W := data[h][j+1];
        if j ne 0 then
            W := EchelonForm(Solution(ChangeRing(T,GF(p)),W));
        end if;
        assert ColumnSubmatrix(W,1,rank) eq IdentityMatrix(GF(p),rank);
        A +:= ((M div p)*InverseMod(M div p,p))*ChangeRing(W,ZZ);
    end for;
    A := Matrix(ZZ,rank,width,[a mod M : a in Eltseq(A)]);
    V := VerticalJoin(A,M*RowSubmatrix(IdentityMatrix(ZZ,width),rank+1,width-rank));
    L := LLL(V : Delta:=0.77);
    B := RowSubmatrix(L,1,rank);
    if j ne 0 then B := B*T; end if;
    for h->p in ps do
        X := ChangeRing(B,GF(p));
        assert Rank(X) eq rank;
        assert Rank(VerticalJoin(X,data[h][j+1])) eq rank;
    end for;
    PrintFile(File(part,j),Join([IntegerToString(x) : x in Eltseq(B)]," ") : Overwrite:=true);
    printf "MATCH|%o|%o|%o|%o|%o\n",part,j,rank,n,#ps-n;
    return B;
end function;

T := Recover(0,part eq 3 select 40 else 28,0);
A := Recover(1,256,T);
C := Recover(2,256,T);
print "DONE|PROJECT";
quit;
