default(recover,0);
default(realprecision,170);
n=257; N=2*n;
[T,U,W,F]=read("coordinates.gp");
[X,D,out]=read("places.bin");
A=U[,1..N-2]; Z=(X*(n*A-U[,N-1..N]*(F*A)))/(n*2^(out-100));
V=round(matrix(N,N-2,i,j,Z[i,j]*if((i-1)%n, sqrt(2),1)));
write1("unsorted.txt","[");
for(j=1,N-2,write("unsorted.txt","[",strjoin(vector(N,i,Str(V[i,j]))," "),"]"));
write("unsorted.txt","]");
print("Wrote ",#V," columns");
quit
