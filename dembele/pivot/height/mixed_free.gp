\\ Fit a positive common denominator at the same time as the two coordinates.
\\ The only data used here are the trace tests, the observed moments and the
\\ prime. No factor of a predicted scale enters the lattice.
fit(w,t,ab,bs,ids)={
  my(a=ab[1],b=ab[2],m=p^ab[3],h=2^bs,s=2^32,k=#ids,v=2*k+1);
  my(L=matrix(v,v),U,Q,y,g,d,c,z,maxc,ratio);
  L[1,1]=s;
  for(i=1,k,
    L[2*i,1]=w[ids[i]]%m;
    L[2*i,2*i]=m;
    L[2*i,2*i+1]=(-rho)%m;
    L[2*i+1,2*i+1]=1
  );
  U=qflll(L);
  check(abs(matdet(U))==1,"unimodular change");
  L=L*U;
  Q=L^-1;
  check(Q*L==matid(v),"dual matrix");
  ratio=h*vecmax(vector(v-1,i,vecsum(abs(Q[i+1,]))));
  print("Training digits ",ab[3],", denominator bits ",bs-32,", coordinate bits ",bs,", dual exponent ",exponent(ratio)+1);
  if(ratio>=1,return(0));
  y=L[,1]*sign(L[1,1]);
  if(y[1]==0 || vecmax(abs(y))>=h,return(0));
  d=y[1]/s;
  check(denominator(d)==1,"integral denominator");
  c=recover_pair((d*w)%m,ab); z=c[2];
  maxc=vecmax(abs(concat(c[1]~,z~)));
  if(maxc>=h || J*z!=c[1] || (D*z-d*t)%q!=0,return(0));
  if(gcd(content(z),d)!=1 || gcd(d,p)!=1,return(0));
  for(i=1,k,check(c[1][ids[i]]==y[2*i] && z[ids[i]]==y[2*i+1],"selected coordinates"));
  g=(h/s-1)\d;
  if((abs(a)+2*abs(b))*(h+g*maxc)>=m,return(0));
  [d,z]
}
free_column(name,rows)={
  my(t=rows~,w=solve_test(t),ids=[1..8],z=0,y);
  print("Recovering ",name," without a scale");
  for(i=1,#tests,
    y=fit(w,t,tests[i],450+15*(i-1),ids);
    if(y==0,y=fit(w,t,tests[i],450+15*(i-1),[1..16]));
    if(y!=0,
      if(z!=0,check(y==z,"same reduced fraction"));
      z=y;
      print("Unique fraction at ",tests[i][3]," digits, verified at ",precN)
    )
  );
  if(z==0,print(name," no certificate in this search");return(0));
  print(name," denominator ",z[1]);
  print(name," valuations at 2,3,7 ",[valuation(z[1],b)|b<-[2,3,7]]);
  print(name," numerator bits ",1+exponent(vecmax(abs(z[2])))," and ",1+exponent(vecmax(abs(J*z[2]))));
  write(Str("free",name,".gp"),[z[1],z[2]~]);
  z
}
