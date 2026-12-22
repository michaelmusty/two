\\ Prepare the relative trace tests. Use the portable order and theta action.
default(recover,0);
check(b,s)=if(!b,print("FAILED ",s);quit(1));
[A,B,J,H,E,F,th]=read("portable.bin");
n=257; N=514;
read("theta_action.gp");
read("prime.gp");
p=673; q=p^precN;
check(trace(J)==0 && J^2==2*matid(N),"quadratic action");
check(rho%p==283 && (rho^2-2)%q==0,"chosen embedding");
D=matrix(n,N);
D[1,]=(F[1,]+rho*F[2,])%q;
for(i=2,n,D[i,]=(D[i-1,]*M)%q);
check((D*J-rho*D)%q==0,"relative linearity");
Icols=matindexrank(Mod(D,p))[2];
check(#Icols==n,"rank of relative trace tests");
C=vecextract(D,Str("1..",n),Icols);
R=lift(Mod(C,p)^-1);
check((R*C-matid(n))%p==0,"initial inverse");
print("Verified 257 independent relative trace tests at ",precN," digits");
writebin("tests.bin",[D,Icols,C,R]);
quit
