import cmath, math
from fractions import Fraction
f=32
units=[a for a in range(1,f) if a%2]
# (Z/32)^* = <-1> x <5>, order 16; even chars: chi(-1)=1 -> characters of <5> order 8
def dlog(a):
    # a = ±5^k
    for s in (1,-1):
        for k in range(8):
            if (s*pow(5,k,f))%f==a%f: return k
prod=1
for j in range(8):
    chi=lambda a: cmath.exp(2j*math.pi*j*dlog(a)/8)
    # B_{2,chi}= f * sum chi(a) B2(a/f), B2(x)=x^2-x+1/6 ; conductor may be smaller than 32: use imprimitive sum then correct
    # primitive conductor: j=0 ->1, j=4 -> 8 (order2 char of <5> factors mod 8), j=2,6 -> 16, odd j -> 32
    cond={0:1,4:8,2:16,6:16}.get(j,32)
    # build primitive char mod cond: evaluate chi at a lifted
    def prim(a):
        # find b≡a mod cond, b odd coprime to 32
        for b in range(1,f):
            if b%cond==a%cond and b%2: return chi(b)
    if cond==1:
        B2=Fraction(1,6); L=-B2/2*1.0; val=complex(float(L))
    else:
        B2=cond*sum(prim(a)*((a/cond)**2-a/cond+1/6) for a in range(1,cond) if a%2)
        val=-B2/2
    prod*=val
print("zeta_F(-1) =",prod, " target -1455/32 =",-1455/32)
print(prod.real*32)
chi=-30-8.5-31/32-2*9/3
print("orbifold chi(C), t=9:",-(30+8.5+31/32+6), -1455/32)
