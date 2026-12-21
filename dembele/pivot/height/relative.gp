\\ Try the relative PARI route over K. Run under a resource ceiling.
default(nbthreads,1);
read("fAB.gp");
T='y^2-2;
K=nfinit(T);
f=Polrev(A,'x)+Mod('y,T)*Polrev(B,'x);
if(poldegree(f)!=#A-1 || pollead(f)!=1,error("input"));
print("Relative degree ",poldegree(f)," over Q(sqrt(2)), PARI ",version());
start=getwalltime();
ans=iferr(rnfpolredabs(K,f,1),E,print("PARI returned ",errname(E));0);
{
 if(type(ans)!="t_VEC"||#ans!=2,quit(2));
 q=ans[1]; a=ans[2];
 if(poldegree(q)!=poldegree(f)||pollead(q)!=1,error("degree mismatch"));
 if(subst(f,'x,Mod(a,q))!=0,error("invalid relative map"));
 print("RELATIVE VERIFIED in ",(getwalltime()-start)/1000.," seconds");
 write("relative-result.gp","Q=",q,";\na=",a,";");
}
quit
