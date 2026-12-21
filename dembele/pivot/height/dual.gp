\\ The relative trace dual is the inverse different. At the degree-256
\\ completion its valuation is at least -2142. Since v_T(pi)=256,
\\ multiplying by pi^9 clears it. H06 expresses the dual in units of 1/4.
\\ AA uses the inverse transpose for the Euclidean pairing. Complex
\\ rows are therefore conjugated relative to the trace pairing (see
\\ orientation.gp). Undo this as we scale the two blocks by +/-4*pi.
default(realprecision,600);
G=read("geom.bin");
Y=read("dual_basis.bin")[1];
n=matsize(Y)[1]/2;
if(matsize(Y)!=matsize(G[1])||type(n)!="t_INT",error("bad dual basis"));
print("Forming the scaled dual basis, degree ",2*n);
M=G[1]*Y;
v=4*sqrt(2);
for(i=1,2*n,my(j=(i-1)%n+1);M[i,]*=if(i<=n,v,-v)*if(j>1 && j%2,-1,1));
writebin("primal.bin",[0,M]);
print("Dual embeddings ready");
quit
