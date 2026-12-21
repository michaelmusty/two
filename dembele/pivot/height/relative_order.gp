\\ Recheck H06 membership and certify the exact index of the dual basis.
\\ Run in the D193 field/ directory. RELATIVE_ORDER points to reduce_poly.
default(recover,0);
check(b,s)=if(!b,print("FAILED: ",s);quit(1));
dir=getenv("RELATIVE_ORDER");
read(Str(dir,"/knap1.gp"));
A2=read(Str(dir,"/dyadic_lattice.bin"));
Y=read("dual_basis.bin")[1];
n=257; N=2*n;
check(matsize(Y)==[N,N] && denominator(Y)==1,"basis format");
check(KN>1 && KN%2 && (KR^2-2)%KN==0 && gcd(KW[1],KN)==1,"odd index");
w=concat(KW,vector(n,i,(KR*KW[i])%KN));
check((w*Y)%KN==0,"odd membership");
print("Odd congruence verified for every column, modulus bits ",exponent(KN)+1);
check(A2[2]>=-12 && A2[3]>=2,"dyadic precision");
M=(2^12*A2[1])%2^14;
check(denominator(M)==1 && (M*Y)%2^14==0,"dyadic membership");
H=mathnfmodid(matkermod(M,2^14),2^14);
check(abs(matdet(H))==2^4613,"dyadic index");
print("Dyadic congruence verified for every column, index 2^4613");
\\ |det Y| is a multiple of L by the two congruences and their
\\ coprime indices. Prove the quotient is +1 or -1 by Hadamard.
L=KN*2^4613;
b=sqrtint(prod(i=1,N,norml2(Y[i,])))\L;
print("Expected index bits ",exponent(L)+1,", bound for quotient bits ",exponent(b)+1);
{
 my(p=2^62,modulus=1,sg=0,d,count=0);
 while(modulus<=2*b,
   p=nextprime(p+1);
   if(L%p,
     check(isprime(p),"determinant modulus");
     d=centerlift(matdet(Mod(Y,p))/Mod(L,p));
     if(!count,sg=d);
     check(abs(sg)==1 && d==sg,"determinant residue");
     modulus*=p; count++
   )
 );
 print("Verified determinant quotient ",sg," at ",count," primes, product bits ",exponent(modulus)+1);
 check(abs(sg)==1 && modulus>2*b,"determinant bound")
}
print("Exact H06 index verified");
quit
