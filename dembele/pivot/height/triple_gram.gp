\\ D193 only. Use the two Schur bounds from the pair replay.
default(recover,0);
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
keep=read("outside.bin"); [G1,G2,s]=read("prefix-gram.bin");
d=#keep; k=152; n=257;
check(d==1044 && #G1==1474-k && #G2==1474-k && s==2^24,"dimensions");
\\ In prefix_gram.gp the error before subtracting 308 I is actually
\\ at most 1 + 2*n*4096*4*s/2^50 per entry. This covers 155 columns.
check((2^50+2*n*4096*4*s)*(k+3)<=2*(k+2)*2^50,"three additions");
\\ Its final rounding needs 3 I on triples. Two have been subtracted.
\\ Rounding once more to the nearest integer costs at most 3/2 I.
output(G)={
 my(A=matrix(d,d,i,j,G[keep[i]-k,keep[j]-k]));
 A=round((A-1)/s)-2;
 check(A==A~,"symmetric bounds");
 for(i=1,d,write("tri-gram.txt",strjoin(Vec(A[i,])," ")))
}
output(G1); output(G2);
print("Wrote both Gram bounds on the 1044 representatives");
quit
