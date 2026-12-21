\\ Known field for the full-size test. Put z^257 = 1 + sqrt(2), theta=s*z.
default(realprecision,600);
n=257; r=sqrt(2); a=(1+r)^(1/n);
s=2^31*3^24*(7*701*2459*14423*1783867*5620469)^4;
z1=vector(129,k,a*exp(2*Pi*I*(k-1)/n));
z2=vector(129,k,-exp(-2*Pi*I*(k-1)/n)/a);
z1[1]=a; z2[1]=-1/a;
E=[z1,z2];
M=matrix(2*n,2*n);
{
 for(i=1,2,
    my(sg=(-1)^(i-1),p=vector(129,j,1.),Z=E[i],off=n*(i-1));
    for(j=1,n,
       M[off+1,j]=real(p[1]);
       for(k=2,129,M[off+2*k-2,j]=r*real(p[k]); M[off+2*k-1,j]=r*imag(p[k]));
       for(k=1,n,M[off+k,j+n]=sg*r*M[off+k,j]);
       p=vector(129,k,p[k]*Z[k]);
    )
 );
 writebin("geom.bin",[0,0,z1,z2]);
 writebin("primal.bin",[0,M]);
 A=vector(n+1); A[1]=-s^n; B=A; A[n+1]=1;
 write("fAB.gp","A=",A,";\nB=",B,";");
 print("Test field ready");
}
quit
