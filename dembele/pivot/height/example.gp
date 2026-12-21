\\ Independent small field test using theta = 4 z, z^5 + 2 z = 1 + pi.
\\ Build an embedding matrix with the exact same row convention as H07.
default(realprecision,600);
n=5; r=sqrt(2); g='x^5+2*'x-1; H=g^2-2;
if(!polisirreducible(H),error("test equation is reducible"));
print("polredabs on the test field: ",polredabs(H));
z=vector(2,i,select(t->imag(t)>=0,polroots(g-(-1)^(i-1)*r)));
M=matrix(10,10);
{
 for(i=1,2,
   my(sg=(-1)^(i-1));
   for(j=1,10,
     my(v=vector(3,k,z[i][k]^((j-1)%5)*if(j>5,sg*r,1)));
     for(k=1,5,M[5*(i-1)+k,j]=if(k==1,real(v[1]),r*if(k%2,imag(v[(k+1)\2]),real(v[k\2+1]))))
   )
 );
 \\ Conjugate the two complex pairs per place as in the Euclidean dual.
 Mdual=M;
 for(i=1,10,my(j=(i-1)%n+1);if(j>1 && j%2,Mdual[i,]*=-1));
 writebin("geom.bin",[Mdual,0,z[1],z[2]]);
 \\ The artificial test sends the scaled, conjugated dual back to M.
 writebin("dual_basis.bin",[matconcat([matrix(5,5),matid(5)/4;matid(5)/8,matrix(5,5)]),0]);
 writebin("primal.bin",[matid(10),M]);
 write("fAB.gp","A=[-1024,512,0,0,0,1];\nB=[-1024,0,0,0,0,0];");
}
quit
