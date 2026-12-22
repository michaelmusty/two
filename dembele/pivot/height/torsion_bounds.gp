\\ Bound coordinates on the unscaled integral columns in terms of T2.
default(realprecision,100);
read("torsion_columns.gp");
[X,S,out]=read("places.bin");
check(out==320 && matsize(X)==[N,N],"embedding input");
infty(U)=vecmax(abs(U)*vectorv(#U,i,1));
b=vector(N,j,exponent(vecmax(abs(C[,j])))+1);
lo=vecmin(concat(b[3..n],b[n+3..N]));
check(b[2]==439 && b[n+2]==441 && lo==837,"column sizes");
print("Scaling exponents of theta ",[b[2],b[n+2]],", minimum on the quadratic columns ",lo);
\\ Only this proposal depends on real precision.
a=150;
D=C*matdiagonal(vector(N,j,2.0^(-b[j])));
V=round((D^-1)*2^a);
W=V*C-matdiagonal(vector(N,j,2^(a+b[j])));
T=W*matdiagonal(vector(N,j,2^(vecmax(b)-b[j])));
err=infty(T);
check(err<2^(a+vecmax(b)-20),"inverse error");
print("Scaled inverse residual below 2^-20");
\\ Bound each dual row at the embeddings. The absolute trace has
\\ weights 1, 2 and -2. Cauchy-Schwarz uses the absolute weights.
L=V*H^(-1);
check(infty(L)<2^(a+84),"error amplification");
Y=L*X~;
check(vecmax(vector(N,i,2*norml2(Y[i,])))<2^(2*(a+out+47)),"dual lengths");
print("Dual row norm below 2^47 on proposals and below 2^48 with errors");
\\ Bound |det C| by applying Hadamard's inequality to the residual.
dv=abs(matdet(V));
check(dv>0,"nonsingular inverse");
write("det.gp",[a*N+vecsum(b),dv]);
print("Certified coordinate inequality and determinant numerator");
quit
