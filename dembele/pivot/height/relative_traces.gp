\\ Independent exact checks on relative_basis.gp, using D196 for the real field.
\\ Run in a directory containing input.bin and primal.bin.
default(realprecision,600);
default(recover,0);
n=257; N=2*n; d=N-2;
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
P=read("input.bin"); T=P[1]; X=P[2];
Q=read("primal.bin"); U=Q[1]; M=Q[2];
bench=(type(T)=="t_INT" && T==0);
if(bench,T=matid(N));
D=matsolve(T,U);
check(denominator(D)==1 && T*D==U && abs(matdet(D))==1,"full integral basis");
print("Exact unimodular change of the input basis");
{
 if(bench,
   F=matrix(2,N,i,j,n*(j==1+(i-1)*n));
   base=matrix(N,2,i,j,i==1+(j-1)*n),
   read("BC.gp");
   Y=read("dual_basis.bin")[1];
   base=matconcat([Y[n+1,]~/4,Y[1,]~/4]);
   \\ The embedding dot products suggest integer traces. Certify the
   \\ entire linear functional by its identity against the trace matrix.
   E=M[,d+1..N];
   R=round(matdiagonal([1/2,1/4])*E~*X);
   F=matsolve(T~,R~)~;
   V=4*matconcat([concat(2*By[1..n],Bx[1..n])~,concat(Bx[1..n],By[1..n])~]);
   check(Y*F~==V && matdet(Mod(Y,1000000007))!=0,"D196 trace identity");
   print("Both trace components verified against D196")
 );
}
check(U[,d+1..N]==base && F*base==n*matid(2),"subfield basis");
R=F*U[,1..d];
check(denominator(R)==1 && vecmax(vector(d,j,vecmax(abs(R[,j]))))<=128,"trace range");
print("All 512 lifts have centered integral trace");
{
 if(!bench,
   \\ Compare classes up to sign by comparing their unique centered lifts.
   my(old=T-base*round((F*T)/n), seen=Map(), idx=List(), fresh=List());
   for(j=1,N,mapput(seen,old[,j],j);mapput(seen,-old[,j],j));
   for(j=1,d,
      if(U[,j]==old[,2] || U[,j]==-old[,2],listput(idx,j));
      if(!mapisdefined(seen,U[,j]),listput(fresh,j))
   );
   print("Pass-nine winner up to sign at ",Vec(idx));
   print("New classes up to sign vs pass ten: ",#fresh," of ",d);
   if(#fresh,
      my(t=vector(#fresh,i,norml2(M[,fresh[i]])),k,m);
      m=vecmin(t,&k);
      print("Lowest numerical T2 among new columns ",precision(m,16)," at ",fresh[k])
   )
 );
}
quit
