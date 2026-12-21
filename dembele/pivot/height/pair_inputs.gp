\\ Shared inputs from the certified relative514 run. The exact replay
\\ verifies T, U, W and the relative trace F on the H07 basis.
n=257; N=2*n;
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
maxabs(M)=vecmax(vector(#M,j,vecmax(abs(M[,j]))));
Y=read("dual_basis.bin")[1];
[T,U,W,F]=read("coordinates.gp");
base=matconcat([Y[n+1,]~/4,Y[1,]~/4]);
check(F*base==n*matid(2),"subfield trace");
Z=matconcat([T-base*round(F*T/n),U[,1..N-2],W[,1..N-2]]);
check(denominator(Z)==1 && round(F*Z/n)==0,"centered lifts");
{
 my(seen=Map(), keep=List(), v);
 for(j=1,#Z,
   v=Z[,j];
   if(v!=0 && !mapisdefined(seen,v),
     listput(keep,j); mapput(seen,v,j); mapput(seen,-v,j))
 );
 check(#keep==1474 && keep[2]==2,"class list");
 Z=matrix(N,#keep,i,j,Z[i,keep[j]])
}
m=#Z; pairs=m*(m-1)/2;
print("Centered classes ",m,", unordered pairs ",pairs);
