\\ Numerical ranking of especially simple translations theta - s*(i+j*pi).
\\ Score the actual coefficients up to rounding. Recheck any selected shift exactly.
default(realprecision,450);
read("../reduce_poly/fAB.gp");
r=sqrt(2); s=2^31*3^24*(7*701*2459*14423*1783867*5620469)^4;
P=Polrev(vector(258,i,(A[i]+r*B[i])*1. >> (400*(258-i))));
Q=Polrev(vector(258,i,(A[i]-r*B[i])*1. >> (400*(258-i))));
s=s/2^400;
score(i,j)={
  my(w=Vec(subst(P,'x,'x+s*(i+j*r))*subst(Q,'x,'x+s*(i-j*r))));
  my(t=vector(#w,k,if(w[k]==0,0,exponent(w[k])+1+400*(k-1))));
  [vecsum(t),vecmax(t),i,j];
}
baseline=score(0,0);print("baseline ",baseline);if(baseline!=[53010829,205394,0,0],quit(1));
best=baseline; hi=baseline;
{
 for(i=-6,6,for(j=-10,7,my(v=score(i,j));
    if(v[2]<=baseline[2]&&v[1]<best[1],best=v);
    if(v[1]<=baseline[1]&&v[2]<hi[2],hi=v);
 ));
 print("smallest total ",best," smallest maximum ",hi);
 for(i=-24,24,for(j=-42,42,
    if((i%4==0&&j%4==0)||abs(i-j)>46,next);
    my(v=score(i/4,j/4));
    if(v[2]<=baseline[2]&&v[1]<best[1],best=v);
    if(v[1]<baseline[1]&&(v[2]<hi[2]||(v[2]==hi[2]&&v[1]<hi[1])),hi=v);
 ));
 print("quarter steps, smallest total ",best," smallest maximum ",hi);
}
quit
