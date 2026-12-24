\\ Storage experiment only. The suborder does not suffice for a field reduction.
read("input.gp");
if(n0!=514 || H!=U^2-2*V^2 || poldegree(H)!=514,error("pass eight required"));
if(!getenv("PARI8_SAVE") || !getenv("PARI8_MODE"),error("probe mode required"));
B=vector(n0,j,x^(j-1));
default(debug,1);
print("PARI ",version()," dimension ",n0," mode ",getenv("PARI8_MODE")," stack limit ",default(parisizemax));
{
 iferr(polredbest([H,B],1),E,
   if(errname(E)=="e_MISC" && component(E,1)=="probe stopped after conversion",print("STORAGE ONLY");quit(0));
   print("failure ",errname(E));quit(2)
 );
 error("probe failed to stop");
}
quit(3)
