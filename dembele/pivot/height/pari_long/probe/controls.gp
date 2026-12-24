\\ Mixed signatures, power and non-power bases, and repeated signs.
default(debug,1);
{
 fields=[x^3-2,x^4-8,x^4-2^363,x^5-3*x+1,x^6-2,x^7-2,x^8+1,x^8-2*x-2,
         x^9-2,x^10-2,x^12-2,x^16-2];
 for(i=1,#fields,
   h=fields[i]; if(!polisirreducible(h),error("bad control ",i));
   b=nfbasis(h); s=polsturm(h);
   if(s==poldegree(h),error("expected a nonreal place"));
   for(t=1,2,
     a=if(t==1,polredbest([h,b],1),polredabs([h,b],1));
     if(poldegree(a[1])!=poldegree(h) || pollead(a[1])!=1 || denominator(a[1])!=1,error("bad polynomial"));
     if(a[2].mod!=a[1] || subst(h,'x,a[2])!=0,error("bad map"));
     print("CHECK ",i," ",t," ",poldegree(h)," ",s," ",a)
   )
 );
}
quit
