\\ Prove f(Psi/g') = 0 over K[X]/(g) by bounded integer reconstruction.
\\ Read fAB.gp and candidate.gp (constant terms first). No lattice input.
read("fAB.gp"); read("candidate.gp");
n=#A-1;
if(#B!=n+1||#U!=n+1||#V!=n+1||#C!=n||#D!=n,error("degree mismatch"));
if(A[n+1]!=1||B[n+1]!=0||U[n+1]!=1||V[n+1]!=0||V==vector(n+1),error("leading terms or conjugate"));
weight(a,b)=abs(a)+2*abs(b);
rho=1;
while(sum(i=0,n-1,weight(U[i+1],V[i+1])*rho^i)>=rho^n,rho*=2);
wp=sum(i=0,n-1,weight(C[i+1],D[i+1])*rho^i);
wd=sum(i=1,n,i*weight(U[i+1],V[i+1])*rho^(i-1));
\\ Bound every term w(f_i)*wp^i*wd^(n-i) by a power of 2.
bits(a)=if(a,exponent(abs(a))+1,0);
bnd=bits(n+1)+vecmax(vector(n+1,i,bits(weight(A[i],B[i]))+(i-1)*bits(wp)+(n+1-i)*bits(wd)));
needed=ceil(bnd/61);
print("rho ",rho," bound exponent ",bnd," split primes required ",needed);
f0=Polrev(A);f1=Polrev(B);g0=Polrev(U);g1=Polrev(V);ps0=Polrev(C);ps1=Polrev(D);
test(p)={
  my(r=lift(sqrt(Mod(2,p))),a0=Mod(f0,p),a1=Mod(f1,p),gg,ff,dd,q);
  for(j=1,2,
    gg=Mod(g0+r*g1,p); dd=deriv(gg);
    if(poldegree(gcd(gg,dd))>0,return(0));
    q=Mod(Mod(ps0+r*ps1,p),gg)/Mod(dd,gg);
    ff=a0+r*a1;
    if(subst(ff,'x,q)!=0,error("nonzero remainder at ",p," image ",r));
    r=p-r;
  );
  1;
}
started=getwalltime();count=0;
{
 forprime(p=2^61+1,2^62-1,
   if(p%8!=1&&p%8!=7,next);
   if(!isprime(p)||!test(p),next);
   count++;
   if(count%1000==0||count==16||count==needed,print("accepted ",count," in ",(getwalltime()-started)/1000.," seconds"));
   if(count>=needed,break);
 );
 if(count<needed,error("too few primes"));
 print("CERTIFIED ",n," ",count," ",bnd);
}
quit
