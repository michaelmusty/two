\\ Read the order certified by replay_portable.sh and the 255 D190 columns.
\\ The original pencil uses 1, theta/4 and half of each new column.
default(recover,0);
check(b,s)=if(!b,print("FAILED ",s);quit(1));
n=257; N=514;
[A,B,J,H,E,F,th]=read("portable.bin");
Z=read("quadratic.gp");
check(matsize(Z)==[N,n-2] && denominator(Z)==1,"quadratic columns");
U=matconcat([E[,1],th,Z]);
C=concat(U,J*U);
check(C[,1]==E[,1] && C[,n+1]==E[,2] && C[,2]==th,"column order");
