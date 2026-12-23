\\ Run in a fresh directory prepared by driver.py.
check(b,s)=if(!b,print("FAILED ",s);quit(1));
read("input.gp");
stage=getenv("STAGE");
print("PARI ",version()," stage ",stage," threads ",default(nbthreads)," stack limit ",default(parisizemax));
check(poldegree(H)==n0 && pollead(H)==1 && denominator(H)==1,"input");
check(H==U^2-2*V^2,"relative norm");
default(debug,1);
setdebug("nf",3);
{
 if(stage=="order",
   print("Computing nfbasis with trial bound 500000");
   B=iferr(nfbasis([H,500000],&dK),E,print("nfbasis error ",errname(E));quit(2));
   print("order degree ",#B," v2 ",valuation(dK,2)," discriminant bits ",exponent(abs(dK))+1);
   check(dK==D0 && #B==n0 && B[1]==1,"order discriminant or basis");
   print("maximum denominator bits ",vecmax(apply(z->exponent(denominator(content(z)))+1,B)));
   writebin("basis.bin",[H,dK,B]);
   print("ORDER SAVED");
   quit
 );
 if(getenv("USE_BASIS")=="1",
   print("Reading basis");
   data0=read("basis.bin");
   check(data0[1]==H && data0[2]==D0 && #data0[3]==n0 && data0[3][1]==1,"checkpoint");
   Q=[H,data0[3]];
   print("BASIS LOADED"),
   Q=H
 );
 check(stage=="polredbest" || stage=="polredabs","unknown command");
 print("Starting ",stage);
 ans=iferr(if(stage=="polredbest",polredbest(Q,1),polredabs(Q,1)),E,print("reduction error ",errname(E));quit(2));
 check(type(ans)=="t_VEC" && #ans==2,"answer");
 g=ans[1]; a=ans[2];
 check(poldegree(g)==n0 && pollead(g)==1 && denominator(g)==1,"polynomial");
 bits=exponent(vecmax(abs(Vec(g))))+1;
 print("candidate max bits ",bits," unchanged ",g==H);
 write("polynomial.gp","g=",g,";");
 writebin("candidate.bin",ans);
 print("CANDIDATE SAVED");
 check(type(a)=="t_POLMOD" && a.mod==g && subst(H,'x,a)==0,"map");
 check(stage!="polredabs" || n0!=514 || bits<=777,"canonical coefficient bound");
 print("MAP VERIFIED");
}
quit
