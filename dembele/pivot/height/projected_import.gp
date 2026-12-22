\\ Lift a block reduction on the projected D193 field basis.
\\ source.bin is the default output of relative_basis.gp, coordinates.gp
\\ is from the checked relative514 archive. The original bases are read-only.
default(realprecision,600);
default(recover,0);
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
maxabs(M)=vecmax(vector(#M,j,vecmax(abs(M[,j]))));
n=257; d=512; N=514;
[T,U,W,F]=read("coordinates.gp");
P=read("source.bin"); X=P[2];
check(P[1]==U && matsize(X)==[N,N],"source basis");
base=U[,513..514]; E=X[,513..514];
check(F*base==n*matid(2) && maxabs(F*U[,1..d])<=128,"source traces");
read("rows.txt.U.gp");
L=BKZU~;
check(matsize(L)==[d,d] && denominator(L)==1 && abs(matdet(L))==1,"integral basis change");
R=F*U[,1..d]; Q=round((R*L)/n);
D=matconcat([L,matrix(d,2);-Q,matid(2)]);
M=U*D; A=X*D;
check(M[,513..514]==base && M[,1..d]==U[,1..d]*L-base*Q,"lift");
check(maxabs(F*M[,1..d])<=128 && denominator(M)==1,"trace centering");
check(maxabs(matdiagonal([1/2,1/4])*E~*A-F*M)<1e-90,"trace agreement");
print("Unimodular change verified. All 512 lifts have centered integral trace.");
\\ Check the identity of the shorter elements against all three old bases.
{
 my(seen=Map(),fresh=List(),Z=matconcat([T,U[,1..d],W[,1..d]]),v);
 Z=Z-base*round((F*Z)/n);
 for(i=1,#Z,v=Z[,i];if(v!=0,mapput(seen,v,1);mapput(seen,-v,1)));
 check(#seen==2*1474,"old classes");
 for(j=1,d,if(!mapisdefined(seen,M[,j]),listput(fresh,j)));
 print("New classes up to sign vs original 1474: ",#fresh);
 for(h=1,2,
    my(ids=if(h==1,[1..d],Vec(fresh)),k,j,best);
    if(#ids,
       best=vecmin(vector(#ids,i,norml2(A[,ids[i]])),&k);
       j=ids[k];
       print(if(h==1,"Overall","New")," numerical minimum T2 ",precision(best,18)," at ",j," trace ",(F*M[,j])~)
    )
 )
}
writebin("primal.tmp",[M,A]);
print("Centered import complete");
quit
