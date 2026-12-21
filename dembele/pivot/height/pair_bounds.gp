\\ Certify all archimedean embeddings by the exact theta action.
default(recover,0);
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
maxabs(M)=vecmax(vector(#M,j,vecmax(abs(M[,j]))));
n=257; N=2*n; t0=getwalltime();
[M,H,G,P,E,Rz]=read("action.bin");
[X,D,out]=read("places.bin");
s=2^31*3^24*(7*701*2459*14423*1783867*5620469)^4;
q=2^out;
check(denominator(X)==1 && denominator(D)==1 && matsize(X)==[N,N] && #D==N,"integer proposals");
\\ Each real place is followed by 128 pairs of real and imaginary rows.
realrow(i)=((i-1)%n==0);
imrow(i)=((i-1)%n && ((i-1)%n)%2==0);
w=vector(N,i,if(realrow(i),1,if(imrow(i),-2,2)));
a=vector(N,i,if(imrow(i),D[i-1],D[i]));
b=vector(N,i,if(realrow(i),0,if(imrow(i),-D[i],D[i+1])));
{
 for(i=1,N,for(j=1,i-1,
   check((a[i]-a[j])^2+(b[i]-b[j])^2>q^2,"separation of theta values")
 ))
}
print("All 514 proposed scaled eigenvalues separated by more than 1");
\\ For Z=X/q, bound Z^(-1) via G times the error in the trace pairing.
B=maxabs(X)/q; JX=X;
for(i=1,N,JX[i,]=w[i]*X[i,]);
err=N^2*maxabs(G)*maxabs(X~*JX-q^2*H)/q^2;
print("Trace inverse test upper exponent ",exponent(err)+1);
check(err<1/2,"inverse residual");
invbound=4*N^2*maxabs(G)*B;
\\ The real blocks of D are [Re -Im; Im Re] acting on real and imaginary rows.
DX=X;
{
 for(i=1,N,
   DX[i,]=a[i]*X[i,]-b[i]*X[if(imrow(i),i-1,min(N,i+1)),]
 )
}
delta=2*N*invbound*maxabs(q*(X*M)-s*DX)/(q^2*s);
print("Scaled eigenvector residual upper exponent ",exponent(delta)+1);
check(delta<1/8,"eigenvector residual");
unit=X*E;
eps=2*vecmax(vector(N,i,abs(unit[i,1]-q*(!imrow(i)))))/q;
r=eps+2*delta/(1-delta);
check(r<1/2,"normalization at 1");
rowerr=(r/(1-r))*2*N*B;
check(rowerr*maxabs(E)<1/4,"rho precision");
check(vecmin(vector(2,k,(-1)^(k-1)*unit[1+(k-1)*n,2]))>q,"rho on real places");
{
 for(i=1,N,if(!imrow(i),
   check(if(i<=n,1,-1)*unit[i,2]>q,"rho on all places")
 ))
}
errcol=rowerr*maxabs(P);
print("Uniform absolute error in each embedding of all ",#P," columns below 2^",exponent(errcol)+1);
check(errcol<2^-52,"column precision");
A=X*P;
check(maxabs(A)<q*2048,"individual real and imaginary components");
\\ Independent interval for the T2 of the centered second column.
t=sum(i=1,N,abs(w[i])*A[i,2]^2)/q^2;
terr=N*(2*4096*errcol+errcol^2);
lo=floor(10^4*(t-terr)); hi=ceil(10^4*(t+terr));
print("Centered second column T2 times 10000 in [",lo,", ",hi,"]");
check(lo==101756601245 && hi==101756601246,"known generator");
check(Rz[,2]==[-74,-79]~,"trace of second column");
writebin("certified.bin",[A,out]);
print("Embedding enclosures verified in ",(getwalltime()-t0)\1000," seconds");
quit
