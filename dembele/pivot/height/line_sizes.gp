\\ A small element of the line-pair span would need very small coefficients.
default(recover,0);
default(realprecision,100);
check(b,s)=if(!b,print("FAILED ",s);quit(1));
[A,B,J,H,E,F,th]=read("portable.bin");
[X,S,out]=read("places.bin");
Z=read("paircols.bin");
check(Z[,1]==2*th,"input scale");
Z[,1]=th;
C=concat([E,Z,J*Z]); m=#C;
check(matsize(C)==[514,260] && denominator(C)==1,"columns");
check(matsize(X)==[514,514] && out==320 && denominator(X)==1,"embeddings");
\\ Two maximal minors bound all odd denominators. Local Smith factors
\\ determine the largest available power of two, including translations.
check(matrank(Mod(C,3))==m,"rank at 3");
G=mathnfmodid(lift(Mod(C~,2^48)),2^48);
v=apply(x->valuation(x,2),matsnf(G));
check(#v==m && vecmax(v)==3 && vecsum(v)==435,"2-primary factors");
print("Rank 260 at 3, dyadic Smith exponents ",[[i,sum(j=1,m,v[j]==i)]|i<-Set(v)]);
g=gcd(matdet(C[1..m,]),matdet(C[515-m..514,]));
check(g==2^435,"two minors");
print("The gcd of the first and last 260-row minors is 2^435");
\\ Coordinate heights via traces against the integral basis.
b=vector(m,j,exponent(vecmax(abs(C[,j])))+1);
lo=vecmin(concat(b[4..131],b[133..260]));
print("Minimum bit length on quadratics ",lo);
P=H*C;
rows=matindexrank(Mod(P,673))[1];
check(#rows==m,"rank at 673");
R=vecextract(P,rows,"1..260");
a=160;
L=R*matdiagonal(vector(m,j,2.0^(-b[j])));
U=round(2^a*L^(-1));
h=vecmax(b);
infty(V)=vecmax(abs(V)*vectorv(#V,i,1));
Y=U*R*matdiagonal(vector(m,j,2^(h-b[j])))-2^(h+a)*matid(m);
check(infty(Y)<2^(h+a-1),"residual");
r=exponent(infty(U))+1-a;
print("Inverse row bound 2^",r);
w=vecmax(vector(514,i,2*norml2(X[,i])));
t=1+ceil((exponent(w)+1)/2)-out;
check(t>0 && w<2^(2*(out+t-1)),"basis bound");
print("Basis length bound 2^",t);
print("Coefficient bound exponent ",1+r+t);
check(lo>=831 && 1+r+t<=77,"coordinate bound");
check(2*(lo-vecmax(v)-1-r-t)>=1502,"quadratic exclusion");
print("Any nonzero quadratic coefficient forces T2 greater than 2^1502");
quit
