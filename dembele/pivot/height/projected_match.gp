\\ Tie the polynomial verified by h09/h11 to a particular centered class.
\\ Run with the same action and enclosures as projected_minimum.gp.
default(recover,0);
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
n=257; N=514; p=1000000007;
read("reduced_poly.gp");
[M,H,G,P,E,Rz]=read("action.bin");
[T,U,W,F]=read("coordinates.gp");
[A,out]=read("certified.bin");
target=matsolve(Mod(T,p),Mod(RT~,p));
w=0;
for(i=1,#P,if(Mod(P[,i],p)==target && T*P[,i]==RT~,check(!w,"duplicate class");w=i));
check(w!=0 && Rz[,w]==[-gU[n],-gV[n]]~,"class and trace");
print("Equation column ",w,", trace ",Rz[,w]~);
check(vecmax(abs(A[,w]))<=2048*2^out,"all conjugates bounded by 4096");
h0=Polrev(gU); h1=Polrev(gV); h=h0^2-2*h1^2;
B=2^16;
check(poldegree(h)==N && polcoef(h,N)==1 && sum(i=0,N-1,abs(polcoef(h,i))*B^i)<B^N,"root bound");
check(isprime(p) && p>B+4096,"prime size");
z=Mod(Mod('x,p),Mod(h,p));
rho=-subst(h0,'x,z)/subst(h1,'x,z);
check(rho^2==2,"subfield");
t=(subst(Polrev(psiU),'x,z)+rho*subst(Polrev(psiV),'x,z))/(subst(h0','x,z)+rho*subst(h1','x,z));
\\ Find an inverse substitution modulo p. Check the identity directly.
S=matrix(N,N); v=z^0;
for(j=1,N,S[,j]=Vecrev(lift(v),N)~; v*=t);
r=Polrev(lift(matsolve(Mod(S,p),Vecrev(lift(z),N)~)));
check(subst(r,'x,t)==z,"inverse substitution");
MM=Mod(M,p); u=Mod(E[,1],p); y=0*u;
forstep(j=N-1,0,-1,y=MM*y+polcoef(r,j)*u);
check(y==Mod(P[,w],p),"image in the ring of integers");
print("Inverse map checked modulo ",p,". Difference in every embedding below ",B+4096);
print("Equation and class agree");
quit
