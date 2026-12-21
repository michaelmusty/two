\\ Interpolate an inverse change of generator directly from the embeddings.
\\ All output is provisional until verify.py accepts it.
default(realprecision,600);
G=read("geom.bin"); P=read("primal.bin"); M=P[2]; n=matsize(M)[1]/2;
s=if(n==257,2^31*3^24*(7*701*2459*14423*1783867*5620469)^4,4);
read("choices.gp");
product(a,b)=[a[1]*b[1],a[1]*b[2]+a[2]*b[1]];
block(v,z,sg,c)={
  my(w=(1+sg*sqrt(2))^c[4],d=c[5]+c[6]*sg*sqrt(2),r=sqrt(2),a,t,V,L);
  L=#z;
  V=vector(L,j,
    a=w*if(j==1,v[1],(v[2*j-2]+I*v[2*j-1])/r)-d;
    t=s*z[j];
    if(j==1,['x-a,t],['x^2-2*real(a)*'x+norm(a),2*real(t)*'x-2*real(t*conj(a))])
  );
  while(L>1,V=vector((L+1)\2,j,if(2*j>L,V[L],product(V[2*j-1],V[2*j])));L=#V);
  V[1];
}
read("../proposal.gp");
candidate(c,rank)={
  my(v=M[,c[1]],a,b,h,err,nums,g,g1,hn);
  if(c[2],v+=c[3]*M[,c[2]]);
  a=block(v[1..n],G[3],1,c); b=block(v[n+1..2*n],G[4],-1,c);
  h=[Vecrev((a[1]+b[1])/2,n+1),Vecrev((a[1]-b[1])/(2*sqrt(2)),n+1),
     Vecrev((a[2]+b[2])/2,n),Vecrev((a[2]-b[2])/(2*sqrt(2)),n)];
  if(bits(concat(h))>1850,print("candidate ",rank," exceeds rounding precision");return(0));
  nums=apply(round,h);err=vecmax(abs(concat(h)-concat(nums)));
  g=Polrev(nums[1]); g1=Polrev(nums[2]); hn=g^2-2*g1^2;
  print("candidate ",rank," ",c," max distance to integer ",precision(err,10),
       " norm bits ",bits(Vec(hn)), " bits in map ",bits(concat(nums[3],nums[4])));
  if(err>1e-15 || poldegree(hn)!=2*n || g1==0,return(0));
  saveproposal(rank,nums,c);
  1;
}
{
 topok=0;
 for(i=1,#choices,
   ok=iferr(candidate(choices[i],i),E,print("candidate ",i," failed ",errname(E));0);
   if(i==1,topok=ok);
 );
 if(n==257 && !topok,read("../lift.gp");liftbest());
 print("Proposals complete");
}
quit
