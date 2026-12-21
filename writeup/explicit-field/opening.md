# A degree-514 polynomial with nonsolvable splitting field ramified only at 2

## Abstract

We give an explicit monic irreducible polynomial of degree 514 over
$\mathbf Z$ whose splitting field $L$ is ramified at precisely one
finite prime, namely 2. Its Galois group is
$\mathrm{SL}_2(\mathbf F_{256})^2\rtimes C_8$, and its root
discriminant is $2^{1518251/262144}$. The degree 514 is minimal
among all polynomials over $\mathbf Q$ with splitting field $L$.
Two factorizations above 31 suffice to prove nonsolvability and
minimality. A discriminant and a first subresultant exclude inertia
at every odd prime. To determine the full group we combine a cubic
identity on pairs of roots with a single noncube modulo 31.
We explain how Dembélé's Hilbert modular forms led us to search
on a Jacobian of genus 64, and how we recovered the equation
from low-degree moments of functions on its 2-torsion.

## 1. Introduction

[Benedict Gross](https://doi.org/10.1155/S1073792898000531)
asked whether, for each prime $p$, there exists a finite
nonsolvable Galois extension of $\mathbf Q$ unramified at all finite
primes different from $p$. [Lassina Dembélé](https://arxiv.org/pdf/0811.4379#page=2)
settled the case $p=2$. He credits Gross with the suggestion to
keep the representations two-dimensional and enlarge the base field.
Over $F=\mathbf Q(\zeta_{32})^+$ he found two systems of Hecke
eigenvalues modulo 2. Each gives an extension of $F$ with group
$\mathrm{SL}_2(\mathbf F_{256})$. Their compositum is Galois over
$\mathbf Q$ and answers Gross's question.

Can one give a polynomial whose coefficients alone allow one to
verify the required properties? For $p=5$,
[Dembélé, Greenberg and Voight](https://arxiv.org/pdf/0906.4374#page=2)
constructed an extension by Hilbert modular forms, and
[David Roberts](https://static1.squarespace.com/static/577da80de3df288b496f8cf7/t/578021f52994ca7ad2dac6d5/1468015094483/RobertsNonsolvable5.pdf#page=1)
gave an explicit polynomial of degree 25. We give an equation for
$p=2$.

**Theorem A.** Let $H$ be the [polynomial supplied with this article](../../dembele/pivot/results/theta_d193/polynomial514.json).
It is monic and irreducible of degree 514 over $\mathbf Q$. Its
splitting field $L$ is nonsolvable and is ramified at exactly one
finite prime, 2. Every polynomial in $\mathbf Q[X]$ with splitting
field $L$ has degree at least 514.

**Theorem B.** Write $M=\mathbf Q(\theta)$ for a root $\theta$ of
$H$ and $S=\mathrm{SL}_2(\mathbf F_{256})$. Then
$$
 \begin{aligned}
   \operatorname{Gal}(L/\mathbf Q)&\simeq (S\times S)\rtimes C_8,\\
   \operatorname{rd}(L)&=2^{1518251/262144}=55.394388728\ldots,\\
   (r_1(M),r_2(M))&=(2,256),\qquad
   |\operatorname{disc}(M)|=2^{2913}.
 \end{aligned}
$$
A generator of $C_8$ interchanges the two factors and its square
acts on both by raising matrix entries to the fourth power.

Theorem A gives an explicit example for Gross's conjecture at 2.
The group in Theorem B agrees with that of Dembélé's extension.
[Jean-Pierre Serre](https://arxiv.org/pdf/0811.4379#page=8) bounded
the latter's root discriminant by studying the conductors of
quadratic characters over a local field. For our extension the
upper bound is attained. Whether the two extensions coincide
remains open.

**How the degree arose.** Dembélé's [Theorem 2](https://arxiv.org/pdf/0811.4379#page=3)
supplies a field smaller than $F$ over which each of the two
extensions is Galois, namely $K=\mathbf Q(\sqrt2)$. Over $K$ one
can hope to see a single projective line of size $256+1$. Passing
to $\mathbf Q$ brings in the other line, giving $2\cdot257$ roots.
The proof of minimality below recovers the need for both blocks
from a single rational prime.

The calculation of [van Bommel, Costa, Elkies, Keller, Schiavone
and Voight](https://arxiv.org/pdf/2411.07857#page=25) provides
a particularly close precedent. In their Remark 4.3.13, Nicolas
Mascot's computation replaces 255 nonzero torsion points by 17
sums over scalar orbits. We needed to pass from 65,535 points to
257 sums. Two difficulties intervened. Frobenius alone did not
tell us which points belonged together, and even after grouping
them we could not afford the precision suggested by the largest
coefficients. Section 6 explains the use of the Weil pairing to
address the first difficulty and of quadratic functions to address
the second.

The reader interested only in Gross's question can go directly
from Section 2 to the verification guide in Section 7. The proof
starts with integers and makes no assumption about a modular
interpretation of the curve or a Galois action on the computed
points. The key to checking ramification is to control root
multiplicities simultaneously at all odd primes, without factoring
the discriminant.

## 2. Proof of Theorem A

### 2.1. A norm from a quadratic field

Put $K=\mathbf Q(\pi)$ with $\pi=\sqrt 2$ and let $\iota$ be its
nonidentity automorphism. The [second coefficient file](../../dembele/pivot/results/theta_d191/polynomial257.json)
gives a monic $P\in K[X]$ of degree 257. Set
$$
 \begin{aligned}
 s&=2^{31}3^{24}(7\cdot701\cdot2459\cdot14423\cdot1783867\cdot5620469)^4,\\
 f(X)&=s^{257}P(X/s)=A(X)+\pi B(X).
 \end{aligned}
$$
The coefficient checks give $A,B\in\mathbf Z[X]$ of degrees 257
and 256 respectively, with $A$ monic, and
$$
                    H=ff^\iota=A^2-2B^2.
$$
The two primes above 31 give the following squarefree reductions.

| Image of $\pi$ in $\mathbf F_{31}$ | Degrees of the irreducible factors of $f$ |
|---:|:---|
| 23 | 257 |
| 8 | 1, 1, 255 |

The [short verification](check31.py) checks these assertions
directly. In particular $f$ is irreducible over $K$. The two monic
irreducibles $f,f^\iota$ are distinct and exchanged by $\iota$.
It follows that $H$ is irreducible over $\mathbf Q$. For a root
$\theta$ of $f$ the degrees of $\mathbf Q(\theta)$ and $K(\theta)$
over $\mathbf Q$ are both 514, so $K\subseteq M\subseteq L$.

### 2.2. What the prime 31 tells us

Let $E$ be the splitting field of $f$ over $K$. Its group $G$ is
transitive on 257 letters. The second row of the table supplies an
element of order 255.

If $G$ were solvable, a minimal nontrivial normal subgroup would
be elementary abelian. Its orbits form a block system. Primality
of the degree and faithfulness therefore make it transitive.
An abelian transitive permutation group acts regularly, so this
subgroup would be cyclic of order 257. Its normalizer in the
symmetric group has order $257\cdot256$, which is prime to 17.
This contradicts $17\mid255$. Restriction from
$\operatorname{Gal}(L/K)$ onto $G$ proves the nonsolvability in
Theorem A.

The table also explains the degree of $H$. The two reductions have
no common irreducible factor, so $H$ is squarefree modulo 31. At
a prime of $L$ above $(31,\pi-23)$, Frobenius acts as a 257-cycle
on the roots of $f$ and with order 255 on those of $f^\iota$.
Its 255th power is a 257-cycle supported on the first block.
Conjugating by a lift of $\iota$ gives a 257-cycle supported on the
other block. These two permutations generate a subgroup
$C_{257}\times C_{257}$.

Any polynomial over $\mathbf Q$ with splitting field $L$ gives a
faithful action of this subgroup on its distinct roots. An orbit
has size $1$, $257$ or $257^2$. On a set of size less than 514
there can be at most one nontrivial orbit, of size 257. Its
stabilizer has order 257 and fixes the entire orbit by commutativity,
contrary to faithfulness. This proves minimality, even allowing
reducible polynomials.

### 2.3. One check for all odd primes

Let $D=\operatorname{disc}(f)$ and let $J$ be the first principal
subresultant coefficient of $f$ and $f'$. We use the following
[exact determinant calculation](../../dembele/certificates/field-d193.md#2-exact-certificate-for-the-two-determinants).

**Computational lemma.** We have $D\in K^{\times 2}$ and
$$
   \gcd\bigl(|N_{K/\mathbf Q}D|,|N_{K/\mathbf Q}J|\bigr)=2^{44847}.
$$

Fix a prime $\mathfrak p$ of $K$ of odd residue characteristic.
If $D$ vanishes modulo $\mathfrak p$, then $J$ is a unit there.
The common divisor of the reductions of $f$ and $f'$ has degree
at most one. Indeed a common divisor $d$ of degree at least two
would give a nonzero relation with multipliers $f'/d,-f/d$ among
the rows of the matrix for $J$. These multipliers satisfy the
degree bounds even if the degree of $f'$ drops in characteristic
257. Thus in every case the reduction of $f$ has at most one
double root and all its other roots are simple.

The roots are integral. Inertia at $\mathfrak p$ can only permute
roots with the same reduction, so its only possible nonidentity
element is a transposition. Since $D$ is a square in $K$, $G$ lies
in the alternating group. This excludes the transposition.

Consequently $E$ and its conjugate are unramified at every odd
prime of $K$, as is their compositum $L$. The discriminant of $K$
is 8, so the inclusion $K\subseteq L$ proves that 2 ramifies and
no other finite prime does. This proves Theorem A.

### 2.4. Verification of the computational lemma

Put $n=257$ and $g=f'$. For $j=0,1$ form the coefficient
matrix whose rows are first $X^i f$ for $i=n-2-j,\ldots,0$, then
$X^i g$ for $i=n-1-j,\ldots,0$. Its columns run from $X^{2n-2-j}$
down to $X^j$. For $j=0$ the determinant is the resultant $D$
since $f$ is monic and $n(n-1)/2$ is even. For $j=1$ it defines $J$.

Give $a+b\pi$ the submultiplicative weight $|a|+2|b|$.
The coefficient of $X^{n-i}$ in $f$ has weight at most $2^{407i}$
by the [coefficient check](check31.py). Differentiation introduces
a factor at most 257. In each nonzero determinant term the sum of
the indices $i$ is the sum of the row degrees less the sum of the
column degrees, namely $n(n-1)-j(j+1)$. There are at most $513!$
terms. Since $257\cdot513<2^{18}$, each integer coordinate of
either determinant has absolute value strictly less than
$$
              2^{407\cdot257\cdot256+18\cdot513}=2^{26\,786\,578}.
$$

At each odd split prime $q$ used in the computation, evaluate the
determinants for both images of $\pi$. These two residues recover
both coordinates modulo $q$ by addition and subtraction. Use
centered Chinese remaindering once the product of the primes is
greater than twice the bound. The [reconstruction](../../dembele/pivot/results/theta_d193/discriminant.json)
uses 448,512 primes. Its modulus has 26,910,721 bits.
An [independent verification](../../dembele/pivot/results/theta_d193/independent.json)
checks the same coordinates at a disjoint set of 454,656 split
primes with product exceeding $2^{26\,824\,704}$.

For $D=a+b\pi$ the exact integer tests produce $u,v\in\mathbf Z$
with $u^2+2v^2=a$ and $2uv=b$. Taking the gcd of the absolute
norms gives $2^{44847}$, with individual 2-adic valuations 45184
and 44847. The [verification code](../../dembele/pivot/theta/README.md#d193-and-d194)
performs the square and gcd tests on the reconstructed integers.
