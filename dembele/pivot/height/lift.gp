\\ Exact backup for the best direction when rounding fails. Loaded by
\\ recover.gp in a fresh work directory, after n, P and choices are set.
\\ Reuse H08's arithmetic in the l basis, with a general linear combination
\\ and support for scaled elements of the relative trace dual.
read("fAB.gp");
if(n==257,read("../../reduce_poly/BC.gp"),read("BC.gp"));
idx(i,j)=if(i>j,idx(j,i),(i-1)*n-(i-1)*(i-2)/2+j-i+1);
read("../../reduce_poly/x01_modp.gp");
isdual=type(P[1])!="t_MAT";
Ylift=read(if(isdual||n!=257,"dual_basis.bin","../../reduce_poly/dual_basis.bin"))[1];
dircol(T,c)=if(c[2],T[,c[1]]+c[3]*T[,c[2]],T[,c[1]]);
liftchoice=choices[1];
lt=dircol(if(isdual,Ylift,P[1]),liftchoice);
limage(p,c)={
  my(r=lift(sqrt(Mod(2,p))),u,ir=1/Mod(2*r,p),values=vector(2),ans=List());
  if(!isdual,u=matsolve(Mod(Ylift~,p),Mod(lt,p)));
  for(e=1,2,
    my(rr=if(e==1,r,p-r),sg=Mod(rr,p),co,S,al,Bp);
    if(isdual,
      Bp=matrix(n,n,i,j,Mod(Bx[idx(i,j)]+rr*By[idx(i,j)],p));
      co=(sg^9/4)*matsolve(Bp,lt[1..n]+sg*lt[n+1..2*n]),
      co=4*(u[n+1..2*n]+sg*u[1..n])
    );
    S=modp_setup(p,rr);
    al=modp_elt(S,co)*(1+sg)^c[4]-c[5]-sg*c[6];
    values[e]=modp_gpsi(S,al);
  );
  for(i=1,2,
    my(a=values[1][i],b=values[2][i],m=n+2-i);
    listput(ans,Vecrev((a+b)/Mod(2,p),m));
    listput(ans,Vecrev((a-b)*ir,m));
  );
  Mod(concat(Vec(ans)),p);
}
liftbest()={
  my(p=2^61,res,cur,last,same=0,ok=0,skip=0,N=4*n+2,h);
  print("Modular reconstruction of ",liftchoice," scaled dual ",isdual);
  while(ok<128 && skip<5,
    p=nextprime(p+1);
    if((p%8!=1&&p%8!=7)||!isprime(p),next);
    my(v=iferr(limage(p,liftchoice),E,print("Skipping ",p," ",errname(E));0));
    if(type(v)!="t_VEC",skip++;next);
    if(#v!=N,error("bad modular image"));
    res=if(ok,vector(N,i,chinese(res[i],v[i])),v);
    cur=apply(centerlift,res);
    same=if(ok && cur==last,same+1,0);
    last=cur;
    ok++;
    if(ok%8==0,print("Merged ",ok," split primes"));
    if(same>=3,
      h=[cur[1..n+1],cur[n+2..2*n+2],cur[2*n+3..3*n+2],cur[3*n+3..N]];
      if(h[1][n+1]!=1 || h[2][n+1]!=0 || h[2]==vector(n+1),error("invalid relative polynomial"));
      print("Stable after ",ok," primes including three checks. Map bits ",bits(concat(h[3],h[4])));
      saveproposal(0,h,liftchoice);
      return(1);
    );
  );
  print("No stable modular reconstruction");
  0;
}
