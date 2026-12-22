\\ Verify the action of two primitive integers on a common lattice.
\\ The two discriminants, including their gcd, are checked separately.
default(recover,0);
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
maxabs(M)=vecmax(vector(#M,j,vecmax(abs(M[,j]))));
n=257; N=2*n;
[A,B,J,H,E]=read("basis.gp");
read("polynomials.gp");
for(i=1,4,check(matsize([A,B,J,H][i])==[N,N],"matrix size"));
check(matsize(E)==[N,2] && denominator([A,B,J,H,E])==1,"integral data");
check(H==H~ && A~*H==H*A,"symmetric pairing");
check(matdet(H)==2^2913,"discriminant of the proposed basis");
e=E[,1];
check(A*B==B*A && A*J==J*A && J*J==2*matid(N) && J*e==E[,2],"commuting actions");
print("Integral actions and determinant verified");
\\ A nonzero vector killed by an irreducible degree-514 polynomial is cyclic.
\\ For the first action also identify the trace functional by Newton sums.
test_action(M,u,v,first)={
  my(a=Polrev(u),b=Polrev(v),f=a^2-2*b^2,c=Vec(f),z=e,t=e~*H,w=c[N+1]*e,s=vector(N),r);
  check(poldegree(a)==n && pollead(a)==1 && b!=0 && poldegree(b)<n,"relative polynomial");
  check(polisirreducible(Mod(a+8*b,31)) || polisirreducible(Mod(a-8*b,31)),"irreducible at 31");
  check(t*e==N,"trace of 1");
  r=u[1]*e+v[1]*E[,2];
  for(j=1,N,
    z=M*z;
    w+=c[N+1-j]*z;
    if(first && j<N,
      s[j]=-j*c[j+1]-sum(i=1,j-1,c[i+1]*s[j-i]);
      check(t*z==s[j],"trace of power")
    );
    if(j<=n,r+=u[j+1]*z+v[j+1]*(J*z))
  );
  check(w==0 && r==0,"polynomial identities");
  print("Checked degree ",poldegree(f)," with trace ",-c[2],if(first," and all basis moments",""))
}
test_action(A,xU,xV,1);
test_action(B,yU,yV,0);
F=matdiagonal([1/2,1/4])*E~*H;
check(denominator(F)==1 && F*E==n*matid(2),"relative traces");
\\ The field map for y is checked separately against the D193 equation.
\\ Here we tie that same map to an integral column in this basis.
thvec=read("theta.txt")~;
check(#thvec==N && denominator(thvec)==1,"thvec coordinates");
{
  my(w=0*e,t=J*thvec);
  forstep(i=n,1,-1,
    w=B*w + i*(yU[i+1]*thvec+yV[i+1]*t)-pU[i]*e-pV[i]*E[,2]
  );
  check(w==0,"derivative times theta equals the map numerator")
}
print("Verified the D193 column against the pass-six map");
writebin("portable.bin",[A,B,J,H,E,F,thvec]);
print("Portable actions verified");
quit
