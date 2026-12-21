\\ Lower bounds on the first 152 columns and up to two additions.
\\ All matrix inequalities are checked by integer arithmetic.
default(recover,0); default(realprecision,80);
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
n=257; N=2*n; k=152; t0=getwalltime();
[A,out]=read("certified.bin");
m=#A; b=50; g=24; z=2^b; scale=2^g;
check(out>b && 2*n*4096*4*scale<z,"entry error");
X=A>>(out-b);
check(vecmax(vector(m,j,vecmax(abs(X[,j]))))<=2048*z,"real and imaginary bounds");
\\ L is a lower bound for the scaled Gram form on each set of k+2
\\ columns. Each entry differs by less than two before the diagonal shift.
lower(k0)={
 my(Y=X[(k0-1)*n+1..k0*n,],s=Y[1,],L);
 forstep(i=2,n,2,s+=2*Y[i,]);
 L=(n*(2*(Y~*Y)-Y[1,]~*Y[1,])-s~*s)\(n*2^(2*b-g));
 L-=2*(k+2);
 check(L==L~,"symmetric lower bound");
 L
}
\\ U/h is unit upper triangular. A numerical square completion
\\ proposes U. The diagonal lower bounds on U^t B U are exact.
h=2^56;
project(L)={
 my(B=L[1..k,1..k],C=L[1..k,k+1..m],D=L[k+1..m,k+1..m]);
 my(J=qfcholesky(1.*B),U,Z,d,t=2^200,H,F);
 U=round(h*J^(-1)*matdiagonal(vector(k,i,J[i,i])));
 check(denominator(U)==1 && U==matrix(k,k,i,j,if(j>i,U[i,j],h*(i==j))),"unit triangular");
 Z=U~*B*U;
 d=vector(k,i,2*Z[i,i]-vecsum(abs(Z[i,])));
 check(vecmin(d)>0,"positive prefix bound");
 H=U~*C;
 F=D-(H~*matdiagonal(vector(k,i,ceil(t/d[i])))*H)\t;
 F-=2;
 check(F==F~,"symmetric lower bound after projection");
 [d,F]
}
for(e=1,2,res=project(lower(e));if(e==1,u1=res[1];G1=res[2],u2=res[1];G2=res[2]);print("Projected real place ",e," at ",(getwalltime()-t0)\1000," s"));
bound=3190;
{
 my(low=vecmin(vector(k,i,sqrtint(4*u1[i]*u2[i])\(scale*h^2))));
 print("Least integer lower bound in the prefix ",low);
 check(low>=bound,"prefix bound")
}
writebin("prefix-gram.bin",[G1,G2,scale]);
print("Gram bounds saved");
quit
