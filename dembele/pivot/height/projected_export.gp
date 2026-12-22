\\ Use the centered relative basis, with 1 and sqrt(2) in columns 513 and 514.
\\ Export only the projections, scaled as in h14a_export.gp.
default(realprecision,600);
default(recover,0);
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
maxabs(M)=vecmax(vector(#M,j,vecmax(abs(M[,j]))));
P=read("source.bin"); X=P[2]; d=512; n=257;
E=X[,513..514]; V=X[,1..d];
check(matsize(X)==[514,514] && maxabs(E~*E-matdiagonal([514,1028]))<1e-90,"subfield plane");
T=matdiagonal([1/2,1/4])*E~*V;
R=round(T);
check(maxabs(T-R)<1e-90 && maxabs(R)<=128,"source traces");
Z=V-E*(R/n);
check(maxabs(E~*Z)<1e-90,"projection");
write1("rows.tmp","[");
for(j=1,d,write("rows.tmp","[",strjoin(vector(514,i,Str(round(Z[i,j]<<100)))," "),"]"));
write("rows.tmp","]");
print("Wrote ",d," projected columns, source minimum T2 ",precision(vecmin(vector(d,j,norml2(V[,j]))),23));
quit
