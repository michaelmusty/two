\\ Reconstruct the lists in the tenth-pass basis, with no H07 inputs.
default(recover,0);
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
maxabs(M)=vecmax(vector(#M,j,vecmax(abs(M[,j]))));
n=257; N=2*n; T=matid(N);
[A,B,J,H,E,F,thvec]=read("portable.bin");
[U,W]=read("initial.gp");
base=E;
{
  for(i=1,2,
    my(C=if(i==1,U,W));
    check(matsize(C)==[N,N] && denominator(C)==1 && abs(matdet(C))==1,"initial basis");
    check(C[,N-1..N]==E && maxabs(F*C[,1..N-2])<=128,"centered lifts")
  )
}
Z=matconcat([T-base*round(F*T/n),U[,1..N-2],W[,1..N-2]]);
{
 my(seen=Map(), keep=List(), v);
 for(j=1,#Z,
   v=Z[,j];
   if(v!=0 && !mapisdefined(seen,v),
     listput(keep,j); mapput(seen,v,j); mapput(seen,-v,j))
 );
 check(#keep==1474 && keep[2]==2,"class list");
 Z=matrix(N,#keep,i,j,Z[i,keep[j]])
}
read("projected_append.gp");
check(#Z>=4523 && A*E[,1]==-Z[,2] && B*E[,1]==Z[,4018],"two primitive elements");
G=H^(-1);
check(G*H==T,"inverse pairing");
writebin("action.bin",[A,H,G,Z,E,F*Z]);
writebin("coordinates.gp",[T,U,W,F]);
print("Checked two generators in columns 2 (negated) and 4018");
quit
