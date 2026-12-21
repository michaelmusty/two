\\ D193 only. Run in the first field/ directory with RELATIVE_OTHER
\\ pointing to primal.bin from the second relative reduction, or
\\ run with RELATIVE_OTHER unset in an extracted exact archive.
default(realprecision,600);
default(recover,0);
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
n=257; N=2*n; d=N-2; bound=3190;
read("BC.gp"); Y=read("dual_basis.bin")[1];
{
 if(getenv("RELATIVE_OTHER"),
   P=read("input.bin"); T=P[1]; X=P[2];
   P=read("primal.bin"); U=P[1]; E=P[2][,d+1..N];
   W=read(getenv("RELATIVE_OTHER"))[1];
   R=round(matdiagonal([1/2,1/4])*E~*X);
   F=matsolve(T~,R~)~,
   [T,U,W,F]=read("coordinates.gp")
 )
}
fullbasis(H)=matsize(H)==[N,N] && denominator(H)==1 && abs(matdet(H))==1;
check(fullbasis(T) && fullbasis(U) && fullbasis(W),"three bases relative to H07");
print("Verified all three integral bases against H07");
base=matconcat([Y[n+1,]~/4,Y[1,]~/4]);
V=4*matconcat([concat(2*By[1..n],Bx[1..n])~,concat(Bx[1..n],By[1..n])~]);
check(Y*F~==V && F*base==n*matid(2) && denominator(F)==1,"D196 trace map");
check(U[,d+1..N]==base && W[,d+1..N]==base,"subfield columns");
\\ The two lifts of the pass-nine winner are already known.
old=T-base*round((F*T)/n);
check((U[,1]==old[,2] || U[,1]==-old[,2]) && (W[,1]==old[,2] || W[,1]==-old[,2]),"old winner");
Z=matconcat([old,U[,1..d],W[,1..d]]);
check(denominator(Z)==1 && round(F*Z/n)==0,"integral centered lifts");
{
 my(seen=Map(), keep=List(), v);
 for(j=1,#Z,
   v=Z[,j];
   if(v!=0 && !mapisdefined(seen,v),
     listput(keep,j); mapput(seen,v,j); mapput(seen,-v,j));
   if(j==N || j==N+d || j==N+2*d,print("Distinct nonzero classes up to sign after column ",j,": ",#keep))
 );
 check(keep[6]==6,"column for A");
 Z=matrix(N,#keep,i,j,Z[i,keep[j]]);
}
m=#Z;
p=nextprime(2^62);
while(p%8!=1 && p%8!=7,p=nextprime(p+1));
check(isprime(p),"split prime");
r=sqrt(Mod(2,p));
print("Prime ",p," with root ",lift(r));
\\ H07 coordinates in the l basis as in h08_exact.gp.
D=matsolve(Mod(Y~,p),Mod(Z,p));
check(Mod(Y~,p)*D==Mod(Z,p),"modular solve");
L=F*Z;
idx(i,j)=if(i>j,idx(j,i),(i-1)*n-(i-1)*(i-2)/2+j-i+1);
form(h)={
  my(C=4*(D[n+1..N,]+h*D[1..n,]),B,G,t,H);
  B=matrix(n,n,i,j,Mod(Bx[idx(i,j)],p)+h*By[idx(i,j)]);
  G=B*C; t=G[1,];
  check(t==Mod(L[1,],p)+h*L[2,],"all first traces");
  H=n*(C~*G)-t~*t;
  check(H==H~,"symmetric pairing");
  \\ (n-1)*g[n]^2-2*n*g[n-1] for A, coefficients numbered from 1.
  check(H[6,6]==-56617408+74485536*h,"second trace of A");
  lift(H)
}
H1=form(r); H2=form(-r);
print("Both first trace lists and both residues for A verified");
test(i,j,s)={
  my(a=H1[i,i],b=H2[i,i]);
  if(j,a+=H1[j,j]+s*2*H1[i,j]; b+=H2[j,j]+s*2*H2[i,j]);
  abs(centerlift(Mod(a*b,p)))
}
left=List();
{
 my(t,lo=p,where,count=0);
 for(i=1,m,
   t=test(i,0,0); count++;
   if(t<lo,lo=t; where=[i,0,0]);
   if(4*t<(n*bound)^2,listput(left,[i,0,0,t]))
 );
 print("Singles ",count,", least absolute residue ",lo," at ",where);
 for(i=1,m,for(j=i+1,m,forstep(s=-1,1,2,
   t=test(i,j,s); count++;
   if(t<lo,lo=t; where=[i,j,s]);
   if(4*t<(n*bound)^2,listput(left,[i,j,s,t]))
 )));
 check(count==m^2,"number of tests");
 print("Total ",count,", least absolute residue ",lo," at ",where);
 print("Required 4*residue < ",(n*bound)^2);
 print("Survivors ",#left," ",Vec(left))
}
\\ For small second traces use the third centered power sum. Recover
\\ its norm modulo two primes from the D193 relative polynomial.
read("fAB.gp"); read("x01_modp.gp");
paircol(k)={
 my(v=left[k]);
 Z[,v[1]]+if(v[2],v[3]*Z[,v[2]],0)
}
cubes(q,J)={
 my(h=lift(sqrt(Mod(2,q))),Dq=matsolve(Mod(Y~,q),Mod(J,q)),S,c,g,t,t2,t3);
 my(a=vector(#J,i,1),b=vector(#J,i,1),fj=F*J);
 check(isprime(q) && Mod(h^2-2,q)==0,"prime for third traces");
 for(e=1,2,
   if(e==2,h=q-h);
   S=modp_setup(q,h);
   for(k=1,#J,
     c=4*(Dq[n+1..N,k]+h*Dq[1..n,k]);
     g=modp_gpsi(S,modp_elt(S,c))[1];
     t=-polcoef(g,n-1);
     check(t==Mod(fj[1,k]+h*fj[2,k],q),"first Newton sum");
     t2=t^2-2*polcoef(g,n-2);
     t3=t^3-3*t*polcoef(g,n-2)-3*polcoef(g,n-3);
     a[k]*=n*t2-t^2;
     b[k]*=n^2*t3-3*n*t*t2+2*t^3
   )
 );
 for(k=1,#J,check(abs(centerlift(a[k]))==left[k][4],"second Newton sum"));
 print("Newton sums verified at ",q);
 b
}
{
 if(#left,
   my(J=matconcat(vector(#left,k,paircol(k))),q=nextprime(p+1),b1,b2,low);
   while(q%8!=1 && q%8!=7,q=nextprime(q+1));
   b1=cubes(p,J); b2=cubes(q,J);
   low=vecmin(vector(#left,k,abs(centerlift(chinese(b1[k],b2[k])))));
   print("Least absolute cubic residue ",low,", required 8*residue < ",n^4*bound^3);
   check(8*low>=n^4*bound^3,"unresolved directions")
 )
}
print("Excluded every listed R-affine family");
\\ Allow coefficients in K subject only to integrality of the result.
\\ The first 128 coordinate functionals and their multiples by rho
\\ yield 64 R-valued determinants which vanish on the subfield.
linear_forms()={
  my(l=64,h=2*l,q=nextprime(p+1),V,Q,L0,L1,a,b,D0,D1);
  V=matconcat([2*Y[n+1..N,1..h];Y[1..n,1..h]]);
  Q=centerlift(chinese(matsolve(Mod(Y,p),Mod(V,p)),matsolve(Mod(Y,q),Mod(V,q))));
  check(Y*Q==V && denominator(Q)==1,"rho times dual coordinates");
  check(Q~*base==base[1..h,]*[0,2;1,0],"rho on the subfield");
  L0=Q~*Z; L1=Z[1..h,]; a=base[1..h,2]; b=base[1..h,1];
  D0=matrix(l,m); D1=matrix(l,m);
  for(k=1,l,
    my(i=2*k-1,j=2*k);
    D0[k,]=a[i]*L0[j,]+2*b[i]*L1[j,]-a[j]*L0[i,]-2*b[j]*L1[i,];
    D1[k,]=a[i]*L1[j,]+b[i]*L0[j,]-a[j]*L1[i,]-b[j]*L0[i,]
  );
  print("Verified multiplication by sqrt(2) for ",h," coordinate functionals");
  [D0,D1]
}
fns=linear_forms(); D0=fns[1]; D1=fns[2];
coprime_norms(i,j,s)={
  my(g=0,u,v);
  for(k=1,64,
    u=D0[k,i]; v=D1[k,i];
    if(j,u+=s*D0[k,j]; v+=s*D1[k,j]);
    g=gcd(g,u^2-2*v^2);
    if(g==1,return(1))
  );
  0
}
{
 my(bad=List(),count=0);
 for(i=1,m,
   if(!coprime_norms(i,0,0),listput(bad,[i,0,0]));
   count++;
   for(j=i+1,m,forstep(s=-1,1,2,
     if(!coprime_norms(i,j,s),listput(bad,[i,j,s]));
     count++
   ))
 );
 print("GCD of determinant norms is one for ",count-#bad," of ",count);
 if(#bad,print("Unresolved ",Vec(bad)));
 check(count==m^2 && #bad==0,"possible denominators")
}
print("Excluded all integral generators in every listed K-affine family");
if(getenv("RELATIVE_SAVE"),write(getenv("RELATIVE_SAVE"),[T,U,W,F]));
quit
