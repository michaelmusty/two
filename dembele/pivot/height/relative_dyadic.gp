\\ Check the saved local coordinates against the D193 valuation basis.
\\ No high-precision inversion of the original pencil is required.
default(recover,0);
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
read("BC.gp"); read("dyadic_basis.gp");
n=257; N=2*n; g=2^12; prec=144; modulus=2^prec;
A2=read("dyadic_lattice.bin");
check(A2[2]==-12 && A2[3]>=200 && DBITS==384,"input precisions");
\\ M gives 2^12 times the columns, with the second block exactly rho
\\ times the first. It suffices to keep these integers modulo 2^200.
pmul(x)=matconcat([2*x[n+1..N,];x[1..n,]]);
J=(g*A2[1]~)%2^200;
M=matconcat([J[n+1..N,];J[1..n,]]);
check(denominator(M)==1 && (pmul(M[,1..n])-M[,n+1..N])%2^200==0,"rho on the columns");
M=concat(M[,1..n],pmul(M[,1..n]));
idx(i,j)=if(i>j,idx(j,i),(i-1)*n-(i-1)*(i-2)/2+j-i+1);
\\ Matrix of the rho coefficient of a relative pairing.
block(U,V)={
 my(X=matrix(n,n,i,j,U[idx(i,j)]%2^200),Y=matrix(n,n,i,j,V[idx(i,j)]%2^200));
 matconcat([Y,X;X,2*Y])
}
P=M~*block(Bx,By);
S=(P*M)%2^200; H=(4*M~*block(Cx,Cy)*M)%2^200;
u=P[,1]%2^200;
check(S%g^2==0 && H%g^2==0 && u%g==0,"integral pairings");
S=S/g^2; J=concat(H/g^2,u/g);
\\ Identify the 2-primary elementary divisors and solve for the action
\\ of theta and for 1 using an integral matrix of odd determinant.
L=mathnfmodid(S,g);
check(abs(matdet(L))==2^2142,"trace discriminant");
V=matsolve(L,g*matid(N));
check(denominator(V)==1 && L*V==g*matid(N),"inverse bound");
W=V*S/g; D=V*J/g;
check(denominator(W)==1 && denominator(D)==1 && matdet(Mod(W,2))!=0,"odd determinant");
print("Dyadic trace determinant valuation 2142, inverse denominators divide 2^12");
R=(matinvmod(W,modulus)*D)%modulus;
check((W*R-D)%modulus==0,"action and constant");
T=R[,1..N]; e=R[,N+1];
X=matrix(N,n); X[,1]=e;
for(j=2,n,X[,j]=(T*X[,j-1])%modulus);
print("Verified the coordinates of 1 and multiplication by theta modulo 2^",prec);
\\ Polynomials h and (X-r)b_j in the first and remaining columns.
{
 my(P0=matrix(n,n),P1=matrix(n,n),p,t);
 for(i=1,n,P0[i,1]=DH[i][1];P1[i,1]=DH[i][2]);
 for(j=1,n-1,
   p=DB[j];
   for(i=1,#p,
     t=p[i];
     P0[i+1,j+1]+=t[1]; P1[i+1,j+1]+=t[2];
     P0[i,j+1]-=DR[1]*t[1]+2*DR[2]*t[2];
     P1[i,j+1]-=DR[1]*t[2]+DR[2]*t[1]
   )
 );
 A=(X*(P0%modulus)+pmul(X)*(P1%modulus))%modulus
}
exps=concat([80],vector(n-1,i,floor(DV[i]+5/16)));
check(vecmax(exps)<2*prec,"precision of the numerators");
{
 for(j=1,n,
   my(k=exps[j]);
   check(A[1..n,j]%2^ceil(k/2)==0 && A[n+1..N,j]%2^floor(k/2)==0,"local basis inclusion")
 )
}
print("All 257 D193 local basis elements contained, largest rho exponent ",vecmax(exps));
print("Verified the full local module at 2");
quit
