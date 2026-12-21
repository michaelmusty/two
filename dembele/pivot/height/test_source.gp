\\ Calibrate the modular path on a known (large) generator in the actual field.
\\ Run in a new subdirectory with a link to the upstream fAB.gp.
read("../proposal.gp");
n=257;
read("../../reduce_poly/BC.gp");
second(i)=if(i==1,2,n+i-1);
Y0=matrix(2*n,2*n);
Y0[,2]=4*concat(vector(n,i,Bx[second(i)]),vector(n,i,By[second(i)]))~;
writebin("dual_basis.bin",[Y0,0]);
choices=[[2,0,0,-1,2,3]];
P=[0,0];
read("../lift.gp");
testimage(p)={
  my(v=limage(p,liftchoice),r=lift(sqrt(Mod(2,p))));
  for(e=1,2,
    my(a=Mod(if(e==1,r,p-r),p),lambda=a^9/(4*(1+a)),b=2+3*a);
    my(g=Polrev(v[1..n+1]+a*v[n+2..2*n+2]),h=Polrev(v[2*n+3..3*n+2]+a*v[3*n+3..4*n+2]));
    my(f=Polrev(A+a*B),w=('x+b)/lambda);
    if(g!=lambda^n*subst(f,'x,w) || h!=((w*deriv(g))%g),error("wrong reconstruction"));
    print("Validated both polynomials at ",p," embedding ",e);
  );
}
{p=2^61; for(i=1,2,p=nextprime(p+1);while(p%8!=1 && p%8!=7,p=nextprime(p+1));testimage(p));}
print("Source calibration complete");
quit
