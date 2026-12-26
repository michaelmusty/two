\\ Check the columns and combinations used by polred_aux for this basis.
\\ The criterion here is T2, not PARI's discriminant ordering.
default(recover,0);
check(b,s)=if(!b,print("FAILED ",s);quit(1));
n=257; N=2*n;
[Y,p,C,err,E,F]=read("field-input.bin");
T=if(getenv("READ_FIELD_CHANGE"),read("field-change.gp"),read("field-change.bin"));
check(p==320 && err<2^-60 && C[,1..2]==E && F*E==n*matid(2),"embedding data");
check(matsize(T)==[N,N] && denominator(T)==1 && abs(matdet(T))==1,"unimodular");
check(T[,1..2]==matid(N)[,1..2],"fixed subfield basis");
q=2^p; V=Y*T; Z=C*T; traces=F*Z;
[base0,base1]=read("initial.gp"); read("pass8.gp");
record=base0[,1..512]*BKZU[1,]~;
record-=E*round(F*record/n);
check(F*record==[-74,64]~,"pass-eight trace");
eps=2^(1+exponent(err));
check(err<eps,"entry bound");
least=vector(2,i,10^30); upper=least; best=vector(2);
count=0; proper=0; matches=0; other=10^30;
seen=Map(); wide=0; wideleast=10^30;
score(a,v,tr,z,tag)={
  my(k=round(tr/n),d,b,t,u=a[3..N]);
  count++;
  if(u==vector(N-2)~,return());
  proper++;
  for(h=1,2,
    if(h==2,a[1]-=k[1];a[2]-=k[2];v-=Y[,1..2]*k);
    d=eps*vecsum(abs(a));
    b=N*d*(2*vecmax(abs(v))/q+d);
    t=norml2(v)/q^2;
    least[h]=min(least[h],t-b);
    if(t+b<upper[h],upper[h]=t+b;best[h]=tag);
    if(h==2,
      z-=E*k;
      if(z==record || z==-record,matches++,other=min(other,t-b));
      \\ Count each class once modulo sign and integral subfield shifts.
      if(!mapisdefined(seen,u),
        mapput(seen,u,1); mapput(seen,-u,1);
        if(#select(x0->x0!=0,u)>2,wide++;wideleast=min(wideleast,t-b))
      )
    )
  )
}
{
  for(j=2,N,
    score(T[,j],V[,j],traces[,j],Z[,j],[j]);
    for(i=1,min(3,j-1),
      forstep(s=-1,1,2,
        score(T[,i]+s*T[,j],V[,i]+s*V[,j],traces[,i]+s*traces[,j],Z[,i]+s*Z[,j],[i,s*j])
      )
    )
  )
}
check(count==3585 && proper==3582 && #seen==2*1534,"test count");
print("Expressions ",count,", outside Q(sqrt(2)) ",proper);
print("Distinct classes up to sign and translation ",#seen/2,", using at most two input classes ",#seen/2-wide);
if(wide,print("Using more than two input classes ",wide,", centered T2 at least ",floor(wideleast)));
for(h=1,2,print(if(h==1,"Raw","After integral subfield translations")," minimum T2 times 10000 in [",floor(10000*least[h]),", ",ceil(10000*upper[h]),"], upper witness ",best[h]));
print("Matches to pass eight up to sign and translation ",matches);
print("Every other centered expression has T2 at least ",floor(other));
check(other>82404442667/10000,"review potential improvement");
print("No improvement over pass eight by T2");
quit
