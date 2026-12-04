# zeta_F(-1) for F = Q(zeta_32)^+ = product over even Dirichlet characters mod 32 of L(-1,chi), L(-1,chi) = -B_{2,chi}/2
import cmath, math
from fractions import Fraction
N=32
# (Z/32)^* = <-1> x <5>; even characters: chi(-1)=1, chi(5)=w^j, w = exp(2 pi i/8)
def dlog(a):
    for s in (1,-1):
        x=1
        for k in range(8):
            if (s*x)%N==a%N: return k
            x=x*5%N
tot=1
for j in range(8):
    f=N  # compute with imprimitive sum at modulus 32: B_{2,chi} = N * sum chi(a) B2(a/N); valid for the L-function of the character mod 32 (Euler factor at 2 trivial since chi(2)=0 for primitive ones)
    # use primitive conductor: order of w^j: conductor 32 if j odd, 16 if j=2,6, 8 if j=4, 1 if j=0
    cond={0:1,1:32,2:16,3:32,4:8,5:32,6:16,7:32}[j]
    if cond==1:
        L=-Fraction(1,12); tot*=float(L); continue
    s=0
    for a in range(1,cond+1):
        if a%2==0: continue
        k=dlog(a%N if cond==N else [b for b in range(1,N,2) if b%cond==a%cond][0])
        chi=cmath.exp(2j*math.pi*j*k/8)
        x=a/cond
        s+=chi*(x*x-x+1/6)
    B2=cond*s
    tot*=(-B2/2)
print(tot)
print("chi(Gamma^1) =", 2**(2-8)*abs(tot)*(2-1), " half:", 2**(2-8)*abs(tot)/2, " orbifold:", 2-32-(17/2+31/32+9*2/3), 1455/32)
