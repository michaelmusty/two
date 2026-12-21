\\ Pairwise Schur complements bound the last two coefficients, even
\\ when all of the initial 152 coefficients and the translation vary.
default(recover,0);
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
keep=read("outside.bin"); [G1,G2,s]=read("prefix-gram.bin");
k=152; d=#keep;
check(d==1044 && #G1==1474-k && #G2==1474-k,"dimensions");
{
 my(one=10^15,two=10^15,where,tot=0);
 for(i=1,d,
   my(ii=keep[i]-k,a=G1[ii,ii],b=G2[ii,ii]);
   check(min(a,b)>0,"positive residual");
   one=min(one,sqrtint(4*a*b)\s);
   for(j=i+1,d,
     my(jj=keep[j]-k,c=G1[jj,jj],f=G2[jj,jj],v=a*c-G1[ii,jj]^2,w=b*f-G2[ii,jj]^2,x);
     check(min(v,w)>0,"positive pair residual");
     x=sqrtint((4*v*w)\min(a*b,c*f))\s;
     if(x<two,two=x; where=[keep[i],keep[j]]);
     tot++
   )
 );
 print("One extra nonzero coefficient, lower bound ",one);
 print("Two extra nonzero coefficients, lower bound ",two," over ",tot," pairs, least bound at ",where);
 check(tot==d*(d-1)/2 && min(one,two)>=3190,"outside the canonical range")
}
print("No absolute minimizer in the span of the first 152 and any two additional columns");
quit
