// Compute the length on the rank-two quotient using a pencil.
// P=3 uses the integral coordinate correction. P=2 is a diagnostic only.
// See local.md for the hypotheses and the meanings of the other primes.
SetQuitOnError(true); SetColumns(0);
load "ring4.m";
ZZ:=Integers();
p:=StringToInteger(GetEnv("P"));
prec:=StringToInteger(GetEnv("N"));
SetSeed(StringToInteger(GetEnv("SEED")));
R:=Integers(p^prec); k:=GF(p);
C:=func<X|ChangeRing(X,k)>;
function Piv(A)
    X:=EchelonForm(C(A));
    return [Min([j:j in [1..Ncols(X)]|v[j] ne 0]):v in Rows(X)|not IsZero(v)];
end function;
function Row(A,I)
    return Matrix([A[i]:i in I]);
end function;
function Col(A,I)
    return Transpose(Row(Transpose(A),I));
end function;
function Inv(M)
    V:=ChangeRing(ChangeRing(C(M)^-1,ZZ),R);
    I:=IdentityMatrix(R,Nrows(M));
    n:=1;
    while n lt prec do
        V:=V+V*(I-M*V);
        n*:=2;
    end while;
    assert V*M eq I;
    return V;
end function;
// Return a basis matrix with rows spanning the right kernel.
function RightNull(A)
    i:=Piv(A);
    assert #i eq Nrows(A);
    j:=[h:h in [1..Ncols(A)]|h notin i];
    D:=Inv(Col(A,i))*Col(A,j);
    U:=HorizontalJoin(-Transpose(D),IdentityMatrix(R,#j));
    B:=Col(U,[Index(i cat j,x):x in [1..Ncols(A)]]);
    assert IsZero(A*Transpose(B));
    return B;
end function;
function Lin(D,f)
    return &+[f[i]*D[i]:i in [1..16]];
end function;
function Pencil(D)
    v:=Nrows(D[1]); w:=Ncols(D[1]);
    for j in [1..200] do
        f,g:=Explode([[R!Random(0,p-1):i in [1..16]]:h in [1,2]]);
        a:=Lin(D,f); b:=Lin(D,g);
        if Rank(C(a)) eq v and Rank(C(b)) eq v and Rank(C(VerticalJoin(a,b))) eq w then
            return f,g;
        end if;
    end for;
    error "no pencil";
end function;
// Given matrices from degree d-1 to d, extend to degree d+1.
function Next(D,f,g)
    v:=Nrows(D[1]); w:=Ncols(D[1]);
    a:=Lin(D,f); b:=Lin(D,g);
    Q:=Transpose(RightNull(HorizontalJoin(-b,a)));
    I:=Piv(Transpose(VerticalJoin(a,b)));
    assert #I eq w;
    T:=Inv(Row(VerticalJoin(a,b),I));
    X:=RowSubmatrix(Q,1,w); Y:=RowSubmatrix(Q,w+1,w);
    Z:=[T*Row(VerticalJoin(M*X,M*Y),I):M in D];
    assert Lin(Z,f) eq X and Lin(Z,g) eq Y;
    assert &and[D[i]*Z[j] eq D[j]*Z[i]:i,j in [1..16] | j lt i];
    assert Rank(C(VerticalJoin(X,Y))) eq w+30;
    return Z;
end function;
function Lift(i,j)
    f:=Sprintf("refs/lift-%o-%o.txt",i,j);
    A:=Matrix(R,[20,40,29][i],105,[StringToInteger(x):x in Split(Read(f)," \n")]);
    assert Rank(C(A)) eq Nrows(A);
    return A;
end function;
D:=[ChangeRing(M,R):M in ir_X[3]];
f,g:=Pencil(D);
X:=Next(D,f,g);
Y:=Next(X,f,g);
function Base(tag)
    V:=Matrix(R,30,75,[StringToInteger(x):x in Split(Read("base" cat tag cat ".txt")," \n")]);
    assert Rank(C(V)) eq 30;
    S:=VerticalJoin(V*Lin(D,f),V*Lin(D,g));
    s:=ElementaryDivisors(S);
    assert #s eq 60 and 0 notin s;
    return [Valuation(ZZ!x,p):x in s|Valuation(ZZ!x,p) ne 0];
end function;
// Work in R. At each step divide the directions still
// zero modulo p by p. Keep track of the total precision loss.
function Sat(A,r,prior)
    rows:=[]; loss:=0;
    B:=A;
    repeat
        i:=Piv(Transpose(B));
        if #i gt 0 then
            L:=Row(B,i);
            c:=Piv(L);
            L:=Inv(Col(L,c))*L;
            rows cat:= Rows(L);
            assert #rows le r;
            B-:=Col(B,c)*L;
        end if;
        if #rows lt r then
            assert IsZero(C(B));
            loss+:=1;
            assert prior+loss lt prec-1;
            B:=Matrix(R,Nrows(B),Ncols(B),[(ZZ!x) div p:x in Eltseq(B)]);
        end if;
    until #rows eq r;
    U:=Matrix(rows);
    assert Rank(C(U)) eq r;
    assert IsZero(p^(prior+loss)*A*Transpose(RightNull(U)));
    return U,loss;
end function;
function Up(A,Z,prior)
    return Sat(VerticalJoin([A*M:M in Z]),Nrows(A)+30,prior);
end function;
function Sum(W,e)
    return VerticalJoin(VerticalJoin(W[1],W[2]),p^e*W[3]);
end function;
function volume(W,e,m,err)
    M:=Sum(W,e);
    d:=[x:x in ElementaryDivisors(M) | not IsZero(p^err*x)];
    assert #d eq 89+30*m and 0 notin d;
    v:=[Valuation(ZZ!x,p):x in d];
    return &+v,Max(v);
end function;
function im(H,V,W,err)
    J:=Piv(W);
    A:=H*V;
    X:=Col(A,J)*Inv(Col(W,J));
    assert IsZero(p^err*(X*W-A));
    return X;
end function;
function koszul(B,E,e,err)
    M:=Sum(B,e);
    N:=Sum(E,e);
    U,s:=Sat(Transpose(M),119,err);
    K:=RightNull(U);
    err+:=s;
    assert Nrows(K) eq 60 and IsZero(p^err*K*M);
    res:=[];
    for z in [f,g] do
        V:=Lin(Y,z);
        D:=im(B[1],V,E[1],err);
        for i in [2,3] do D:=DiagonalJoin(D,im(B[i],V,E[i],err)); end for;
        assert IsZero(p^err*(D*N-M*V));
        Append(~res,K*D);
    end for;
    F:=VerticalJoin(res);
    assert IsZero(p^err*F*N);
    d:=ElementaryDivisors(F);
    assert #d eq 120 and 0 notin d;
    v:=[Valuation(ZZ!x,p):x in d|Valuation(ZZ!x,p) ne 0];
    assert err+Max([0] cat v) lt prec;
    return s,v;
end function;
for j in [1,2] do
    name:=["A","C"][j];
    base:=Base(name);
    printf "BASE|%o|%o|%o\n",p,name,base;
    A:=[*Lift(i,j):i in [1..3]*];
    B:=[* *]; E:=[* *];
    err:=0;
    for a in A do
        b,l:=Up(a,X,0);
        c,m:=Up(b,Y,l);
        err:=Max(err,l+m);
        Append(~B,b);
        Append(~E,c);
    end for;
    if p ne 2 then assert err eq 0; end if;
    for e in (p eq 3 select [0,1,2] else [0]) do
        v0,m0:=volume(A,e,0,err);
        v1,m1:=volume(B,e,1,err);
        v2,m2:=volume(E,e,2,err);
        assert err+Max([m0,m1,m2]) lt prec;
        s,v:=koszul(B,E,e,err);
        assert s eq m1;
        if p ne 2 then assert &+[ZZ|t:t in v] eq v0-2*v1+v2; end if;
        printf "PENCIL|%o|%o|%o|%o|%o|%o\n",p,name,e,[v0,v1,v2],[err,s],v;
    end for;
end for;
print "DONE|LOCAL";
quit;
