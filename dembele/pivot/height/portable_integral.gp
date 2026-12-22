\\ Set up the same determinant test in the public basis.
default(recover,0);
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
n=257; N=2*n; h=256;
[A,B,J,H,base,F,thvec]=read("portable.bin");
Z=read("action.bin")[4];
m=#Z; pairs=m*(m-1)/2;
Q=J[1..h,]~;
