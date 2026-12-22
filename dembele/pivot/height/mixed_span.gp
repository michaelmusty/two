\\ Exact saturation and an exhaustive minimum modulo the quadratic subfield.
default(recover,0);
check(b,s)=if(!b,print("FAILED ",s);quit(1));
n=257; N=514;
[A,B,J,H,E,F,th]=read("portable.bin");
[X,S,out]=read("places.bin");
check(out==320 && matsize(X)==[N,N] && denominator(X)==1,"certified embedding proposals");
[aa,ac,cc]=read("columns.gp");
check(aa[2]==th,"original generator");
T=[aa,ac,cc]; names=["AA","AC","CC"];
weights=vector(N,i,if((i-1)%n,2,1));
gram(P)={
  my(Y=X*P,Z=Y);
  for(i=1,N,Z[i,]*=weights[i]);
  Y~*Z
}
\\ For a single argument print an outward decimal interval.
showbounds(lo,hi)={
  my(k=0,z=lo);
  check(0<lo && lo<=hi,"positive interval");
  while(z>=10^11,k++;z/=10);
  while(z<10^10,k--;z*=10);
  print("Squared length in [",floor(lo/10^k),",",ceil(hi/10^k),"] times 10^",k)
}
compare(ids)={
  my(m=2*#ids,C=matrix(N,m+2),R,M,L,P,U,G,V,eps2,err,low,high,box,cap,winner=0,second=0,z0,seen=0);
  print("Span of ",[names[i]|i<-ids]," with the quadratic subfield");
  for(i=1,#ids,
    C[,2*i-1]=T[ids[i]][2];
    C[,2*i]=J*C[,2*i-1]
  );
  C[,m+1]=E[,1]; C[,m+2]=E[,2];
  check(denominator(C)==1,"integral basis columns");
  R=mathnf(C~)~;
  check(matsize(R)==[m+2,m+2],"independence");
  M=C*R^-1;
  check(denominator(M)==1 && M*R==C && M[,m+1..m+2]==E,"saturation");
  print("Smith factors ",matsnf(R));
  L=M[,1..m];
  P=n*L-E*(F*L);
  U=qflllgram(gram(P));
  check(abs(matdet(U))==1,"unimodular reduction");
  L=L*U; P=P*U;
  G=gram(P)/(2^out*n)^2;
  V=G^-1;
  eps2=m*sum(i=1,m,2*N*2^(-200)*vecsum(abs(P[,i]))^2*V[i,i])/n^2;
  err=2^((exponent(eps2)+2)\2);
  check(err^2>=eps2 && err<1/2^20,"projected error");
  low=(1-err)^2; high=(1+err)^2;
  cap=high*G[1,1]+6*128^2/n;
  box=vector(m,i,sqrtint(floor(cap*V[i,i]/low)));
  print("Relative norm error at most 2^",exponent(err),", coefficient bounds ",box);
  forvec(v=vector(m,i,[-box[i],box[i]]),
    if(v==0,next);
    my(j=1);
    while(v[j]==0,j++);
    if(v[j]<0,next);
    my(g=v*G*v~,z=L*v~,t=F*z,w=round(t/n),b,lo,hi);
    t-=n*w; z-=E*w;
    check(vecmax(abs(t))<=128 && t==F*z,"nearest translation");
    b=2*(t[1]^2+2*t[2]^2)/n;
    lo=low*g+b; hi=high*g+b;
    seen++;
    if(winner==0 || hi<winner[2],
      if(winner!=0,second=if(second==0,winner[1],min(second,winner[1])));
      winner=[lo,hi]; z0=z,
      second=if(second==0,lo,min(second,lo))
    )
  );
  check(winner[2]<=cap && (second==0 || winner[2]<second),"unique minimum up to sign");
  my(coeff=matinverseimage(C,z0));
  check(C*coeff==z0 && n*z0!=E*(F*z0),"generator and expression");
  print("Checked ",seen," nonzero vectors up to sign");
  print("Coefficients on the numerators ",coeff[1..m]~);
  print("Centered relative trace ",(F*z0)~);
  showbounds(winner[1],winner[2]);
  if(winner[1]>8240445,print("Every generator in this span exceeds the pass-eight record"));
  write("minima.gp",[ids,coeff~,winner,z0~])
}
which=select(i->T[i]!=0,[1..3]);
for(i=1,#which,compare([which[i]]));
if(#which==3,compare([1,2]));
if(#which>=2,compare(which));
print("Verified saturated minima");
quit
