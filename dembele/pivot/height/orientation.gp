\\ Independent calibration on theta/4 in the relative trace dual.
\\ The second row of B gives its coordinates on the trace-dual basis.
default(realprecision,600);
read("../reduce_poly/BC.gp");
G=read("../reduce_poly/geom.bin");
n=257; s=2^31*3^24*(7*701*2459*14423*1783867*5620469)^4;
idx2(j)=if(j==1,2,n+j-1);
Y=concat(vector(n,j,Bx[idx2(j)]),vector(n,j,By[idx2(j)]))~;
v=(4/s)*(G[1]*Y);
{
 for(e=1,2,
   my(Z=G[e+2],u=v[(e-1)*n+1..e*n],w=vector(#Z,j,if(j==1,u[1],(u[2*j-2]+I*u[2*j-1])/sqrt(2))));
   my(err=vecmax(abs(w-Z)),inv=vecmax(abs(conj(w)-Z)));
   print("place ",e," normalized theta direct error ",precision(err,9)," conjugated error ",precision(inv,9));
   if(inv>1e-150 || err<1,error("unexpected complex orientation"));
 );
 print("Conjugation verified for both blocks");
}
quit
