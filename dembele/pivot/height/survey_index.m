// One point per process. Compute a basis of each saturated image inside
// the corresponding common space, and check unused primes before taking indices.
SetQuitOnError(true); SetColumns(0);
ZZ := Integers(); name := GetEnv("WHICH");
n := StringToInteger(GetEnv("COUNT"));
assert n gt 0 and n le 304;
function ReadInts(file)
    return [StringToInteger(s) : s in Split(Read(file)," \n")];
end function;
ps := ReadInts("primes.txt");
assert #ps eq 324 and #Seqset(ps) eq 324 and &and[IsPrime(p):p in ps];
d := &*ps[1..n];
cc := [(d div p)*InverseMod(d div p,p) : p in ps[1..n]];
ranks := [20,40,29];
function Input(p)
    line := Read(Sprintf("rows/%o.txt",p));
    parts := [s : s in Split(line,"\n") | Index(s,name cat " ") eq 1];
    assert #parts eq 1;
    words := Split(parts[1]," ");
    assert words[1] eq name and #words eq 1425;
    return [StringToInteger(s) : s in words[2..#words]];
end function;
data := [Input(p) : p in ps];
printf "READ|%o|%o [%o]\n",name,n,Cputime();
function Recover(i)
    r := ranks[i]; t := r+16;
    A := Matrix(ZZ,t,105,ReadInts(Sprintf("lift-%o-0.txt",i)));
    offset := [0,20,60][i]*16;
    X := [Matrix(ZZ,r,16,v[1+offset..16*r+offset]) : v in data];
    if name eq "A" or name eq "C" then
        B := Matrix(ZZ,r,105,ReadInts(Sprintf("lift-%o-%o.txt",i,name eq "A" select 1 else 2)));
    else
        cols := &+[cc[h]*X[h] : h in [1..n]];
        cols := Matrix(ZZ,r,16,[x mod d : x in Eltseq(cols)]);
        V := VerticalJoin(HorizontalJoin(IdentityMatrix(ZZ,r),cols),
                HorizontalJoin(ZeroMatrix(ZZ,16,r),d*IdentityMatrix(ZZ,16)));
        L := LLL(V : Delta:=0.77);
        bits := [Ilog(2,Norm(v)) div 2 : v in Rows(L)];
        printf "HEIGHT|%o|%o|%o|%o [%o]\n",name,r,Max(bits[1..r]),Min(bits[r+1..t]),Cputime();
        B := RowSubmatrix(L,1,r)*A;
    end if;
    for h->p in ps do
        k := GF(p);
        S := ChangeRing(HorizontalJoin(IdentityMatrix(ZZ,r),X[h]),k)*ChangeRing(A,k);
        W := ChangeRing(B,k);
        assert Rank(W) eq r and Rank(S) eq r and Rank(VerticalJoin(W,S)) eq r;
    end for;
    printf "MATCH|%o|%o|%o [%o]\n",name,r,#ps,Cputime();
    return B;
end function;
one := Recover(1);
three := Recover(3);
two := Recover(2);
S := VerticalJoin(VerticalJoin(one,two),three);
H := HermiteForm(Transpose(S));
z := Abs(Determinant(RowSubmatrix(H,1,89)));
assert z ne 0;
for p in [2,3,7,29,31,673] do printf "TEST|%o|%o|%o\n",name,p,Rank(ChangeRing(S,GF(p))); end for;
printf "INDEX|%o|%o\n",name,IntegerToString(z,16);
printf "DONE|%o [%o]\n",name,Cputime();
quit;
