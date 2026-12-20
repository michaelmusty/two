# Geometric simplicity and total reality for the explicit quotient

20 December 2026. D214. Proof draft. Let $B=J_Y/\pi^*J_C$,
$F=\mathbf Q(\zeta_{32})^+$ and $R=\operatorname{End}^0_{\overline{\mathbf Q}}B$.

**Theorem under the cited inputs.** The 48-dimensional $B$ is
geometrically simple. The algebra $R$ is a totally real number field
of degree dividing 48 and all geometric endomorphisms are defined
over $F$.

We use the good reductions in [D181](good-reduction-proof-d181.md),
the [two Cartier polynomials](cartier-d213.md), the class number
input of [D203](descent-d203.md#1-the-class-number-and-the-unit-test)
and the indicated general theorems. There is no modularity, real
multiplication or Hecke polynomial assumption. The **degree**
of $R$ is unknown. For the application of [D209](prym-d209.md)
we still need it to be 48. Global field identification also
needs the intersection with the torsion field in that approach.

## 1. No collisions under powering at 31

Let $P$ be the characteristic polynomial of Frobenius at 31
on $V_3 B$. We only know its reduction here. Fix a place above
31 in a splitting field. By D213, its unit roots are distinct
modulo 31 and split into two unramified Frobenius cycles of
lengths 16 and 32 by Hensel lifting. The remaining roots are
31 divided by these roots.

Suppose two distinct roots have quotient of order $j$. Adjoining
the roots successively shows $\varphi(j)\le96\cdot95$. Each
prime power $q^a\mid j$ is at most $2\varphi(q^a)\le18240$,
so $j$ divides $N=\operatorname{lcm}(1,\ldots,18240)$. It
suffices to test collisions of unit roots. The two valuations
stay different, and a collision for the nonunits gives one for
the units. All unit reductions belong to $\mathbf F_{31^{32}}$.
The $N$-th power and the $n$-th power have the same kernel there
on nonzero elements, for
$$
           n=\gcd(N,31^{32}-1)=109555559541242880 .
$$
In $\mathbf F_{31}[X]/h_{31}$ set $y=X^n$. The coordinate
matrix of $1,y,\ldots,y^{47}$ has rank 48 by the
[calculation](../pivot/theta/endo214.py) and
[record](../pivot/results/theta_d214/field.json). Thus the 48
values of $y$ are distinct, excluding a collision even after
reduction. In particular every positive power of Frobenius on
$V_3 B$ has 96 distinct eigenvalues.

## 2. Simplicity and descent

All geometric endomorphisms are defined over some one finite
extension since a basis suffices. They therefore commute on
$V_3 B$ with a common power of Frobenius at 31. By section 1
its centralizer is commutative, so $R$ is commutative by
faithfulness. By complete reducibility $B$ over the algebraic
closure is isogenous to a product of pairwise nonisogenous simple
varieties, each with multiplicity one.

Over a finite extension realizing this product, each positive
dimensional factor has good reduction above 31 by the good
reduction criterion. Its reduction over $\mathbf F_{31^d}$,
where $d$ is the residue degree, contributes a rational polynomial
dividing the characteristic polynomial of the $d$-th power of
Frobenius, by the isogeny and good reduction. The roots pair by
$\lambda\mapsto31^d/\lambda$ by polarization, so exactly its
dimension in roots are units. These must form a union of cycles
of sizes 16 and 32. Indeed the $d$-th power map is an equivariant
bijection on the unit roots onto their powers by section 1.
Here the cycles use **coefficient** Galois over $\mathbf Q_{31}$,
even for a variety defined only over the larger residue field.
They are disjoint between factors. See also
[Milne, Abelian Varieties, sections 9, 12–14 and 23](https://www.jmilne.org/math/CourseNotes/AV110.pdf#page=51)
for the general facts about isogenies, Frobenius and reduction.

Consequently the only possible nontrivial decomposition is
$16+32$. Its two primitive idempotents would be fixed by
$G_{\mathbf Q}$ since they have different ranks. The corresponding
isogeny factors would already be defined over $\mathbf Q$, by
taking images after clearing denominators. Now use **first**
Frobenius at 97. By D213 its unit roots are eight cycles of
length six, forcing both dimensions to be multiples of six.
This contradiction proves geometric simplicity. We have no
need to separate powers at 97.

It follows that $R$ is a field. Apply
[D210, section 2](geometric-d210.md#2-descent-of-any-stable-field)
to $R$ itself. To recall the inputs, the Galois image on $R$ has
order dividing $[R:\mathbf Q]\mid96$ by Betti homology and the
fixed field theorem, so is solvable. It is unramified away from
two and infinity. Both rational primes split in $F$ and have
nonzero trace on $B$ already modulo the respective prime by
D213. Thus Frobenius fixes $R$ at every place above each prime,
since a nonidentity field automorphism permutes the embedding
spaces without a fixed point and gives trace zero. D210's
splitting lemma kills the action of $G_F$. This descends integral
endomorphisms too by torsion-freeness.

Write $r=[R:\mathbf Q]$. At a real embedding of $F$, Betti complex
conjugation commutes with $R$ and anticommutes with the complex
structure on real homology. Its two rational eigenspaces thus
each have dimension 48 and are $R$-spaces. Hence $r\mid48$.
Put $m=48/r$.

## 3. A determinant restriction in any degree

Fix a polarization over $\mathbf Q$ and denote its Rosati
involution on $R$ by $*$. By
[positivity of Rosati](https://www.jmilne.org/math/CourseNotes/AV110.pdf#page=55)
this field is totally real with $*=1$ or CM with $*$ complex
conjugation. Indeed on $R\otimes\mathbf R$ positivity of
$\operatorname{Tr}(xx^*)$ excludes exchanging two factors
(test an idempotent) and forces conjugation on each complex
factor (test $\sqrt{-1}$). If one real embedding exists then
$*=1$ by its injectivity. Otherwise $*$ has totally real fixed
field of index two.

Split $V_3 B$ by embeddings $i$ of $R$, over a sufficiently large
finite coefficient field. The $i$ block $V_i$ has dimension $2m$.
At each real embedding, complex conjugation on homology acts
linearly after scalar extension and exchanges the two Hodge
summands inside each $R$-block. So each block has $m$ dimensions
of each Hodge type, at every pair of embeddings by algebraic
de Rham comparison. Write $\epsilon_3$ for the cyclotomic
character of weight one. Then
$$
                    \theta_i=\det V_i\,\epsilon_3^{-m}
$$
has finite 2-power order. Here are the details needed from
[D209, sections 2–3](prym-d209.md#3-eliminating-determinant-twists).
The character is even by the Betti calculation. It is unramified
at odd primes other than 3 by good reduction. At 3 it is
crystalline with every labelled weight zero, hence unramified,
using the unramified local base and
[Brinon and Conrad, Proposition 8.3.5](https://math.uchicago.edu/~drinfeld/p-adic_periods/Brinon%2BBrian_Conrad.pdf#page=120)
as in D209. At the unique dyadic prime local units are pro-2
and have finite 2-power image in the 3-adic coefficient units.
Raising to that exponent leaves an everywhere unramified abelian
character, trivial by class number one. This uses neither
irreducibility of the blocks nor the final untwisting in D209.

At a fixed prime of $F$ over 31 the block characteristic
polynomials are the images under $i$ of a single polynomial
in $R[X]$. For each power $j=1,\ldots,2m$ of Frobenius,
compose with the specialization of any $e\in R$. Its rational
Tate trace is rational and independent of the coefficient prime
different from 31, by the endomorphism characteristic polynomial
theorem after clearing denominators. These values give a rational
linear functional of $e$. The trace pairing recovers an element
of $R$ whose embedding values are exactly the block power sums.
Newton identities give the polynomial.

Therefore the normalized block determinants come from one root
of unity in $R$. Its order divides $b=2^{1+v_2(r)}$ since
$\varphi(2^a)\mid r$ for a primitive $2^a$-th root. Transport
the block polynomials to $\overline{\mathbf Q}_{31}$ and label
each of the 96 distinct roots by its embedding $i$. This labelling
is equivariant for local Galois. The determinant on each block
has valuation $m$ and all root valuations are zero or one. Each
label thus occurs on exactly $m$ unit roots. Let $A_i$ be their
product. The polarization pairs the $i$ block with the
$i\circ *$ block and pairs reciprocal roots with product 31.
Hence
$$
           \det(\Phi\mid V_i)=31^m A_i/A_{i\circ *},
           \qquad (A_i/A_{i\circ *})^b=1 .                 \tag{1}
$$
In this display the algebraic values are viewed at the chosen
place over 31.

## 4. Ruling out CM

If $*$ is nontrivial it acts freely on the labels, commuting with
local Galois. Every label is seen on the unit roots, so the labels
are unramified and form either one orbit or two. In the first case
$r\mid16$. In the second case the lengths are $16/m=r/3$ and
$32/m=2r/3$ since each label occurs $m$ times. These lengths are
unequal. Thus $*$ must preserve each orbit and act by a half-turn
on each. The eight possible even $r\mid48$ are covered below.

For a cycle of length $d=16,32$, let $x$ be one reduced root,
and $s$ the length of its label orbit. The product of reduced
roots in this cycle with the same label as $x$ is $x^e$ with
$e=(31^d-1)/(31^s-1)$. The opposite label is shifted by $s/2$.
Write
$$
                  z_d=x^{e(31^{s/2}-1)b}.
$$
These are the contributions to the inverse of the ratio in (1)
raised to the indicated power. If there is one label orbit,
$z_{16}$ and $z_{32}^{-1}$ must be conjugate for some alignment.
For two orbits both $z_d$ must equal one. The following checks
take place in the two residue fields defined by $h_{31}$.

| $r$ | $b$ | Label periods on the two cycles | Obstruction |
|---:|---:|:---|:---|
| 2 | 4 | 2, 2 | unequal minimal polynomials of degrees 1 and 2 |
| 4 | 8 | 4, 4 | distinct quartics |
| 6 | 4 | 2, 4 | $z_{32}$ has degree 4 |
| 8 | 16 | 8, 8 | distinct octics |
| 12 | 8 | 4, 8 | $z_{32}$ has degree 8 |
| 16 | 32 | 16, 16 | distinct degree-16 polynomials |
| 24 | 16 | 8, 16 | $z_{32}$ has degree 16 |
| 48 | 32 | 16, 32 | $z_{32}$ has degree 32 |

The [record](../pivot/results/theta_d214/field.json) gives the
minimal polynomials of $z_{16}$ and either $z_{32}^{-1}$ for a
single orbit or $z_{32}$ for two. The
[second check](../pivot/theta/test_214.py) uses one field of
degree 32, forms the products directly and tries every relative
phase. It separately verifies section 1 by powering all 48
conjugates with a product of prime powers. Every CM case fails
(1). This proves total reality.

The obstruction does **not** exclude any of the listed degrees
for a totally real field. [D215](lift-d215.md) gives a concrete
lifting criterion for the maximal degree.
