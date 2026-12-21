\\ Relative Hunter coordinates for the degree-514 equation.
\\ Read input.bin (primal.bin format). The benchmark uses degree514.gp.
\\ The output primal.bin has 512 centered representatives, then 1, sqrt(2).
default(realprecision,600);
default(recover,0);
n=257; N=2*n; d=N-2; t0=getwalltime();
P=read("input.bin"); T=P[1]; X=P[2];
check(b,s) = if(!b,print("FAILED: ",s);quit(1));
maxabs(M) = vecmax(vector(#M,j,vecmax(abs(M[,j]))));
check(matsize(X)==[N,N],"wrong embedding dimensions");
bench=(type(T)=="t_INT" && T==0);
{
 if(bench,
   \\ The benchmark order has basis z^i and sqrt(2)*z^i. Mix by L*L~
   \\ with L unit lower triangular and all entries below the diagonal 1.
   T=matrix(N,N,i,j,min(i,j));
   X=X*T;
   base=matrix(N,2,i,j,i==1+(j-1)*n);
   print("Benchmark in a mixed power basis"),
   Y=read("dual_basis.bin")[1];
   base=matconcat([Y[n+1,]~/4,Y[1,]~/4]);
   print("D193 root field in H07 coordinates")
 );
}
B=matsolve(T,base);
check(denominator(B)==1 && T*B==base,"subfield coordinates");
print("Coordinates of 1 and sqrt(2), nonzero entries ",vector(2,j,sum(i=1,N,B[i,j]!=0)));
\\ One real root in each block, followed by sqrt(2)*Re, sqrt(2)*Im.
emb(i)=if(i==1,1,if(i%2,0,sqrt(2)));
E=matrix(N,2,i,j,emb((i-1)%n+1)*if(j==1,1,if(i<=n,1,-1)*sqrt(2)));
check(maxabs(X*B-E)<1e-100,"subfield embedding");
A=matdiagonal([1/2,1/4])*E~*X;
R=round(A);
check(maxabs(A-R)<1e-100 && R*B==n*matid(2),"relative trace");
\\ An integral change of basis putting the subfield last.
H=mathnf(B~,1);
check(H[1]==matid(2),"subfield is not saturated");
W=(H[2]~)^(-1);
check(denominator(W)==1 && W[,d+1..N]==B && H[2]~*W==matid(N),"basis completion");
W=W[,1..d];
print("Quotient rank ",#W,", lift coefficient bits ",exponent(maxabs(W))+1);
\\ Subtract the K-component Tr/257. The numerical reduction only
\\ supplies candidates. Keep integer coordinates for exact recovery.
center(M)=M-B*round((R*M)/n);
W=center(W);
Z=X*W-E*((R*W)/n);
check(maxabs(E~*Z)<1e-80,"relative projection");
print("Projecting complete at ",(getwalltime()-t0)\1000," s");
\\ PARI flag 1 avoids the recursive routine when it reaches its stack limit.
flag=(getenv("RELATIVE_CLASSICAL")=="1");
print("PARI qflll flag ",flag);
L=qflll(round(Z*2^200),flag);
check(matsize(L)==[d,d] && abs(matdet(L))==1,"unimodular change");
C=center(W*L);
check(maxabs(R*C)<=128 && abs(matdet(concat(C,B)))==1,"centered complete basis");
print("Centered lift verified at ",(getwalltime()-t0)\1000," s");
D=concat(C,B);
M=X*D; U=T*D;
check(U[,d+1..N]==base && maxabs(matdiagonal([1/2,1/4])*E~*M-R*D)<1e-80,"lift trace");
lengths=vector(d,j,norml2(M[,j]));
J=vecmin(lengths,&ind);
print("Minimum centered column T2 ",precision(J,20)," at ",ind," with trace ",(R*C)[,ind]~);
print("Median centered column T2 ",precision(vecsort(lengths)[d/2],15));
{
 if(bench,
   my(z=matrix(N,1,i,j,i==2)[,1], inv=matrix(N,1,i,j,(i==N)-(i==n))[,1]);
   my(v=U[,ind]);
   check(v==z || v==-z || v==inv || v==-inv,"benchmark winner");
   print("Benchmark winner is ",if(v==z||v==-z,"z","1/z")," up to sign"),
   my(V=precision(M,120));
   check(abs(log(abs(matdet(V)))/log(2)-2913/2)<1e-55,"D193 covolume");
   print("Covolume agrees with the field discriminant")
 );
}
write("choices.gp","choices = ",[[ind,0,0,0,0,0]],";");
write("h08_choice.gp","RJ = ",ind,";");
writebin("primal.bin",[U,M]);
print("Completed at ",(getwalltime()-t0)\1000," s");
quit
