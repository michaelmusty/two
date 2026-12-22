\\ Propose a portable basis certificate from the verified six-pass run.
\\ Use the action and coordinates from "pairs", places from "recover".
default(recover,0);
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
maxabs(M)=vecmax(vector(#M,j,vecmax(abs(M[,j]))));
n=257; N=514;
[M,H,G,P,E,Rz]=read("action.bin");
write("theta.txt",(M*E[,1])~);
[T,U,W,F]=read("coordinates.gp");
[X,D,out]=read("precise.bin");
b=384;
check(out>=b && #P==4523 && Rz[,4018]==[30,-30]~,"six passes");
X=X>>(out-b);
realrow(i)=((i-1)%n==0);
imrow(i)=((i-1)%n && ((i-1)%n)%2==0);
V=X;
for(i=1,N,V[i,]=if(realrow(i),1,if(imrow(i),-2,2))*V[i,]);
mult(z)={
    my(a=X*z,B=X,C,Q,R,t);
    for(i=1,N,
        if(realrow(i),B[i,]=a[i]*X[i,],
           if(imrow(i),B[i,]=a[i-1]*X[i,]+a[i]*X[i-1,],
                       B[i,]=a[i]*X[i,]-a[i+1]*X[i+1,]))
    );
    C=G*(V~*B);
    Q=round(C/2^(3*b));
    check(maxabs(C-(Q<<(3*b)))<2^(3*b-120),"rounding margin");
    check(H*Q==Q~*H && Q*E[,1]==z,"action");
    print("Proposed multiplication, maximum entry bits ",1+exponent(maxabs(Q)));
    Q
}
A=mult(-P[,2]);
B=mult(P[,4018]);
J=mult(E[,2]);
check(A*B==B*A && J^2==2*matid(N) && A*J==J*A,"commutations");
write("basis.gp",[A,B,J,H,E]);
print("Wrote action matrices");
S=T^(-1)*concat(U,W);
check(denominator(S)==1 && T*S==concat(U,W),"basis changes");
write("initial.gp",[S[,1..N],S[,N+1..2*N]]);
print("Wrote initial bases, maximum entry bits ",1+exponent(maxabs(S)));
quit
