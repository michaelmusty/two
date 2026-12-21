# A cubic identity that distinguishes the two Galois groups

20 December 2026. D196. **All 815 packets passed.** The
[complete verification record](../pivot/results/theta_d196/verified.json)
covers 52,160 primes and 208,640 embeddings. The bound in section 3
turns these finite calculations into an exact identity. This proves
the full Galois group of the
[degree-514 polynomial](../pivot/results/theta_d193/polynomial514.json).
It starts with the dichotomy in the [field proof](field-d193.md#4-the-two-group-possibilities).

## 1. The group test

Use $K=\mathbf Q(\sqrt2)$, $\omega^2+\omega+1=0$ and
$k=K(\omega)$. Let $f$ be the integral polynomial of degree 257
over $K$ in D193, $E$ its splitting field over $K$ and $L$ the
normal closure over $\mathbf Q$. The fields $E$ and $k$ are
disjoint over $K$ since $k/K$ is quadratic ramified above 3
and $E/K$ is unramified there.

Suppose $P(X,Y),b(X)$ are polynomials over $k$ satisfying

$$
 (X-Y)\big(P(X,Y)^3-b(X)b(Y)\big)=0
 \quad\bmod\big(f(X),f(Y)\big).\qquad (1)
$$

For four distinct roots $x,y,u,v$ with the following four values
nonzero, form

$$
R(x,y,u,v)=\frac{P(x,u)P(y,v)}{P(x,v)P(y,u)} .
$$

Equation (1) implies $R^3=1$. In particular $R\in k$. If the group
of $f$ over $K$ were $A_{257}$, an automorphism over $k$ would
interchange $x,y$ while fixing $u,v$, using a second transposition
on two other roots. It would take $R$ to $1/R$ while fixing it.
Thus **one nontrivial ratio rules out $A_{257}$**.

The [witness](../pivot/results/theta_d196/audit.json) gives four
roots in the residue field at $\sqrt2=283,\omega=255$ modulo 673.
The [audit](../pivot/theta/audit196.py) verifies the field polynomial
$Z^{17}+Z+131$ is irreducible, the reduction of $f$ is squarefree
and all four roots are distinct. It computes the ratio using the
matrices below. The four factors are nonzero and the ratio is 255.
The roots lift simultaneously by Hensel's lemma. The four integral
values therefore remain nonzero and the ratio differs from 1 in
characteristic zero.

With (1) certified, D193 gives

$$
 \mathrm{Gal}(E/K)=\mathrm{PSL}_2(256)\rtimes C_4,\qquad
 \mathrm{Gal}(L/\mathbf Q)=
       \mathrm{SL}_2(256)^2\rtimes C_8 .
$$

Here $C_4$ acts by fourth powering. A generator of $C_8$ exchanges
the two factors, applying this field automorphism on return. The
order over $\mathbf Q$ is $`2\,251\,731\,094\,732\,800`$.
This is the group in [Dembélé, Theorem 2 and Corollary 3](https://arxiv.org/pdf/0811.4379#page=3).
Identification of the fields is a separate question.

## 2. Two explicit polynomials

Put $n=257$. The data are $f$, two symmetric $n$ by $n$ matrices
$B,C$ over $\mathbf Z[\sqrt2]$, a vector $c$ of length $n$ and a
symmetric matrix $T$ over $\mathbf Z[\sqrt2,\omega]$. With $e_0$
the first standard column define

```math
\begin{aligned}
d &= \det B, \\[0pt]
G(X) &= \mathrm{adj}(XB-4C)B e_0, \\[0pt]
P(X,Y) &= G(X)^t T G(Y), \\[0pt]
b(X) &= d^2 f'(X)^2 G(X)^t c .
\end{aligned}
```

These formulas suffice as definitions for the proof. In particular
there is no assumption that the entries of $c,T$ represent geometric
quantities. [D195](character-d195.md) explains how they were found.

The [input writer](../pivot/theta/prepare196.py) serializes integers
with a signed 32-bit little-endian byte count followed by the absolute
value in that many little-endian bytes. The sign is that of the count.
First come the coefficients of $f$ in ascending order, then the upper
triangles of $B,C$ in row order, then $c$ and the upper triangle of $T$.
The coordinate orders are $1,\sqrt2$ and $1,\sqrt2,\omega,\sqrt2\omega$.
The SHA-256 of the binary file is
`ad8874156f23070dc57bd288f4fe91871e2dc1a6759836145d3f4df4d941316a`.
The audit reads those bytes, checks $f$ against D191 with the scaling
of D193, and checks the original matrix digest and all bounds. It
also gives $\det B=46$ at the chosen prime over 673.

## 3. Deterministic bound

Use the submultiplicative coordinate weight

$$
  w(a+b\sqrt2+u\omega+v\sqrt2\omega)
     =|a|+2|b|+2|u|+4|v|.
$$

Indeed the two relations have right-hand weights at most the squares
of the generator weights. For polynomials sum the weights of the
terms, giving each $X$ or $Y$ weight $M=2^{408}$. The coefficient
bounds $w(f_{n-j})\le 2^{407j}$ imply
$\sum_{i\lt n}w(f_i)M^i\lt M^n$ by a geometric series. Hence taking
remainders by the monic polynomial $f$ in either variable cannot
increase this norm.

Let

$$
 H=\prod_i\left(M w(B_{i0})+
        \sum_j(M w(B_{ij})+4w(C_{ij}))\right).
$$

Expanding along permutations gives $w(d)\le D=\lfloor H/M^n\rfloor$.
By Cramer's rule $G_j$ is the determinant with column $j$ replaced by
$B e_0$. Multiplying that column by $M$ gives the extra term included
in the row bound. Thus $\sum_j w(G_j)\le A=n\lfloor H/M\rfloor$.
With $W=\sum_{i=1}^n i w(f_i)M^{i-1}$ put

$$
 U=A^2\max_{i,j}w(T_{ij}),\qquad
 V=D^2 W^2 A\max_i w(c_i).
$$

Both the [calculation](../pivot/results/theta_d196/bound.json)
and the audit give

$$
 w(P)\le U,\qquad w(b)\le V,\qquad
 2M(U^3+V^2)<2^{3129216}.
$$

This last bound applies to every integer coordinate of every
coefficient after reduction in (1). The [52,160 distinct proved primes](../pivot/results/theta_d196/primes.txt)
are each greater than $2^{60}$ and congruent to 1 modulo 3072. Their
product exceeds $2^{3129600}$. Both signs of $\sqrt2$ and both images
of $\omega$ are used at each prime. Vanishing at all four embeddings
gives zero modulo the rational prime in every coordinate, because
the two evaluation matrices are invertible. Divisibility by the full
product then forces each coordinate to be zero.

## 4. Checking one prime

The [worker](../pivot/theta/cubic196.c) inverts $B$ locally by solving
$BF=4C$ and uses the coefficient vectors of
$g(X)=\mathrm{adj}(XI-F)e_0$. Starting with $g_{256}=e_0$,
use $g_{j-1}=F g_j+f_j e_0$ and check $F g_0+f_0 e_0=0$.
The 257 vectors are checked to be independent. This proves that
$F$ is cyclic with characteristic polynomial $f$ and that the
computed polynomial vector is $g$, since $(XI-F)g=f e_0$.
Consequently $G=d g$. With $d$ invertible the common factor $d^6$
in (1) can be canceled. Use $g$ in place of $G$ and omit $d^2$
in the definition of $b$.

### A coefficient pairing

Over the residue field put
$`\ell(h)=[X^{256}]\, (h\bmod f)`$. The pairing $(a,b)\mapsto\ell(ab)$
is nondegenerate. A nonzero reduced polynomial of degree $j$ pairs
nontrivially with $X^{256-j}$. The tensor of the two pairings is
therefore nondegenerate as well. On the polynomial
$Z=P^3-b(X)b(Y)$ after canceling the common factor form

$$
H_{ij}=(\ell\otimes\ell)(X^iY^j Z),\qquad 0\le i,j<257 .
$$

Extending either index to 257 by the monic relation for $f$,
the program checks $H_{i+1,j}=H_{i,j+1}$ for every $0\le i,j\lt257$.
By nondegeneracy this is exactly (1).

### Computing the pairing without constructing the large cube

In either variable the degree of $Z$ is at most 768. Write
$A(t)=(t^{257}f(1/t))^{-1}\bmod t^{769}$. The coefficient of
$X^{-1}$ in $X^j h(X)/f(X)$ at infinity equals $\ell(X^j h)$.
Equivalently one takes coefficient $256-j$ of $h(X)A(1/X)$.
Evaluate on all 1024th roots of unity, also retaining $h(0)$.
The finite transform gives exponents modulo 1024. In the range
from $-768$ through 768 the only wrap into the desired interval
$0,\ldots,256$ is $-768$ into 256. Subtract $h(0)A_{768}$ there.

The worker applies this operation along both variables, cubing the
values pointwise. It handles $b$ by the same one-variable calculation
and an outer product. The first prime of every packet compares the
transform with ordinary monic division and repeated multiplication
by $X$. Changing a coefficient of either single-variable or
two-variable input is required to fail in the negative controls.
The [small-prime check](../pivot/theta/check195.py) independently
performs a direct polynomial cube at smaller primes.

For a comparison on the actual 61-bit moduli, the [direct check](../pivot/theta/direct196.py)
uses PARI matrix inverses and the inverse Krylov basis of D195.
It cubes by an ordinary univariate FLINT polynomial multiplication
with stride 770, then reduces by the matrices of monomial remainders.
This avoids the finite transform and coefficient pairing of the
worker. All [12 checks](../pivot/results/theta_d196/direct.json)
passed at the first, middle and last primes on the list. This is an
independent sample. The full coverage comes from the worker.

## 5. Coverage and reproduction

The [release manifest](../pivot/results/theta_d196/release.json)
binds the input, prime list, bound, worker and [controller](../pivot/theta/run196.py).
The controller verifies the exit status and every printed prime in a
batch of 64 before atomically publishing its receipt. On restart it
checks these records against the manifest and skips only verified
batches. Each of the 815 groups occurred exactly once in the
[two Chatelet runs](../pivot/results/theta_d196/run.log). The first
two packets also passed independently on macOS with identical
receipts. The [audit](../pivot/results/theta_d196/audit.json)
checks the input, witness and prime list separately. A receipt is a
record of a computation. Reproducing the proof requires running the
worker with assertions enabled.

See the [reproduction instructions](../pivot/theta/README.md#d195-through-d198).
The [local consequences](local-d197.md) and [root labels](labels-d198.md)
use this group test.
