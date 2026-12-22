read("torsion_columns.gp");
\\ Use the Krylov basis for A to propose multiplication by theta.
\\ Exact verification uses cyclicity of e as in portable_order.gp.
proposal(p)={
  my(D=Mod(A,p),P=matrix(N,N),V=matrix(N,N),a=Mod(E[,1],p),b=Mod(th,p));
  for(j=1,N,P[,j]=a;V[,j]=b;a=D*a;b=D*b);
  matsolve(Mod(P~,p),Mod(V~,p))~
}
{
  my(p=2^62,T);
  for(i=1,8,
     p=nextprime(p+1);
     T=if(i==1,proposal(p),chinese(T,proposal(p)))
  );
  M=centerlift(T)
}
check(denominator(M)==1 && M*E[,1]==th && M*A==A*M,"action of theta");
print("Verified multiplication by theta");
writebin("theta2.bin",M*th);
\\ Pairings in the original basis l = (1, theta/4, Z/2).
d=vector(n,i,if(i==1,1,if(i==2,4,2)));
T=U~*H;
pair(V,k)={
  my(X=T*V,Y=T*(J*V),s);
  check(X==X~ && Y==Y~,"symmetric");
  for(i=1,n,
    my(a=List());
    for(j=i,n,
      s=k*d[i]*d[j];
      check(X[i,j]%(2*s)==0 && Y[i,j]%(4*s)==0,"integral pairings");
      listput(a,Str(X[i,j]/(2*s)," ",Y[i,j]/(4*s)))
    );
    write("pencil.txt",strjoin(Vec(a),"\n"))
  )
}
write("pencil.txt",n);
pair(U,1); pair(M*U,4);
print("Exported both relative trace forms");
quit
