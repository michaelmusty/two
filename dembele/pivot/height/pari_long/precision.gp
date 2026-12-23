\\ Estimate the precision requested by get_red_G in 64-bit PARI 2.17.4.
\\ Run in the completed order directory after checking the basis file hash.
read("input.gp");
data0=read("basis.bin");
if(data0[1]!=H || data0[2]!=D0 || #data0[3]!=n0,error("wrong checkpoint"));
B=data0[3];
den=apply(z->denominator(content(z)),B);
checkcol(j)=poldegree(B[j])==j-1 && pollead(B[j])*den[j]==1;
if(!vecmin(vector(n0,j,checkcol(j))),error("expected triangular basis with reciprocal leading coefficients"));
idx=prod(j=1,n0,den[j]);
first=1; while(first<=n0 && B[first]==x^(first-1),first++);
print("initial powers ",first-1," index bits ",exponent(idx)+1," index v2 ",valuation(idx,2));
for(j=1,n0,if(den[j]>1,print("degree ",j-1," denominator bits ",exponent(den[j])+1," v2 ",valuation(den[j],2))));
eBD=1+vecmax(vector(n0,j,exponent(B[j]*den[j])));
\\ Fujiwara bound for a monic polynomial with nonzero constant term.
logtwo(z)=log(abs(z))/log(2);
er=max(0,1+vecmax(vector(n0,j,if(polcoef(H,j-1)==0,-1,(logtwo(polcoef(H,j-1))-(j==1))/(n0+1-j)))));
roundword(n)=64*ceil(n/64);
extra=roundword(floor(n0*er+eBD+logtwo(n0)));
p0=roundword(n0+32);
print("degree ",n0," nontrivial denominators ",#select(z->z>1,den));
print("largest denominator bits ",exponent(den)+1," numerator bits ",eBD);
print("Fujiwara log2 bound ",er);
print("estimated first precision in bits ",p0+extra," = ",p0," + ",extra);
print("GiB for n^2 real mantissas at that precision ",n0^2*(p0+extra)/2.^33);
quit
