\\ Bounded trial after certification. A map is required for acceptance.
read("absolute.gp");
H=Polrev(Hcoeff);
print("polredabs degree ",poldegree(H)," maximum coefficient bits ",exponent(vecmax(abs(Vec(H))))+1);
ans=iferr(polredabs(H,1),E,print("PARI returned ",errname(E));0);
{
 if(type(ans)!="t_VEC"||#ans!=2,quit(2));
 q=ans[1]; a=ans[2];
 if(poldegree(q)!=poldegree(H)||pollead(q)!=1||denominator(q)!=1,error("bad reduced equation"));
 if(subst(H,'x,Mod(a,q))!=0,error("invalid map from polredabs"));
 write("canonical.gp","Q=",q,";\na=",a,";");
 print("POLREDABS VERIFIED");
}
quit
