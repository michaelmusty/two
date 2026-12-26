\\ Source this after pair_inputs.gp. Use the same old order and retain
\\ the first occurrence of every new class up to sign.
np=Vecsmall(getenv("PROJECTED_PASSES"))[1]-48;
check(Str(np)==getenv("PROJECTED_PASSES") && np>=1 && np<=9,"number of passes");
{
 my(seen=Map(),L,X,keep,old=#Z,D,found,leads=List());
 for(j=1,old,mapput(seen,Z[,j],j);mapput(seen,-Z[,j],-j));
 check(#seen==2*old,"old list");
 for(i=1,np,
   read(Str("pass",i,".gp"));
   L=BKZU~;
   check(matsize(L)==[512,512] && denominator(L)==1 && abs(matdet(L))==1,"unimodular pass");
   X=U[,1..512]*L;
   D=round(F*X/n);
   X-=base*D;
   check(maxabs(F*X)<=128 && denominator(X)==1,"centered integral classes");
   keep=List();
   for(j=1,#X,
     if(!mapisdefined(seen,X[,j],&found),
        listput(keep,j);found=#Z+#keep;
        mapput(seen,X[,j],found);mapput(seen,-X[,j],-found));
     if(j==1,listput(leads,found))
   );
   print("Pass ",i,": ",#keep," additional classes, first column ",leads[i]);
   if(#keep,Z=concat(Z,matrix(N,#keep,k,j,X[k,keep[j]])))
 );
 check(#seen==2*#Z,"class signs");
}
m=#Z; pairs=m*(m-1)/2;
print("Enlarged list ",m,", unordered pairs ",pairs);
