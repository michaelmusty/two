\\ Reconstruct multiplication by theta from the certified D196 pairings.
\\ Run in the exact-input directory with pair_inputs.gp available.
default(recover,0);
read("pair_inputs.gp"); read("BC.gp");
t0=getwalltime();
idx(i,j)=if(i>j,idx(j,i),(i-1)*n-(i-1)*(i-2)/2+j-i+1);
absform(u,v)={
 my(A=matrix(n,n,i,j,u[idx(i,j)]),B=matrix(n,n,i,j,v[idx(i,j)]));
 matconcat([2*A,4*B;4*B,4*A])
}
\\ Columns of R/4 give l_i, rho*l_i in the tenth-pass basis.
J=matconcat([Y[n+1..N,];Y[1..n,]]);
S=(T^(-1))*concat(J~,Z);
check(denominator(S)==1 && T*S==concat(J~,Z),"tenth-pass coordinates");
R=S[,1..N]; P=S[,N+1..N+m]; E=matconcat([R[,1],R[,n+1]])/4;
check(denominator(E)==1 && T*E==base,"1 and rho");
print("Bits of largest coefficients in R, P and E ",[exponent(maxabs(R))+1,exponent(maxabs(P))+1,exponent(maxabs(E))+1]);
B0=16*absform(Bx,By); C0=64*absform(Cx,Cy);
\\ Eight modular images propose the matrices. The integer products
\\ below verify them regardless of their sizes.
{
 my(p=2^62,Bp,Cp,Wp);
 for(i=1,8,
   p=nextprime(p+1);
   Wp=Mod(R,p)^(-1);
   Bp=Wp~*Mod(B0,p)*Wp; Cp=Wp~*Mod(C0,p)*Wp;
   if(i==1,H=Bp; A=Cp,H=chinese(H,Bp); A=chinese(A,Cp))
 )
}
H=centerlift(H); A=centerlift(A);
check(H==H~ && A==A~ && R~*H*R==B0 && R~*A*R==C0,"two absolute pairings");
print("Verified both absolute pairings in the tenth-pass basis");
check(abs(matdet(H))==2^2913,"absolute discriminant");
G=H^(-1); M=G*A;
check(denominator(M)==1 && H*M==A && G*H==matid(N),"multiplication by theta");
print("Verified discriminant and multiplication by theta, entry bits ",exponent(maxabs(M))+1);
print("Inverse trace form denominator ",denominator(G),", max entry exponent ",exponent(maxabs(G)));
writebin("action.bin",[M,H,G,P,E,F*Z]);
print("Certified action saved after ",(getwalltime()-t0)\1000," seconds");
quit
