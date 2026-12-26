default(recover,0);
default(realbitprecision,576);
check(b,s)=if(!b,print("FAILED ",s);quit(1));
install("enum514","GG","enum514","./enum514.so");
[Y,p,C,err,E,F]=read("field-input.bin");
T=read("field-change.gp");
check(p==320 && err<2^-60 && C[,1..2]==E && F*E==257*matid(2),"portable basis");
check(matsize(T)==[514,514] && denominator(T)==1 && abs(matdet(T))==1,"change");
check(T[,1..2]==matid(514)[,1..2] && denominator(Y)==1,"subfield coordinates");
print("PARI ",version()," portable order at 576 bits, 3190.04 initial bound");
v=enum514((Y*T*1.)/2^p,T);
writebin("returned.bin",v);
print("Numerical enumeration returned");
quit
