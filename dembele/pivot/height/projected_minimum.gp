\\ All K-affine pairs in the enlarged list. Run after pair_integral.gp,
\\ pair_action.gp, pair_places.gp and pair_bounds.gp with matching inputs.
default(recover,0);
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
n=257; N=2*n; b=32; q=2^b;
[A,out]=read("certified.bin");
m=#A;
check(out>52 && m>1474 && matsize(A)==[N,m] && denominator(A)==1,"enclosures");
Z=A>>(out-b);
check(2*n*4096*4<q && vecmax(vector(m,j,vecmax(abs(Z[,j]))))<=2048*q,"Gram error");
block(k)={
 my(V=Z[(k-1)*n+1..k*n,],s=V[1,],d);
 forstep(i=2,n,2,s+=2*V[i,]);
 d=vector(m,i,(n*(2*norml2(V[,i])-V[1,i]^2)-s[i]^2)\(n*q^2));
 [V,s,d]
}
gram(V,s,i0,i1)={
 my(H=V[,i0+1..i1],a=H[1,],J=V[,i0+1..m],r=s[i0+1..i1]);
 (n*(2*(H~*J)-a~*J[1,])-r~*s[i0+1..m])\(n*q^2)
}
[V1,s1,d1]=block(1);
[V2,s2,d2]=block(2);
lower=1550000;
single=vecmin(d1+d2,&w);
second=vecmin(vector(m,i,if(i==w,10^18,d1[i]+d2[i]-4)));
print("Certified list size ",m,", least projected diagonal sum ",single," at ",w);
print("Lower bounds for individual diagonal entries ",[vecmin(d1)-2,vecmin(d2)-2]);
print("Lower bound for every other single projected length squared ",second);
\\ Use the full enclosures to bound T2 without projection.
\\ Each coordinate has error below 2^-52 by pair_bounds.gp.
t=sum(i=1,N,if((i-1)%n==0,1,2)*A[i,w]^2)/2^(2*out);
err=N*(2*4096*2^-52+2^-104);
lo=floor(10000*(t-err)); hi=ceil(10000*(t+err));
print("Centered winner T2 times 10000 in [",lo,", ",hi,"]");
cut=ceil(t+err);
check(4*(min(vecmin(d1),vecmin(d2))-2)>cut && second>cut,"singles");
check(6*lower>cut,"coefficient cutoff");
{
 my(limit=320,count=0,minor=10^18,least=10^18,where,badpair);
 forstep(i0=0,m-1,limit,
   my(i1=min(i0+limit,m),G=gram(V1,s1,i0,i1),H=gram(V2,s2,i0,i1));
   for(i=i0+1,i1,
     check(G[i-i0,i-i0]==d1[i] && H[i-i0,i-i0]==d2[i],"diagonal");
     for(j=i+1,m,
       my(g=G[i-i0,j-i0],h=H[i-i0,j-i0],det,d);
       det=min((d1[i]-2-lower)*(d1[j]-2-lower)-(abs(g)+2)^2,
               (d2[i]-2-lower)*(d2[j]-2-lower)-(abs(h)+2)^2);
       if(det<minor,minor=det;badpair=[i,j]);
       d=d1[i]+d1[j]+d2[i]+d2[j]-2*abs(g+h)-16;
       if(d<least,least=d;where=[i,j,-sign(g+h)]);
       count++
     )
   )
 );
 print("Two-place tests ",count,", least determinant lower bound ",minor," at ",badpair);
 print("Least lower bound for sums and differences ",least," at ",where);
 check(count==m*(m-1)/2 && minor>0 && least>cut,"pair bounds")
}
print("Pair minimum certified up to sign");
quit
