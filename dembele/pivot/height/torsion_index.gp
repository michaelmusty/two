\\ Recover a generator for the odd quotient from the field alone.
read("torsion_columns.gp");
[expdet,dv]=read("det.gp");
rhs=read("theta2.bin");
print("Solving for theta squared in the quadratic basis");
w=matsolve(C,rhs);
d=denominator(w);
m=d>>valuation(d,2);
x=d*w;
check(denominator(x)==1 && C*x==d*rhs,"exact relation");
check(m%2 && m%3 && exponent(m)+1==407981 && valuation(d,2)==2,"denominator");
v=vector(N,i,gcd(m,x[i]));
check(vecmin(v)==1 && vecmax(v)<512,"odd witness");
print("Odd order bits ",1+exponent(m),", coprime coordinates ",sum(i=1,N,v[i]==1)," of ",N);
print("Largest coordinate gcd ",vecmax(v));
\\ With the residual < 2^-20, Hadamard costs a factor < 3/2.
\\ The dyadic valuation and this lower divisor force equality.
check(dv>0 && 4*2^(expdet-4099)<5*dv*m,"determinant upper bound");
print("Index is exactly 2^4099 times the odd order");
quit
