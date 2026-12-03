# D181 side checks of the small algebraic steps of good-reduction-proof-d181.md
from itertools import permutations
import sympy as sp
Z,z,a,b,B,l,F4,F7=sp.symbols('Z z a b B l F4 F7')
# 1. disc(2Z^3+3aZ+b) = -108(2a^3+b^2)
f=2*Z**3+3*a*Z+b
assert sp.expand(sp.discriminant(f,Z)+108*(2*a**3+b**2))==0
# 2. substitution Z=B+3z: f(B+3z)/27 = 2z^3+2Bz^2+A1 z+A0/l, and disc(g)=disc(f)/3^6
f=2*Z**3+3*F4*Z+F7/l
A1=(2*B**2+F4)/3; A0=(2*B**3*l+3*F4*B*l+F7)/27
g=2*z**3+2*B*z**2+A1*z+A0/l
assert sp.simplify(f.subs(Z,B+3*z)/27-g)==0
assert sp.simplify(sp.discriminant(g,z)-sp.discriminant(f,Z)/3**6)==0
assert sp.simplify(sp.discriminant(g,z)+4*(2*F4**3*l**2+F7**2)/(27*l**2))==0
# 3. Lemma 1a: W_ae = x_e u_a - x_a u_e gives sum_i dq_i W_ib = x_b (grad q . u) - 2 q u_b for a quadric q (n = 4 variables, generic)
n=4; x=sp.symbols('x0:4'); u=sp.symbols('u0:4')
S=sp.Matrix(n,n,lambda i,j: sp.Symbol('s%d%d'%(min(i,j),max(i,j))))
q=(sp.Matrix([x])*S*sp.Matrix(x))[0]
W=lambda p,e: x[e]*u[p]-x[p]*u[e]
for bb in range(n):
    lhs=sum(sp.diff(q,x[i])*W(i,bb) for i in range(n))
    rhs=x[bb]*sum(sp.diff(q,x[i])*u[i] for i in range(n))-2*q*u[bb]
    assert sp.expand(lhs-rhs)==0
    for aa in range(n):
        for e in range(n):
            assert sp.expand(x[e]*W(aa,bb)-x[bb]*W(aa,e)+x[aa]*W(bb,e))==0
# 4. Lemma 3(b): in S3, a transposition s and a 3-cycle t satisfy s t s^-1 = t^-1; an injective
#    character theta: A3 -> mu_3 with theta(s t s^-1) = theta(t) (trivial action on mu_3) cannot exist.
P=list(permutations(range(3)))
mul=lambda p,q: tuple(p[q[i]] for i in range(3)); inv=lambda p: tuple(sorted(range(3),key=lambda i:p[i]))
sgn=lambda p: sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))%2
A3=[p for p in P if sgn(p)==0]; T=[p for p in P if sgn(p)==1]
for s in T:
    for t in A3:
        assert mul(mul(s,t),inv(s))==inv(t)
gen=[t for t in A3 if t!=(0,1,2)][0]
# characters of A3 = Z/3: theta(gen)=w^k; compatibility needs theta(gen^-1)=theta(gen), i.e. 2k = 0 mod 3
assert [k for k in range(3) if (2*k)%3==0]==[0]
print("all small checks pass")
