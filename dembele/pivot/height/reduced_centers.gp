\\ From a reduced_poly.gp file, generate hints for the two root disk checks.
\\ The verification uses only the coefficients and the dyadic hints.
default(realprecision,720);
read("reduced_poly.gp");
H=vector(2,e,precision(Polrev(gU)+(3-2*e)*sqrt(2)*Polrev(gV),90));
default(realprecision,72);
{
  for(e=1,2,
    my(R=polroots(H[e]), F=Str("centers",e,".txt"), count=0);
    if(#R!=257 || imag(R[1])!=0, error("unexpected degree or real root"));
    for(i=1,#R,
      if(imag(R[i])>=0,
        write(F,round(2^120*real(R[i]))," ",round(2^120*imag(R[i])));
        count++
      )
    );
    if(count!=129,error("wrong signature"));
    print("Wrote ",F)
  )
}
quit
