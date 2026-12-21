// Continue the Newton expansion and canonical forms from script 41.
// Divide out the known integral contents before reducing modulo p.
G,cache := Form(cc_G,st_exps2,cache);
Pk := PolynomialRing(k);
function ReduceForm(f,N)
    g := p^Valuation(N,p);
    v := [ZZ!c : c in Eltseq(f)];
    assert &and[a mod g eq 0 : a in v];
    return (Pk![k!(a div g) : a in v])*(k!(N div g))^-1;
end function;
F4 := ReduceForm(F4,ci_NA); F7 := ReduceForm(F7,ci_NP);
u := [ReduceForm(f,1) : f in u];
pr2 := [ReduceForm(f,1) : f in pr2];
G := ReduceForm(G,1); ell := ReduceForm(ell,1);
nn := ReduceForm(nn,1); dd := ReduceForm(dd,1);
PZ := Pk; t := PZ.1; Tr := func<f,n | f mod t^n>;
Dl := Tr(2*F4^3*ell^2 + F7^2,TT);
Tser := Tr(-3*Dl*nn*dd,TT);


function Jets(X)
    return Matrix(k,[[Coefficient(x,i):i in [0..TT-1]]: x in X]);
end function;
function Series(M)
    return [PZ!Eltseq(v): v in Rows(M)];
end function;
function Subs(M)
    return Series(Matrix(Basis(RowSpace(M))));
end function;
function Times(X,v)
    return [Tr(f*v,TT):f in X];
end function;
function Pick(X)
    return PZ!Eltseq(Random(RowSpace(Jets(X))));
end function;
// Construct a product space with a known dimension. Stop at that rank.
function Mult(X,Y,r)
    L := RowSpace(Jets(Times(X,Y[1])));
    for j in [1..20] do
        if Dimension(L) ge r then break; end if;
        L +:= RowSpace(Jets(Times(X,Pick(Y))));
    end for;
    assert Dimension(L) eq r;
    return Series(Matrix(Basis(L)));
end function;
// Keep the v in V for which v*a belongs to b*W.
function Cut(V,W,a,b)
    L := KernelMatrix(VerticalJoin(Jets(Times(V,a)),Jets(Times(W,b))));
    return Series(ColumnSubmatrix(L,1,#V)*Jets(V));
end function;

K := [u];
for j in [2..9] do
    Append(~K,Mult(K[j-1],u,30*j-15));
end for;
// The square root is only needed up to a unit. Determine its series
// from the discriminant, then require that it extend to a 9-canonical form.
function Root9()
    ord := Min([i : i in [0..TT-1] | Coefficient(Tser,i) ne 0]);
    assert IsEven(ord);
    first := Coefficient(Tser,ord);
    s := [k!1];
    for i in [1..TT-ord-1] do
        a := Coefficient(Tser,ord+i)/first;
        Append(~s,(a - &+[k | s[j+1]*s[i-j+1] : j in [1..i-1]])/2);
    end for;
    partial := Vector(k,[k | 0 : i in [1..ord div 2]] cat s);
    X := Jets(K[9]);
    assert Ncols(X)-ord div 2 gt 270;
    v := Solution(ColumnSubmatrix(X,1,TT-ord div 2),partial);
    V := PZ!Eltseq(v*X);
    assert Tr(first*V^2,TT) eq Tser;
    return V;
end function;
S9 := Root9();
// First saturate together with the defining relations. The 28 rows
// through Z in the original presentation lose rank at 7.
function Clear(r)
    d := LCM([Denominator(QQ!x):x in r]);
    return [ZZ!(d*x):x in r];
end function;
Rz := ChangeRing(Saturation(Matrix(ZZ,[Clear(r):r in rows cat D17_extra_rows])),k);
Z := Subs(Rz*Jets(pr2));
B := Subs(Matrix(k,B3_linear_rows)*Jets(u));
ver := [&+[ToK(r[j])*pr2[j] : j in [1..136]] : r in veronese_section_rows];
QE := K[2];
for i in [2..3] do QE := Cut(QE,K[2],ver[i],ver[1]); end for;
printf "spaces %o %o %o [%o]\n",#Z,#B,#QE,Cputime();
assert #Z eq 28 and #B eq 7 and #QE eq 27;

// Represent H^0(n Z + b B + e E + j P - m K) by V/h.
// Pole divisors lie in products of the selected denominators.
// A negative coefficient of B here is always -1.
function Space(n,b,e,j,m,r)
    attempt := 0;
    repeat
        attempt +:= 1; assert attempt le 8;
        KP := Series(KernelMatrix(ColumnSubmatrix(Jets(u),1,j))*Jets(u));
        d := 2*n+Max(0,b)+2*e+1-m;
        W := K[d];
        if b lt 0 then W := Mult(K[d-1],B,30*d-24); end if;
        V := W; h := PZ!1;
        for cond in [<Z,n>,<B,Max(0,b)>,<QE,e>,<KP,1>] do
            if cond[2] eq 0 then continue; end if;
            z := cond[1]; t0 := cond[2];
            order := z eq KP select j else 0;
            for tries in [1..40] do
                q := Tr(Pick(z)^t0,TT);
                if Coefficient(q,order) ne 0 then break; end if;
            end for;
            assert Coefficient(q,order) ne 0;
            assert &and[Coefficient(q,i) eq 0 : i in [0..order-1]];
            h := Tr(h*q,TT);
            for i in [1..3] do
                old := #V;
                V := Cut(V,W,Tr(Pick(z)^t0,TT),q);
                if #V eq old and i gt 1 then break; end if;
            end for;
        end for;
    until #V eq r;
    assert Rank(Jets(V)) eq r;
    assert #V eq r;
    return V,h;
end function;

// m = 0 for A, m = 1 for C. D' = K - D.
// Images of b W, 2a U and psi H in the common target.
// Clear ell*G^3*n*h*j*l. Signs are immaterial for rank.
for m in [0,1] do
    W,h := Space(2,3*m,0,1+3*m,m,20);
    U,j := Space(3,3*m,0,4+3*m,m,40);
    H,l := Space(2,3*m-1,1,1+3*m,m,29);
    RW := Jets(Times(W,Tr(F7*nn*j*l,TT)));
    RU := Jets(Times(U,Tr(2*F4*ell*G*nn*h*l,TT)));
    RH := Jets(Times(H,Tr(S9*h*j,TT)));
    mat := VerticalJoin(VerticalJoin(RW,RU),RH);
    assert [Rank(RW),Rank(RU),Rank(RH)] eq [20,40,29];
    assert Rank(mat) le 89;
    // Twist all three source spaces by K. If the trace model applies,
    // the dual line bundle upstairs has negative degree after this twist.
    X := Mult(W,u,50);
    Y := Mult(U,u,70);
    ZH := Mult(H,u,59);
    N := VerticalJoin(VerticalJoin(Jets(Times(X,Tr(F7*nn*j*l,TT))),
                   Jets(Times(Y,Tr(2*F4*ell*G*nn*h*l,TT)))),
                   Jets(Times(ZH,Tr(S9*h*j,TT))));
    assert Rank(N) le 119;
    printf "COVER|%o|%o|%o|%o\n",p,m eq 0 select "A" else "C",Rank(mat),Rank(N);
end for;
print "DONE|COVER";
quit;
