\\ Recover the line-pair columns in the portable integral basis.
default(recover,0);
check(b,s)=if(!b,print("FAILED ",s);quit(1));
[A,B,J,H,E,F,th]=read("portable.bin");
[D,Icols,C,R]=read("tests.bin");
read("prime.gp");
n=257; N=2*n; p=673; q=p^precN;
V=Mat(readvec("values.gp")~);
T=Mat(readvec("traces.gp")~);
check(matsize(V)==[257,129] && matsize(T)==[257,257],"input shape");
t=T*V%q;
check((D*th-t[,1])%q==0,"original column");
check((t*square~-D*read("theta2.bin"))%q==0,"sum of correlations");
print("Verified all 257 trace tests for theta and its square");
\\ Simultaneous Hensel solve on the same minor as the 112-digit test.
{
  my(e=1,u=matid(n));
  while(e<precN,
    e=min(2*e,precN);
    R=(R*(2*u-(C%p^e)*R))%p^e
  )
}
check((R*C-matid(n))%q==0,"matrix inverse");
U=matrix(N,#V);
Z=(R*t)%q;
for(i=1,n,U[Icols[i],]=Z[i,]);
check((D*U-t)%q==0,"simultaneous trace solve");
W=(J*U+rho*U)%q;
[a,b,k]=training;
m=p^k; d=a^2-2*b^2; h=2^890;
check(k==192 && precN==213 && abs(d)==m && (a+rho*b)%m==0 && 2*h*(abs(a)+2*abs(b))<m,"training box");
v=(2*W)%m;
u=round((a*v)/d); r=round((-b*v)/d);
x=v-a*u-2*b*r; y=-b*u-a*r;
check(vecmax(abs(x))<h && vecmax(abs(y))<h,"training bounds");
check(x==J*y && y[,1]==2*th,"quadratic action");
check((D*y-2*t)%q==0,"all held-out digits");
check(y*square~==2*read("theta2.bin"),"exact square");
check(sum(i=2,#y,content(y[,i])%2)==124,"parity");
print("Recovered all 128 columns at 192 digits and checked 21 more");
print("At twice the squared scale, 124 columns have an odd coordinate");
print("Largest coordinate bits ",[exponent(vecmax(abs(y)))+1,exponent(vecmax(abs(x)))+1]);
writebin("paircols.bin",y);
write("pairs.gp",y);
write("columns.gp",[[1,th],0,0]);
print("Verified exact square");
quit
