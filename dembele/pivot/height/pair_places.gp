\\ Propose real and imaginary parts of every embedding in the tenth-pass
\\ basis from the exact field polynomial. pair_bounds.gp verifies them.
default(recover,0);
default(realprecision,310);
n=257; N=2*n; t0=getwalltime();
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
[M,H,G,P,E,Rz]=read("action.bin");
[T,U,W,F]=read("coordinates.gp");
read("fAB.gp");
s=2^31*3^24*(7*701*2459*14423*1783867*5620469)^4;
l=2304; b=768; out=320;
\\ For f(sX)/s^n, form the rows of coefficients of the divided difference
\\ traced against every basis element, keeping both components in K.
C=matrix(N,N); tr=F*T;
C[n,]=tr[1,]<<l; C[N,]=tr[2,]<<l;
a0=vector(n+1,i,(A[i]<<l)\s^(n+1-i));
a1=vector(n+1,i,(B[i]<<l)\s^(n+1-i));
{
 my(V=tr<<l);
 forstep(i=n-1,1,-1,
   my(u=a0[i+1],v=a1[i+1]);
   V=(V*M)\s+[u,2*v;v,u]*tr;
   C[i,]=V[1,]; C[n+i,]=V[2,]
 )
}
print("Trace recurrence complete at ",(getwalltime()-t0)\1000," s");
\\ Balance individual rows before rounding. All these steps only
\\ propose data. Accuracy is established by an eigenvector residual.
sc=vector(n,i,exponent(max(vecmax(abs(C[i,])),vecmax(abs(C[i+n,]))))-b);
for(i=1,n,C[i,]=C[i,]>>sc[i]; C[n+i,]=C[n+i,]>>sc[i]);
V=matrix(N,N); D=vector(N);
{
 for(k=1,2,
   my(rho=(-1)^(k+1)*sqrt(2),f=Polrev((a0+rho*a1)/2^l),df=f',roots,rr,offset=(k-1)*n);
   roots=polroots(f); rr=select(x->imag(x)>=0,roots);
   check(#rr==129 && imag(rr[1])==0,"one real place first");
   for(j=1,#rr,
     my(t=rr[j],d=subst(df,'x,t),v=vector(n,h,2^(sc[h]+2*b-l)*t^(h-1)/d));
     my(i=offset+if(j==1,1,2*j-2),w=concat(v,rho*v));
     D[i]=round(real(t)*2^out);
     V[i,]=round(real(w));
     if(j>1,
       D[i+1]=round(imag(t)*2^out);
       V[i+1,]=round(imag(w))
     )
   )
 )
}
print("Divided differences evaluated at ",(getwalltime()-t0)\1000," s");
X=(V*C)>>(2*b-out);
check(abs(X[1,]*E[,1]-2^out)<2^(out-100),"proposed value at 1");
writebin("places.bin",[X,D,out]);
print("Proposed embeddings at ",out," bits after the point in ",(getwalltime()-t0)\1000," seconds");
quit
