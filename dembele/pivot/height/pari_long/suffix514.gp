\\ Default to PARI's recorded order. For a raw pass use the original input.
default(recover,0);
default(realbitprecision,576);
check(b,s)=if(!b,print("FAILED ",s);quit(1));
[Y,p,C,err,E,F]=read("field-input.bin");
pass=getenv("SUFFIX_PROJECTED_PASS");
{
if(pass,
  check(pass=="8" || pass=="12","projected pass");
  [U,W]=read("initial.gp");
  check(C[,3..514]==U[,1..512],"original portable basis");
  read(Str("pass",pass,".gp"));
  B=BKZU~;
  T=matconcat([matid(2),-round(F*C[,3..514]*B/257);matrix(512,2),B]);
  check(vecmax(abs(F*C*T[,3..514]))<=128,"centered traces");
  print("Centered columns of projected pass ",pass," before PARI"),
  T=read("order.gp")
);
}
N=514; m=128; fracbits=128;
check(p==320 && err<2^-60 && C[,1..2]==E && F*E==257*matid(2),"portable order");
check(denominator(Y)==1 && matsize(Y)==[N,N],"saved dyadic embeddings");
check(matsize(T)==[N,N] && denominator(T)==1 && abs(matdet(T))==1,"integral change");
check(T[,1..2]==matid(N)[,1..2],"subfield columns");
A=Y*T;
\\ Only propose coefficients by QR. Verify every witness over the integers.
R=matqr(A*1.,1)[2];
D=round(2^fracbits*(R^(-1)*matdiagonal(vector(N,i,R[i,i])))[,N-m+1..N]);
check(denominator(D)==1,"integer witnesses");
check(vecmin(vector(m,i,D[N-m+i..N,i]==2^fracbits*matid(m-i+1)[,1])),"leading coefficients");
W=A*D;
total=sum(i=1,m,norml2(W[,i]))/2^(2*(p+fracbits));
print("Final 128 squared distances, sum at most ",ceil(10^6*total),"/1000000");
check(514*(1-23/(2^22-1))^2>513,"minimum nonzero dyadic length squared");
{
if(pass,
  check(10^2*total<256 && 20^(m-1)>2^548,"partial choices");
  print("With last coordinate 1, more than 2^548 distinct suffixes cost less than 256");
  print("Verified the centered pass-",pass," bound"),
  check(total<1,"sum of squared distances");
  check(16^2*total<256 && 32^(m-1)==2^635,"partial choices");
  print("With last coordinate 1, at least 2^635 distinct suffixes cost less than 256");
  print("Verified the pass-eight search-order bound")
);
}
quit
