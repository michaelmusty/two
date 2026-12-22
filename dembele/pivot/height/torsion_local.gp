\\ Divisibility over Z[sqrt(2)] after centering away 1 and sqrt(2).
read("torsion_columns.gp");
d=2^16;
P=n*U-E*(F*U); Q=J*P;
check(matrank(Mod(C,3))==N,"full rank at 3");
print("Rank of all columns modulo 3 is 514");
check(matrank(Mod(Q,2))==2 && matrank(Mod(Q[,3..n],2))==1,"projected rank");
check(sum(j=2,n,content(Q[,j])%2)==256,"primitive over rho");
print("Projected rank modulo rho is 2, with rank 1 on the 255 quadratic columns");
\\ z is divisible by rho iff rho*z is even. For differences it is
\\ enough to keep sixteen bits in each integer component.
val(x,y)=min(2*valuation(content(x),2)+1,2*valuation(content(y),2));
P=lift(Mod(P,d)); Q=lift(Mod(Q,d));
\\ Normalize one R-linear functional to 1 for each column.
\\ Use lambda(z)=(rho*z)[1]+rho*z[1].
L=P; W=Q;
{
 for(j=3,n,
    my(x=P[1,j],y=Q[1,j],z=1/Mod(y^2-2*x^2,d),a=y*z,b=-x*z);
    check(y%2==1,"unit functional");
    L[,j]=lift(a*P[,j]+b*Q[,j]);
    W[,j]=lift(a*Q[,j]+2*b*P[,j]);
    check(L[1,j]==0 && W[1,j]==1,"normalized")
 )
}
diffs(X,Y)={
 my(h=vector(31),s=List(),m=0);
 for(i=3,n-1, for(j=i+1,n,
     my(b=val(X[,i]-X[,j],Y[,i]-Y[,j]));
     check(b>=1 && b<=31,"distinct modulo 2^16");
     h[b]++;
     if(b>m,m=b;s=List());
     if(b==m,listput(s,[i-3,j-3]))
 ));
 print("Powers of rho and pair counts ",[[i,h[i]]|i<-[1..31], h[i]]);
 print("Maximal pairs ",Vec(s));
 check(m==13 && vecsum(h)==32385,"pair totals")
}
print("Simple differences");
diffs(P,Q);
print("Best multiples");
diffs(L,W);
\\ HNF of C Z^514 + 2^48 Z^514 suffices because the last
\\ nontrivial Smith exponent is below 48.
D=mathnfmodid(lift(Mod(C,2^48)),2^48);
V=apply(x->valuation(x,2),matsnf(D));
check(vecsum(V)==4099 && vecmax(V)==13,"2-part");
print("Smith exponents at 2 ",[[i,sum(j=1,N,V[j]==i)]|i<-Set(V)]);
print("Dyadic index exponent 4099, largest denominator exponent 13");
quit
