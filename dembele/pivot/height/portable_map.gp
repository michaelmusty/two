\\ Recover a centered equation and its D193 map by exact traces.
\\ The input change is written as rows in the original projected basis.
default(recover,0);
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
maxabs(M)=vecmax(vector(#M,j,vecmax(abs(M[,j]))));
N=514; n=N/2;
[A,B,J,H,E,F,thvec]=read("portable.bin");
[U,W]=read("initial.gp");
read("change.gp"); read("choice.gp");
check(matsize(BKZU)==[512,512] && denominator(BKZU)==1 && 1<=RJ && RJ<=512,"selection");
e=E[,1]; z=U[,1..N-2]*BKZU[RJ,]~;
z-=E*round(F*z/n);
check(denominator(z)==1 && n*z!=E*(F*z) && vecmax(abs(F*z))<=128,"primitive centered lift");
print("Selected column ",RJ," with relative trace ",(F*z)~);
\\ The columns e,Ae,... are a rational basis. Use small modular images
\\ only to propose multiplication by z, then check its action exactly.
proposal(p)={
  my(D=Mod(A,p),C=matrix(N,N),V=matrix(N,N),a=Mod(e,p),b=Mod(z,p));
  for(j=1,N,C[,j]=a;V[,j]=b;a=D*a;b=D*b);
  matsolve(Mod(C~,p),Mod(V~,p))~
}
{
  my(p=2^62,T);
  for(i=1,3,
     p=nextprime(p+1);
     T=if(i==1,proposal(p),chinese(T,proposal(p)));
     M=centerlift(T);
     if(M*e==z && M*A==A*M,break)
  )
}
check(denominator(M)==1 && M*e==z && M*A==A*M,"multiplication by the column");
print("Verified the multiplication matrix, maximum entry bits ",exponent(maxabs(M))+1);
\\ Relative traces of z^i and thvec*z^i in the basis 1,rho.
D=matdiagonal([1/2,1/4])*matconcat([thvec,J*thvec])~*H;
check(denominator(D)==1,"integral trace rows");
t=matrix(2,n+1); u=t; w=e;
for(i=1,n+1,t[,i]=F*w;u[,i]=D*w;w=M*w);
mul(a,b)=[a[1]*b[1]+2*a[2]*b[2],a[1]*b[2]+a[2]*b[1]]~;
g=matrix(2,n+1); g[,1]=[1,0]~;
for(k=1,n,g[,k+1]=-sum(i=1,k,mul(g[,k+1-i],t[,i+1]))/k);
numer=matrix(2,n);
for(k=0,n-1,numer[,k+1]=sum(i=0,k,mul(g[,k+1-i],u[,i+1])));
check(denominator([g,numer])==1 && g[2,]!=0,"equation and map");
write("reduced_poly.gp","RJ = ",RJ,";");
write("reduced_poly.gp","TenthPassCoordinates = ",z~,";");
write("reduced_poly.gp","gU = ",Vecrev(g[1,]),";");
write("reduced_poly.gp","gV = ",Vecrev(g[2,]),";");
write("reduced_poly.gp","psiU = ",Vecrev(numer[1,]),";");
write("reduced_poly.gp","psiV = ",Vecrev(numer[2,]),";");
print("Recovered the integral equation and map");
quit
