\\ Synthetic full-size test for the modular verifier. Take theta = z0*x+b0.
\\ The two polynomials have integer coefficients in the basis 1, pi.
n=257; z0=2^389+123; b0=2^403-1;
R=Mod('y,'y^2-2);
setrand(58);
gg='x^n+sum(i=0,n-1, (random(8^(n-i))+R*random(8^(n-i)))*'x^i);
pp=((z0*'x+b0)*deriv(gg))%gg;
ff=sum(i=0,n, polcoef(gg,i)*z0^(n-i)*('x-b0)^i);
coords(P,k,m)=vector(m,i,polcoef(lift(polcoef(P,i-1)*R^0),k));
write("fAB.gp","A=",coords(ff,0,n+1),";\nB=",coords(ff,1,n+1),";");
write("candidate.gp","U=",coords(gg,0,n+1),";\nV=",coords(gg,1,n+1),";\nC=",coords(pp,0,n),";\nD=",coords(pp,1,n),";");
quit
