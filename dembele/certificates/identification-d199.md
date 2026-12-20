# What is still needed to identify Dembélé's field

20 December 2026. D199. This comparison uses the
[full group proof](group-d196.md), the [local calculation](local-d197.md),
the published description of Dembélé's field and, for the survey
comparisons, the recorded Hecke data. Equality of the fields is open.

Write $S=\mathrm{SL}_2(256)$, $F=\mathbf Q(\zeta_{32})^+$, $L$ for
the splitting field of the explicit polynomial and $D$ for Dembélé's
field, inside a common algebraic closure. Both fields are Galois over
$\mathbf Q$ with kernel $S^2$ over $F$ and cyclic quotient of order
eight. A generator of the quotient swaps the two simple factors on
each side. See [Dembélé, Theorem 2 and Corollary 3](https://arxiv.org/pdf/0811.4379#page=3)
and [D193, section 4](field-d193.md#consequences-over-q).

## 1. A local inclusion at 2

Fix a dyadic prime in the algebraic closure. Use the unramified cubic
extension $M$ of the completion of $F$ and the order-three group $C$
as in [D197](local-d197.md#2-the-full-local-character-space-in-the-projective-case).
By [Dembélé, Proposition 4](https://arxiv.org/pdf/0811.4379#page=5)
the two modular representations are ordinary there with unramified
diagonal characters of order three. Over $M$ their compositum is
multiquadratic. Its quadratic characters form a subspace of
$Y^-=\ker(1+c+c^2)$ in $M^\times/M^{\times2}$, for a generator
$c$ of $C$, by [Serre's supplement](https://arxiv.org/pdf/0811.4379#page=7).
D197 shows that the character space for $L$ equals all of $Y^-$.
Thus **the completion of $D$ is contained in that of $L$**. This
uses the full character space, and is stronger than a discriminant
inequality. It does not assert equality of the two completions.

### A test for equality at 2

In fact the possible subspaces form a single chain. Write $Y_i$
for the classes in $Y^-$ of conductor at most $16-2i$, for
$0\le i\le8$. This is [Serre's filtration](https://arxiv.org/pdf/0811.4379#page=7).
Each step has dimension one over $\mathbf F_4$, with scalar action
given by $C$. By [the depth calculation](local-d197.md#2-the-full-local-character-space-in-the-projective-case),
the operator $N=\tau-1$ sends every element of $Y_i\setminus Y_{i+1}$
to $Y_{i+1}\setminus Y_{i+2}$ for $i<7$. It kills $Y_7$ since it
is nilpotent and $Y_7$ is a line. The operator is $\mathbf F_4$-linear
because $\tau$ commutes with $C$.

Write $X_D$ for the character space of the dyadic completion of $D$
over $M$. Normality over $\mathbf Q_2$ gives stability under $\tau$
and $C$. For nonzero $X_D$ choose the largest $i$ with
$X_D\subseteq Y_i$ and take $x\in X_D\setminus Y_{i+1}$.
The vectors $x,Nx,\ldots,N^{7-i}x$ span $Y_i$. Consequently
$X_D=Y_{8-m}$ with $m=\dim_{\mathbf F_4}X_D$, including $m=0$.
The conductor-discriminant formula now gives
$$
 \log_2\operatorname{rd}(D)
 =\frac{31}{8}+\frac{\sum_{j=1}^m 6j\,4^{j-1}}{8\cdot4^m}
 =\frac{31}{8}+\frac m4-\frac{1-4^{-m}}{12}.
$$
Thus either the completions agree or
$\operatorname{rd}(D)\le 2^{363179/65536}=46.581066\ldots$.
**A single character of conductor 16 over $M$ proves local equality.**
Equivalently, the modular inertia must act nontrivially at upper
break 15 over the dyadic completion of $F$. The base change to $M$
is unramified. This gives a concrete target for a calculation with
either modular representation. The Hecke eigenvalue at 2 determines
the unramified characters and does not by itself supply this test.

### What one simple factor would see

Let $X_0$ be the character space from just one modular factor. Then
$X_D=X_0+\tau X_0$, and $X_0$ is stable under $\tau^2$ by
[Dembélé, Theorem 2](https://arxiv.org/pdf/0811.4379#page=3).
When $m>0$, both spaces $X_0$ and $\tau X_0$ have maximum conductor
$2m$. We claim the jumps for $X_0$ are exactly
$$
                 2m,\ 2m-4,\ 2m-8,\ \ldots\quad\text{while positive}.
$$

Indeed the Galois group dual to $X_0$ is a nonzero subgroup of
translations of the affine line over $\mathbf F_{256}$. It is an
$\mathbf F_4$-space by the cubic scalar action. A lift of $\tau^2$
normalizes this translation subgroup and fixes its unique common
fixed point. The action of the lift on translations is
$z\mapsto a z^{4^j}$ for some $a\ne0$ and $j$ odd. This uses the
order-four field action on the Hecke constituent in
[Dembélé, proof of Theorem 2](https://arxiv.org/pdf/0811.4379#page=4)
and the [description of the normalizer](labels-d198.md#2-the-full-stabilizer-of-the-colors).
The lift acts with fourth power trivial on the subgroup since its
fourth power is a translation. Its fixed space has dimension at most
one over $\mathbf F_4$, by taking the ratio of two nonzero solutions.
It therefore acts by one unipotent Jordan block. The same holds on
the dual, since the inverse transpose has the same block sizes
(identify binary and $\mathbf F_4$ duals by the field trace).
On $X_0$ the nilpotent part is $\tau^2-1=N^2$. Each nonzero step
decreases conductor by four. A vector of highest conductor generates
the block, giving the stated jumps. For $m=8$ they are $16,12,8,4$,
as in the explicit field. The [small checks](../pivot/theta/test_199.py)
verify the numerical bounds and semilinear maps.

## 2. Two global alternatives

The intersection $D\cap L$ contains $F$ and is Galois over $\mathbf Q$.
Its fixing subgroup inside $S^2=\operatorname{Gal}(L/F)$ is normal
and stable under swapping the simple factors. A normal subgroup with
nontrivial projection to one factor contains that factor, by taking
commutators with elements in that factor and using simplicity and
trivial center. Hence the subgroup is trivial or all of $S^2$.
As the two degrees agree, the possibilities are

1. $D=L$.
2. $D\cap L=F$ and $\operatorname{Gal}(LD/F)=S^4$.

In case 2, $LD/L$ is an **everywhere-unramified Galois extension
with group $S^2$**. The dyadic primes split completely by section 1.
Both absolute fields are unramified at all odd primes and $L$ is
totally complex. The same reasoning for any simple quotient gives
an unramified Galois extension of $L$ with group $S$.

The [computed trace comparisons](labels-d198.md#4-comparison) give
additional splitting conditions in case 2. At each of the 22 rational
primes, the residue degree of $L$ is the degree in $F$ times the least
common multiple of the two Frobenius orders over $F$. The corresponding
orders for $D$ follow from the Hecke trace polynomials for nonzero
trace. A zero trace at 7 gives order dividing two. Thus the residue
degree in $D$ divides the degree in $L$ at each prime in the sample.
As unramified local extensions are unique by degree, every prime of
$L$ over the sample splits completely in $LD/L$ as well.
The [degree table](../pivot/results/theta_d199/comparison.json)
records this calculation. Ruling out such an extension would prove
identification. Its existence is not contradicted by simplicity alone.

## 3. How restrictive are the trace matches?

Consider rational primes splitting completely in $F$, equivalently
$p\equiv\pm1\bmod32$. At a prime of $F$ over $p$, compare the two
**ordered** binary minimal polynomials of the traces, pairing the
degree-257 factor with b and its conjugate with a. The comparison
is unchanged on replacing the prime of $F$. The two pairs are
simultaneously interchanged or simultaneously preserved, up to
automorphisms of the coefficient field. Indeed an automorphism of
$S$ permutes its Sylow 2-subgroups, the 257 translation subgroups,
and hence normalizes the natural action. The [normalizer calculation](labels-d198.md#2-the-full-stabilizer-of-the-colors)
shows that only field automorphisms can change the traces.

If $D=L$, the orders 255 and 257 at 31 force the specified pairing,
so both polynomials agree at every such prime. If $D\ne L$,
[Chebotarev's theorem](https://jmilne.org/math/CourseNotes/ANT.pdf#page=149)
gives the relative density of agreement among split primes by
counting in $S^4$. The four factors are independent under uniform
counting. For a binary irreducible polynomial $h$, let $m_h$ count
the matrices in $S$ whose trace has minimal polynomial $h$.
The density is
$$
 \left(\frac{\sum_h m_h^2}{|S|^2}\right)^2
 = \frac{16726672329099769}{18445618199572250625}
 = 0.0009068100699\ldots .
$$

For the [finite count](../pivot/theta/compare199.py), a matrix with
diagonal entries $a,t+a$ and trace $t$ must have off-diagonal entries
with product $1+a(t+a)$. There are $2q-1$ such pairs if the product
vanishes and $q-1$ otherwise, with $q=256$. Group these counts by
the binary minimal polynomial of $t$. The multiplicities are

| $m_h$ | Number of polynomials |
| ---: | ---: |
| 65,536 | 1 |
| 65,792 | 1 |
| 131,584 | 1 |
| 263,168 | 3 |
| 522,240 | 16 |
| 526,336 | 14 |

The 19 split primes of the survey all agree. The density is an
asymptotic theorem conditional on distinct fields. It gives no
probability that the fields differ, no independence between observed
small primes and no effective cutoff proving equality.

## 4. A finite flat model over the integers of F

Take one simple quotient over $F$ and its natural
representation $\rho$ on $k^2$ for $k=\mathbf F_{256}$. This is
unramified away from 2 and absolutely irreducible. Absolute
irreducibility follows from the two opposite unipotent subgroups,
which have distinct fixed lines. At each real place complex
conjugation is a nonidentity unipotent by [D197](local-d197.md#1-exactly-two-real-roots).
We show that the representation, including its $k$-action, is the
generic fiber of a finite flat group scheme killed by 2 over
$\mathcal O_F$.

### Construction after the unramified cubic extension

By [D193](field-d193.md#additional-consequences-in-the-projective-case)
the restriction to the dyadic decomposition group preserves a line
and has diagonal characters unramified of order three. Over $M$
both characters are trivial. Identify the binary subspace on the
line with $\mu_2^8$ and the quotient with the constant group
$(\mathbf Z/2)^8$. The extension class is an eight-by-eight matrix
of quadratic characters of $M$. Each factors through $L_2/M$ and
so belongs to $Y^-$ under [Kummer theory](https://stacks.math.columbia.edu/tag/03PK).
Every class has even valuation by the cubic action and admits a
representative $u_{ij}\in\mathcal O_M^\times$.

For each binary column $x$ of length eight take the component
$$
       t_i^2 = \prod_j u_{ij}^{x_j} \quad(1\le i\le8).
$$
Use the disjoint union over all $x$. It is finite free of rank
$2^{16}$ over $\mathcal O_M$. For the sum of $(x,t)$ and $(y,s)$
use binary addition in the first coordinate and
$$
            t_i s_i\prod_j u_{ij}^{-x_j y_j}
$$
in the second. This gives a commutative group killed by 2. To see
the group law and the generic action, choose square roots of every
$u_{ij}$ over an algebraic closure. Dividing $t_i$ by the product
of the chosen roots indexed by $x$ identifies the geometric group
with the direct sum of two binary spaces. Galois acts through exactly
the chosen matrix of characters. The defining identities then
hold integrally by flatness.

### Descending the group and its scalars

A generic isomorphism of two such models preserving the distinguished
subgroup extends uniquely. On each component it maps into a single
component, and on the distinguished subgroup it is a binary matrix
on $\mu_2^8$. Thus the pullback of each target coordinate is a
monomial in the $t_i$ with binary exponents times a constant. Indeed
after dividing by that monomial the function is invariant under
translation by $\mu_2^8$, which acts simply transitively on geometric
points of that component. The constant is defined over $M$ and its
square is a quotient of units, so it is a unit. This proves extension,
and the same argument applies to the inverse. Uniqueness follows
from flatness.

Apply this to the descent maps for the unramified cubic extension
and to every nonzero scalar of $k$. The maps preserve the specified
line. The zero map extends directly. All relations hold by equality
on the generic fiber. By [faithfully flat descent for affine schemes](https://stacks.math.columbia.edu/tag/0245)
the result is a finite flat group scheme with $k$-action over the
dyadic integers of $F$.

### Gluing at the remaining places

Away from 2 the unramified representation gives a finite étale
model. Inside the completed coordinate algebra at 2 intersect its
$\mathcal O_F[1/2]$-module of functions with the dyadic lattice just
constructed. This gives a full $\mathcal O_F$-lattice. To check this,
start with any lattice with the prescribed localization away from 2.
The intersection lies between two powers of 2 times that lattice by
commensurability at the sole dyadic place. Inverting 2 recovers the
first model. Completing at 2 recovers the second by density of
$\mathcal O_F[1/2]$ in the completion of $F$. The Hopf algebra maps
and scalar action preserve these lattices locally everywhere, hence
globally. This proves the assertion.

This finite flat realization gives a local condition expected in
weight two. It supplies neither a modularity theorem nor an
identification with the torsion of the geometric model.

## 5. A sufficient additional input

One route is to prove that the two-dimensional representation of
$\operatorname{Gal}(\overline F/F)$ from one of the simple factors
is the reduction of a parallel-weight-two cuspidal Hilbert eigenform
of level one over $F$. [Dembélé's computation](https://arxiv.org/pdf/0811.4379#page=3)
then gives the two candidates up to coefficient automorphism and
the order at 31 distinguishes them. The conjugate factor follows
by normality. Establishing that modularity assertion, or excluding
case 2 by another argument, remains the global step.
