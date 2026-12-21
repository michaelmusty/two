\\ Verify integral maps on the fixed quotient and four dependencies.
default(recover,0);
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
n=257; N=2*n; k=152;
Y=read("dual_basis.bin")[1];
[T,U,W,F]=read("coordinates.gp");
[M,H,G,P,E,Rz]=read("action.bin");
keep=read("outside.bin");
p=4611686018427388039; q=4611686018427388073;
V=matconcat([2*Y[n+1..N,];Y[1..n,]]);
Q=centerlift(chinese(matsolve(Mod(Y,p),Mod(V,p)),matsolve(Mod(Y,q),Mod(V,q))));
check(Y*Q==V && denominator(Q)==1,"rho in H07");
L=T^(-1)*Q~*T;
check(denominator(L)==1 && L*L==2*matid(N) && L*E==E*[0,2;1,0],"rho in pass ten");
T0=concat(E,L[,1..k])[k+1..N,];
check(#keep==1044 && P[,1..k]==matid(N)[,1..k]-E*round(F*T[,1..k]/n),"classes");
K1=read("rows.gp");
check(matsize(K1)==[362,208] && denominator(K1)==1 && T0~*K1==0,"vanishing");
check(matrank(Mod(K1,p))==208,"rank of integral maps");
D0=K1~*(L*P)[k+1..N,];
D1=K1~*P[k+1..N,];
print("Verified 208 independent integral maps on the quotient");
{
 my(cases=[[5,9,708,-1],[5,14,711,1],[5,35,724,1],[9,11,363,1]]);
 for(i=1,#cases,
   my(v=cases[i],a=vector(3,j,keep[v[j]]),b=[v[4],-v[4],1]~);
   check(matrix(208,3,h,j,D1[h,a[j]])*b==0,"dependency");
   print("Dependent triple ",v[1..3]," from columns ",a," with coefficients ",b~)
 )
}
for(i=1,#keep,write("tri-forms.txt",strjoin(vector(207,j,Str(D0[j,keep[i]]," ",D1[j,keep[i]]))," ")));
\\ Check the C expansion against PARI on all 69 row groups for columns 1,2,3.
{
 my(r=Mod('x,'x^2-2),A);
 forstep(t=1,207,3,
   A=matrix(3,3,h,j,D0[t+h-1,keep[j]]+r*D1[t+h-1,keep[j]]);
   write("tri-forms.txt",abs(norm(matdet(A))))
 )
}
print("Wrote 207 pairs of components per quotient representative");
quit
