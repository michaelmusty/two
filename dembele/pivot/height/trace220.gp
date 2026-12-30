\\ Two relative power sums in the D193 field. Use the verified portable order.
default(recover,0);
check(b,s)=if(!b,print("FAILED ",s);quit(1));
[A,B,J,H,E,F,th]=read("portable.bin");
n=257; N=514;
check(H==H~ && J*J==2*matid(N) && E[,2]==J*E[,1],"portable actions");
check(F==matdiagonal([1/2,1/4])*E~*H && F*E==n*matid(2),"trace coordinates");
u=F[1,]; v=F[2,];
Q=n*H/2-u~*u-2*v~*v;
R=n*(H*J)/4-u~*v-v~*u;
check(Q==Q~ && R==R~ && denominator([Q,R])==1,"trace forms");
check(Q*E==0*E && R*E==0*E,"translation invariance");
valuegcd(M)=content([2*M,vector(N,i,M[i,i])]);
check(valuegcd(Q)==32 && valuegcd(R)==16,"contents");
print("Gcd of values of the two centered trace forms 32 and 16");

\\ For given s=a+b*rho and Tr(x^2)=h+k*rho, test bounds on
\\ Q(x)=257*h-(a^2+2*b^2), R(x)=257*k-2*a*b separately.
countvalues(p,m,lim)={
  my(step=n*m,r=(n-1)*p);
  return((lim-r)\step - (-lim-1-r)\step)
}
\\ Independently loop over h or k for selected traces.
direct(p,m,lim)={
  my(c=0);
  forstep(j=p%m-2048,2048,m,if(abs(n*j-p)<=lim,c++));
  c
}
{
  my(num=0,total=0,lo=10^9,hi=0,zero=0);
  for(a=0,128,for(b=if(a==0,0,-128),128,
    my(p=a*a+2*b*b,t=2*a*b,c=n*1460-p,l=c-1,r=sqrtint((c*c-1)\2));
    my(f=countvalues(p,32,l),g=countvalues(t,16,r));
    if(a%8==0 && b%8==0,
      check(f==direct(p,32,l) && g==direct(t,16,r),"independent count"));
    if(a==0 && b==0,zero=f*g);
    num++; total+=f*g; lo=min(lo,f*g); hi=max(hi,f*g)
  ));
  check(num==33025 && total==355950899 && zero==11739,"count");
  print("Centered first traces up to sign ",num);
  print("Second traces per first trace after these tests ",lo," to ",hi);
  print("Pairs up to sign ",total,", including ",zero," with first trace zero");
  print("Pairs before identifying signs ",2*total-zero)
}
quit
