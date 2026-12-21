\\ Convert the H07 Minkowski matrix into rows for the numerical ranking.
\\ Run inside a fresh directory with geom.bin and primal.bin.
default(realprecision,600);
G = read("geom.bin");
P = read("primal.bin");
M = P[2];
n = matsize(M)[1] / 2;
if(type(n)!="t_INT" || matsize(M) != [2*n,2*n], error("not a square embedding matrix"));
{
 for(e = 1, 2,
   my(z = G[e+2], nr = sum(i=1,#z,imag(z[i])==0));
   if(nr != 1 || 2*#z-1 != n || imag(z[1]) != 0, error("need one real root first in each block"));
   for(i=2,#z,if(imag(z[i])<=0,error("nonpositive imaginary part")));
 );
 for(j=1,2*n,
    write("embeddings.txt", strjoin(vector(2*n,i,Str(precision(M[i,j]*1.,19))),","))
 );
 print("Exported ", 2*n, " columns");
}
quit
