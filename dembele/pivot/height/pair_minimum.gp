\\ For every support of size at most two, bound T2 at both real places
\\ and compare the only remaining generators with the pass-nine one.
default(recover,0);
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
n=257; N=2*n; b=32; q=2^b; t0=getwalltime();
[A,out]=read("certified.bin");
m=#A; pairs=m*(m-1)/2;
check(out>=b && m==1474 && matsize(A)==[N,m],"certified data");
\\ Each complex absolute error is below 4/q. The exact and approximate
\\ conjugates have magnitude below 4096. Orthogonal projection can
\\ only decrease their Euclidean norms and the norm of their difference.
check(2*n*4096*4<q,"Gram entry error less than one");
Z=A>>(out-b);
check(vecmax(vector(m,j,vecmax(abs(Z[,j]))))<=2048*q,"coordinate sizes");
gram(k)={
 my(V=Z[(k-1)*n+1..k*n,],s=V[1,],G);
 for(i=2,n,
   if(i%2==0,s+=2*V[i,]);
 );
 G=(n*(2*(V~*V)-V[1,]~*V[1,])-s~*s)\(n*q^2);
 check(G==G~,"symmetry");
 G
}
G1=gram(1); G2=gram(2);
\\ All entries round to within two. Test positivity after subtracting
\\ two million times the identity for each 2 by 2 principal submatrix.
{
 my(lower=2000000,d1=vector(m,i,G1[i,i]),d2=vector(m,i,G2[i,i]));
 my(a,b,c,d,lo1=10^18,lo2=10^18,los=10^18,where,idx,count=0);
 check(vecmin(d1)>4000002 && vecmin(d2)>4000002,"single column diagonal bounds");
 print("Lower bounds on the two sets of diagonal entries ",[vecmin(d1)-2,vecmin(d2)-2]);
 for(i=1,m,
   if(i!=2 && d1[i]+d2[i]-4<los,los=d1[i]+d2[i]-4; idx=i);
   for(j=i+1,m,
     a=(d1[i]-2-lower)*(d1[j]-2-lower)-(abs(G1[i,j])+2)^2;
     b=(d2[i]-2-lower)*(d2[j]-2-lower)-(abs(G2[i,j])+2)^2;
     lo1=min(lo1,min(a,b));
     c=G1[i,j]+G2[i,j];
     d=d1[i]+d2[i]+d1[j]+d2[j]-2*abs(c)-16;
     if(d<lo2,lo2=d; where=[i,j,-sign(c)]);
     count++
   )
 );
 print("Two-place tests for ",count," pairs, least determinant lower bound ",lo1);
 print("Least lower bound for any other single ",los," at ",idx);
 print("Least lower bound for sums and differences ",lo2," at ",where);
 check(count==pairs && lo1>0,"two-column bound");
 check(los>10227000 && lo2>10227000,"unit coefficient cases");
 check(6*lower>10227000,"other coefficient cases")
}
print("Only the centered second column and its negative minimize T2 in the union");
print("Pair comparison complete after ",(getwalltime()-t0)\1000," seconds");
quit
