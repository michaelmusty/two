\\ Compare two bases of this particular degree-514 field. No reduction.
default(recover,0);
default(realbitprecision,576);
check(b,s)=if(!b,print("FAILED ",s);quit(1));
read("input.gp");
[f0,disc0,basis0]=read("basis.bin");
check(n0==514 && poldegree(H)==514 && pollead(H)==1 && H==U^2-2*V^2,"pass eight");
check(H==f0 && disc0==2^2913 && #basis0==514 && basis0[1]==1,"order checkpoint");
check(vecmin(vector(514,j,poldegree(basis0[j])==j-1)),"triangular order");
den0=denominator(content(basis0[514]));
check(pollead(basis0[514])*den0==1 && den0>=2^929272,"last leading coefficient");
radius=730;
check(sum(j=0,513,abs(polcoef(H,j))*radius^j)<radius^514,"root radius");
s0=924392;
check(den0 > (radius^513)*2^s0,"diagonal ratio");
print("Pass eight: root modulus < ",radius,", last denominator bits ",1+exponent(den0));
print("Exact power-coordinate spread >= ",s0,", PARI rule >= ",2*s0+3*514+31," bits");

\\ Same inputs and checks as replay_portable.sh pairs, through the
\\ verified embedding row bound and before any output is written.
read("enclosures.gp");
[act0,act1,actrho,pair0,unit0,tr0,th0]=read("portable.bin");
check(M==(act0<<16) && E==unit0 && H==pair0 && H*G==matid(N),"portable order and trace");
[base0,base1]=read("initial.gp");
check(base0[,513..514]==E,"last two columns");
cols=base0[,1..512];
{
  if(getenv("USE_PASS_EIGHT"),
    read("pass8.gp");
    check(matsize(BKZU)==[512,512] && denominator(BKZU)==1,"pass eight change");
    cols=cols*BKZU~;
    cols-=E*round(tr0*cols/n);
    check(cols[,1]==P[,5032] && maxabs(tr0*cols)<=128,"centered pass eight");
    print("Using the centered pass-eight columns"),
    print("Using the first portable starting basis")
  )
}
C=matconcat([E,cols]);
check(matsize(C)==[514,514] && denominator(C)==1 && abs(matdet(C))==1,"unimodular basis");
\\ PARI's real T2 coordinates use a+b and a-b for a complex value a+bi.
Y=X*C;
{
  for(i=1,N,if(imrow(i),
    my(a0=Y[i-1,],b0=Y[i,]);
    Y[i-1,]=a0+b0; Y[i,]=a0-b0
  ))
}
entryerr=2*rowerr*maxabs(C);
check(entryerr<2^-60 && out==320,"entry accuracy");
print("Portable basis: 1 and sqrt(2) first, entry error < 2^",exponent(entryerr)+1);

\\ Use a floating-point inverse only to propose R / q. Bound its
\\ residual on the exact embeddings with integer and rational arithmetic.
norminf(m)=vecmax(vector(N,j,sum(i=1,N,abs(m[j,i]))));
R=round(q^2*(Y*1.)^(-1));
check(denominator(R)==1 && matsize(R)==[N,N],"integer inverse proposal");
nr=norminf(R)/q;
res=norminf(q^2*matid(N)-R*Y)/q^2+nr*N*entryerr;
check(res<1/2,"inverse residual");
colmax=norminf(Y~)/q+N*entryerr;
invmax=nr/(1-res);
spreadmax=1+exponent(colmax*invmax);
check(colmax*invmax<2^spreadmax,"portable spread");
print("Certified inverse residual < 2^",exponent(res)+1);
print("Maximum column sum < 2^",exponent(colmax)+1,", inverse row sum < 2^",exponent(invmax)+1);
print("Exact portable spread <= ",spreadmax);
print("Exact portable PARI rule <= ",N+31+max(2*spreadmax+2*N,N*spreadmax-2*N)," bits");

\\ Every generator with T2 < 3190 also lies below the stated dyadic cutoff.
\\ Use the exact residual here, independently of the QR timing control.
check(57^2>3190 && 57*invmax<2^48,"coordinates below the canonical bound");
check(N<23^2 && N*entryerr*invmax<=res/(1-res) && res<2^-22,"relative embedding error");
check(3190*(1+23/(2^22-1))^2<319004/100,"dyadic length cutoff");
print("For T2 < 3190, all absolute coordinates < 2^48 and dyadic squared length < 3190.04");

\\ A timing control on the dyadic proposals. Never infer a certified
\\ floating-point factorization from this numerical check.
tstart=getwalltime();
RR=matqr(Y*1.,1)[2];
exps=vector(N,i,exponent(abs(RR[i,i])));
print("Dyadic QR, ",default(realbitprecision)," bits, observed spread ",vecmax(exps)-vecmin(exps),", elapsed ms ",getwalltime()-tstart);
if(getenv("WRITE_FIELD_INPUT"),writebin("field-input.bin",[Y,out,C,entryerr,unit0,tr0]));
print("Basis comparison complete");
quit
