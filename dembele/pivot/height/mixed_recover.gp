\\ Recover the integral vector z via the simultaneous residues Jz+rho*z.
default(recover,0);
check(b,s)=if(!b,print("FAILED ",s);quit(1));
[A,B,J,H,E,F,th]=read("portable.bin");
read("prime.gp");
[D,Icols,C,R]=read("tests.bin");
p=673; q=p^precN; N=514; n=257;
solve_test(t)={
  my(z=vectorv(n),w=t,v,u=vectorv(N));
  for(i=0,precN-1,
    v=(R*(w%p))%p; z+=p^i*v;
    w-=C*v; check(w%p==0,"digit lifting"); w=w/p
  );
  for(i=1,n,u[Icols[i]]=z[i]);
  check((D*u-t)%q==0,"lifted solution");
  (J*u+rho*u)%q
}
recover_pair(w,ab)={
  my(a=ab[1],b=ab[2],m=p^ab[3],d=a^2-2*b^2,h=2^ab[4],v=w%m,x,y);
  check(abs(d)==m && (a+rho*b)%m==0 && 2*h*(abs(a)+2*abs(b))<m,"box");
  x=round((a*v)/d); y=round((-b*v)/d);
  [v-a*x-2*b*y,-b*x-a*y,h]
}
read("moments.gp");
read("mixed_free.gp");
for(i=1,#tests,print("Reconstruction box at ",tests[i][3]," digits uses ",tests[i][4]," bits"));
candidate(u,t,ab)={
  my(b=recover_pair(u,ab),z=b[2]);
  if(vecmax(abs(concat(b[1]~,z~)))>=b[3],return(0));
  if(J*z!=b[1] || (D*z-t)%q!=0,return(0));
  z
}
try_column(name,rows,scale)={
  my(t=(scale*rows~)%q,u=solve_test(t),z,y,g);
  z=candidate(u,t,tests[#tests]);
  if(z==0,print(name," no match in the largest box");return(0));
  for(i=1,#tests-1,
    y=candidate(u,t,tests[i]);
    print(name," match at ",tests[i][3]," digits ",if(y==z,"passed","failed"))
  );
  check(denominator(z)==1 && (J*z+rho*z-u)%q==0,"integral coordinates");
  g=gcd(scale,content(z));
  print(name," coordinate bits ",exponent(vecmax(abs(z)))+1," and ",exponent(vecmax(abs(J*z)))+1);
  print(name," denominator ",scale/g," valuations at 2,3,7 ",[valuation(scale/g,b)|b<-[2,3,7]]);
  write(Str(name,".gp"),[scale/g,(z/g)~]);
  z
}
both(name,rows,scale)={
  my(r=free_column(name,rows),z=try_column(name,rows,scale));
  if(r!=0 && z!=0,check(scale*r[2]==r[1]*z,"same element by both methods"));
  if(r!=0,return(r));
  if(z==0,return(0));
  my(g=gcd(scale,content(z)));
  [scale/g,z/g]
}
rAA=free_column("AA",momAA);
check(rAA==[scaleAA,th],"unscaled AA numerator and denominator");
print("Recovered the original generator and its denominator");
{
  my(t=momAA~,b=solve_test(momAA~));
  t[1]=(t[1]+p^110)%q;
  check(fit(b,t,tests[1],450,[1..8])==0,"held-out digit rejection");
  print("Rejected a change in digit 111 after training on 104 digits")
}
check((scaleAA*momAA~)%q==D*th%q,"AA geometric power sums");
z=try_column("AA",momAA,2^24*scaleAA);
check(z==2^24*th && candidate((J*z+rho*z)%q,(D*z)%q,tests[1])==z,"AA recovery");
print("Recovered all 514 AA coordinates");
rAC=0;rCC=0;
{
  if(full,
    rAC=both("AC",momAC,scaleAC);
    rCC=both("CC",momCC,scaleCC)
  )
}
write("columns.gp",[rAA,rAC,rCC]);
print("Completed coordinate tests");
quit
