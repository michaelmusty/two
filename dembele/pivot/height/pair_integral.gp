\\ Prove that integral combinations on every pair have integral coefficients.
default(recover,0);
read("pair_inputs.gp");
h=256; p=4611686018427388039; q=4611686018427388073;
V=matconcat([2*Y[n+1..N,1..h];Y[1..n,1..h]]);
Q=centerlift(chinese(matsolve(Mod(Y,p),Mod(V,p)),matsolve(Mod(Y,q),Mod(V,q))));
check(denominator(Q)==1 && Y*Q==V,"rho on coordinates");
check(Q~*base==base[1..h,]*[0,2;1,0],"rho on 1 and sqrt(2)");
\\ phi_i(x) = i-th coordinate of rho*x + rho times i-th coordinate of x.
A=Q~*Z; B=Z[1..h,]; a=base[1..h,2]; b=base[1..h,1];
\\ Make an R-linear retraction onto R using Bezout on the norms at 1.
u=vector(h,i,a[i]^2-2*b[i]^2);
c=vector(h); g=0;
{
 for(i=1,h,
   my(d=gcdext(g,u[i]));
   c*=d[1]; c[i]=d[2]; g=d[3];
   if(g==1,break)
 )
}
check(c*u~==1,"retraction");
r0=vector(h,i,c[i]*a[i]); r1=vector(h,i,-c[i]*b[i]);
check(r0*a+2*r1*b==1 && r1*a+r0*b==0,"value at 1");
psi0=r0*A+2*r1*B; psi1=r0*B+r1*A;
D0=A-a*psi0-2*b*psi1;
D1=B-b*psi0-a*psi1;
print("Verified ",h," coordinate forms and the retraction onto Z[sqrt(2)]");
\\ Norms of 2 by 2 minors on columns i,j after subtracting the retraction.
minor_gcd(i,j)={
 my(d=0,a0,a1,k);
 forstep(l=1,h,2,
   k=l+1;
   a0=D0[l,i]*D0[k,j]-D0[k,i]*D0[l,j]+2*(D1[l,i]*D1[k,j]-D1[k,i]*D1[l,j]);
   a1=D0[l,i]*D1[k,j]-D0[k,i]*D1[l,j]+D1[l,i]*D0[k,j]-D1[k,i]*D0[l,j];
   d=gcd(d,a0^2-2*a1^2);
   if(d==1,return(1))
 );
 d
}
check(minor_gcd(1,1)==0,"equal columns control");
D0[,1]*=2; D1[,1]*=2;
check(minor_gcd(1,2)==4,"doubled column control");
D0[,1]/=2; D1[,1]/=2;
print("Controls passed for repeated and doubled columns");
{
 my(d,count=0,bad=List());
 for(i=1,m,for(j=i+1,m,
   d=minor_gcd(i,j); count++;
   if(d!=1,listput(bad,[i,j,d]))
 ));
 print("Coprime determinant norms for ",count-#bad," pairs out of ",count);
 if(#bad,print("Exceptions ",Vec(bad)[1..min(20,#bad)]));
 check(count==pairs && !#bad,"possible denominators")
}
print("All pairs verified over the full quadratic field");
quit
