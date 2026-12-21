\\ D193, input from replay_pairs.sh. Check quotients of the centered lifts.
default(recover,0);
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
[A,out]=read("certified.bin");
n=257; N=514; m=1474; q=2^out; t0=getwalltime();
check(matsize(A)==[N,m] && denominator(A)==1 && out==320,"pair data");
s=2^96; B=768; D=2^21; target=10175661;
check(target*B^2<4000000*D,"norm cutoff");
\\ At a real place of K each conjugate pair is stored by two real rows.
\\ X and Y represent the column and its reciprocal (conjugated),
\\ R and S their squared moduli. Include multiplicities on X and R.
place(e)={
 my(X=matrix(n,m),Y=X,R=matrix(129,m),S=R,off=(e-1)*n);
 my(k,h,u,v,w,wmin=740^2*q^2,wmax=0);
 for(j=1,m,for(l=1,129,
    k=if(l==1,1,2*l-2); h=if(l==1,1,2);
    u=A[off+k,j]; v=if(l==1,0,A[off+k+1,j]); w=u^2+v^2;
    wmin=min(w,wmin); wmax=max(w,wmax);
    X[k,j]=h*((s*u)\q); Y[k,j]=(s*q*u)\w;
    if(l>1,X[k+1,j]=h*((s*v)\q); Y[k+1,j]=(s*q*v)\w);
    R[l,j]=h*((s*w)\q^2); S[l,j]=(s*q^2)\w
 ));
 check(40^2*wmin>q^2 && wmax<740^2*q^2,"absolute values");
 print("Checked dyadic magnitudes at place ",e," between 1/40 and 740");
 [X~*Y,R~*S]
}
[J1,H]=place(1); [J2,F]=place(2); H+=F; F=0;
print("Trace and size matrices complete at ",(getwalltime()-t0)\1000," s");
\\ Numerical error bounds with the replay's 2^-87 embedding error.
eps=2^-87;
check(740+eps<B && 1/40-eps>1/64,"uniform magnitudes");
ex=eps+2/s; ey=64^2*eps+2/s;
er=2*B*eps+1/s; es=2*64^3*eps+1/s;
te=2^-53; he=2^-34;
check(N*(ex*64+B*ey+ex*ey)<te/2,"absolute trace precision");
check(N*(er*64^2+B^2*es+er*es)<he,"T2 precision");
\\ (J1-J2)/sqrt(2) has rational target. Use a dyadic reciprocal.
c=sqrtint(s^2/2);
check((c+1)^2*2>s^2 && 2*c^2<=s^2 && N*B*64/s<te/2,"second trace precision");
\\ For |x-p/d|<te and d<=D, |r*x-h|+r*te < 1/D forces r*p/d=h.
\\ The rational approximation only proposes h/r. Test both inequalities.
reject(x)={
 my(f=bestappr(x,2^25),r=denominator(f),h=numerator(f));
 abs(r*x-h)+r*te < 1/D && (r>D || abs(r*x-h)>r*te)
}
check(!reject(1/3) && !reject(1/D+te/2) && reject(1/(D+1)),"rational controls");
{
 my(count=0,raw=0,first=0,second=0,coarse=0,where,low=10^30*s^2,nextlo=low,z,w);
 for(j=1,m,for(i=1,m,
    z=J1[i,j]+J2[i,j];
    if(i==j,
       check(abs(z-N*s^2)<te*s^2 && abs(H[i,j]-N*s^2)<he*s^2,"identities"); next);
    count++;
    if(H[i,j]<low,nextlo=low; low=H[i,j]; where=[i,j],nextlo=min(nextlo,H[i,j]));
    if(H[i,j]+he*s^2<3190*s^2,raw++,check(H[i,j]-he*s^2>=3190*s^2,"threshold"));
    if(abs(z-round(z/s^2)*s^2)>te*s^2,coarse++);
    if(reject(z/s^2),first++;next);
    w=(J1[i,j]-J2[i,j])*c;
    if(reject(w/s^3),second++;next);
    if(count-first-second<8,print("Survivor ",[i,j]))
 ));
 print("Ordered ratios ",count,", raw T2 below 3190 for ",raw);
 print("Raw T2 smallest at ",where,", times 10000 in ",[floor(10^4*(low/s^2-he)),ceil(10^4*(low/s^2+he))]);
 check(nextlo-low>2*he*s^2,"unique raw minimum");
 z=J1[where[1],where[2]]+J2[where[1],where[2]];
 print("Absolute trace of this ratio times 10000 in ",[floor(10^4*(z/s^2-te)),ceil(10^4*(z/s^2+te))]);
 print("Raw ratios with nonintegral absolute trace ",coarse);
 print("Exclusions by first and second rational trace ",[first,second]);
 print("Remaining pairs ",count-first-second);
 check(count==m*(m-1) && first+second==count && coarse==count,"possible integral improvements")
}
print("All ratio tests passed after ",(getwalltime()-t0)\1000," s");
quit
