\\ Check the span over K of the first 152 columns, with any two additions.
default(recover,0);
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
maxabs(M)=vecmax(vector(#M,j,vecmax(abs(M[,j]))));
n=257; N=2*n; k=152;
Y=read("dual_basis.bin")[1];
[T,U,W,F]=read("coordinates.gp");
[M,H,G,P,E,Rz]=read("action.bin");
p=4611686018427388039; q=4611686018427388073;
V=matconcat([2*Y[n+1..N,];Y[1..n,]]);
Q=centerlift(chinese(matsolve(Mod(Y,p),Mod(V,p)),matsolve(Mod(Y,q),Mod(V,q))));
check(Y*Q==V && denominator(Q)==1,"multiplication by rho on all coordinates");
L=(T^(-1))*Q~*T;
check(denominator(L)==1 && L*L==2*matid(N) && L*E==E*[0,2;1,0],"rho in tenth-pass basis");
T0=concat(E,L[,1..k])[k+1..N,];
print("Rho action and truncated subfield coordinates bits ",[exponent(maxabs(L))+1,exponent(maxabs(T0))+1]);
{
 my(g=0,d);
 for(j=1,50,
   d=matdet(T0[j..j+k+1,]); g=gcd(g,d);
   if(g==1,print("Coprime maximal minors after ",j," consecutive windows");break)
 );
 check(g==1,"denominators in the prefix")
}
check(P[,1..k]==matid(N)[,1..k]-E*round(F*T[,1..k]/n),"initial columns");
\\ The annihilator over Q suffices here. Coprime minors below separately
\\ certify integrality of the coefficients for the additional columns.
K0=mathnf(T0~,1)[2][,1..N-2*k-2]; h=#K0;
check(T0~*K0==0 && denominator(K0)==1 && matrank(Mod(K0,p))==h,"annihilator rank");
D0=K0~*(L*P)[k+1..N,];
D1=K0~*P[k+1..N,];
m=#P; inside=0; keep=List();
{
 my(seen=Map(),x);
 for(i=1,m,
   x=D1[,i];
   if(x==0,inside++;next);
   if(!mapisdefined(seen,x),
     mapput(seen,x,i); mapput(seen,-x,i); listput(keep,i))
 )
}
keep=Vec(keep); d=#keep;
check(#P==1474 && inside==392 && d==1044,"quotient classes");
print("Classes inside the span ",inside,", distinct outside up to sign ",d);
minor_gcd(i,j)={
 my(d=0,a0,a1,k);
 forstep(l=1,h,2,
   k=l+1;
   a0=D0[l,i]*D0[k,j]-D0[k,i]*D0[l,j]+2*(D1[l,i]*D1[k,j]-D1[k,i]*D1[l,j]);
   a1=D0[l,i]*D1[k,j]-D0[k,i]*D1[l,j]+D1[l,i]*D0[k,j]-D1[k,i]*D0[l,j];
   d=gcd(d,a0^2-2*a1^2);
   if(d==1,return(1))
 );
 0
}
{
 my(bad=List(),total=0);
 for(i=1,d,for(j=i+1,d,
   if(!minor_gcd(keep[i],keep[j]),listput(bad,[keep[i],keep[j]]));
   total++
 ));
 print("Coprime determinant norms for ",total-#bad," of ",total," pairs outside");
 if(#bad,print("Exceptions ",Vec(bad)[1..min(#bad,16)]));
 check(total==d*(d-1)/2 && !#bad,"possible extra denominators")
}
writebin("outside.bin",keep);
print("Prefix and all additions verified for integrality");
quit
