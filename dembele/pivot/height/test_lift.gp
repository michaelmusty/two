\\ Run in an empty subdirectory of paper_reduce. Use the field of example.gp.
\\ Build B and C on the basis l = (1,z,...,z^4), theta = 4z.
read("../proposal.gp");
n=5;
pi0=Mod('y,'y^2-2);
Z=matcompanion('x^5+2*'x-1-pi0);
trval=vector(2*n,j,trace(Z^(j-1))*pi0^0);
tb(d,k)=matrix(n,n,i,j,polcoef(lift(trval[i+j-1+d]),k));
upper(M)=concat(vector(n,i,vector(n-i+1,j,M[i,i+j-1])));
x0=tb(0,0); x1=tb(0,1);
write("BC.gp","Bx=",upper(x0),";\nBy=",upper(x1),";\nCx=",upper(tb(1,0)),";\nCy=",upper(tb(1,1)),";");
write("fAB.gp","A=[-1024,512,0,0,0,1];\nB=[-1024,0,0,0,0,0];");
choices=[[2,8,-1,-1,2,3]];
\\ First use Y=4*J, T=I. The primal basis is (l,pi*l).
P=[matid(10),0];
writebin("dual_basis.bin",[4*matconcat([matrix(n,n),matid(n);matid(n),matrix(n,n)]),0]);
read("../lift.gp");
if(!liftbest(),quit(1));
\\ Second use Y=4B on both blocks. The scaled dual is pi^9*(l,pi*l).
system("mv proposal0.json testprimal.json");
isdual=1;
Ylift=4*matconcat([x0,2*x1;x1,x0]);
lt=dircol(Ylift,liftchoice);
if(!liftbest(),quit(1));
quit
