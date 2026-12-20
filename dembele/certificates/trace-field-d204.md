# Descent from a small trace field

20 December 2026. D204. Keep the explicit splitting field $L$, the
modular field $D$, $F=\mathbf Q(\zeta_{32})^+$, $K=\mathbf Q(\sqrt2)$,
and the fixed simple representation $\bar r_L$ of
[D201](modularity-d201.md). Put $\Gamma=\operatorname{Gal}(F/\mathbf Q)$.
This note gives an alternative to proving a congruence specifically
at 89. It does **not** bound the trace field of the polynomial's
lifts.

## 1. A test on sums at split rational primes

Take a lift and compatible system as in D201 sections 1 and 3.
The existence argument there uses the December 2026 version of
[Emerton, Gee, Pan and Zhu](https://arxiv.org/pdf/2606.25485v2#page=8).
Write $a_{\mathfrak l}$ for the arithmetic Frobenius traces in the
cyclotomic-positive convention. Form the two number fields
$$
 E=\mathbf Q(a_{\mathfrak l}:\mathfrak l\text{ finite}),\qquad
 B=\mathbf Q\left(\sum_{\mathfrak l\mid l}a_{\mathfrak l}:
                   l\equiv 1,-1\bmod32,\ l\text{ prime}\right).
$$
Thus $B$ uses **sums over eight places**. It is the trace field
of the rank-16 representation induced to $\mathbf Q$.
Set $b=[B:\mathbf Q]$.

**Result.** If $L=D$, we can take $b=2$. Conversely, suppose some
system has $b\le3$.

* If a generator of $\Gamma$ permutes the traces by an automorphism
  of $E$, then $L=D$.
* Otherwise, the system has exactly two coefficient orbits under base
  conjugation. Either $L=D$ or we obtain a continuous irreducible
  totally odd residual representation over $K$ in odd characteristic
  with no regular algebraic modular witness. Thus this case also gives
  $L=D$ **assuming odd-characteristic Serre modularity over $K$**.

For the second clause [Dembélé, Dieulefait, Freitas and Pacetti,
version 3, Theorem 1.1](https://hexagonmath.org/pdf/2611.00071v3#page=3)
includes $K$. It lists auxiliary inputs, including a mixed lifting
theorem cited as in preparation. The [version 4 argument](https://hexagonmath.org/pdf/2611.00071v4#page=2)
takes a different route with additional inputs. We isolate this
assumption. The first clause needs neither quadratic theorem.
The other lifting results used in both clauses are specified below.

In particular the extra quadratic hypothesis would imply that if
the fields differ, **every** such induced trace field has degree at
least four. The small-degree test is equivalent to asking for fewer
than 32 distinct systems of traces under all base and coefficient
conjugations, as we now explain.

## 2. Counting the conjugates

The argument of [D201, section 3](modularity-d201.md#3-what-already-exists-on-the-polynomial-side)
works for every odd residue characteristic in place of 89. It gives
an absolutely irreducible companion unramified away from that
characteristic, crystalline of weights $\{0,1\}$ above it, and with
cyclotomic determinant. At any finite place of $F$ one can take
the fixed field of a local decomposition group in the potential
modularity extension. This is a field of modularity and has a
completion equal to the original one. Thus the trace there is a
weight-two Hecke eigenvalue and has the same value for the different
realizations. All these traces belong to one number field since
there are only finitely many intermediate fields. By integrality
and [the Ramanujan bound for Hilbert modular forms](https://arxiv.org/abs/math/0511007)
they are algebraic integers with every conjugate real of absolute
value at most $2\sqrt{\mathrm N\mathfrak l}$. Reality also follows
from purity and the Frobenius determinant $\mathrm N\mathfrak l$.

No nonidentity element of $\Gamma$ fixes the trace system. Indeed
such equality would give an isomorphism of the 2-adic realizations
and therefore of the residual representations. An odd power of a
generator interchanges the two distinct kernels. A nonidentity even
power acts by a nonidentity element of the order-four field group
on a trace of degree eight over $\mathbf F_2$ at 31. See
[D198](labels-d198.md) and [D202](oriented-traces-d202.md).

Let $H$ be the subgroup of $\Gamma$ taking the system to a coefficient
conjugate. For $s\in H$ the rule
$$
        a_{\mathfrak l}\longmapsto a_{s\mathfrak l}
$$
gives an automorphism $\delta_s$ of $E$. The image field is $E$
because the primes are permuted. The automorphisms are unique, and
the preceding paragraph makes the action faithful.

We claim $B=E^H$. One inclusion follows by summation. To prove the
other, take any embedding of $E$ fixing $B$ and compare the two
induced representations at an odd coefficient prime. At every
unramified rational prime not split completely in $F$ the induced
trace is zero, since no coset of $G_F$ is fixed. At a split prime
it is the sum in the definition of $B$. Thus the two inductions
have the same traces away from a finite set. They are irreducible
by restriction to $G_F$, which gives eight distinct irreducible
summands permuted transitively. Chebotarev and Brauer–Nesbitt give
an isomorphism. Restrict back to $G_F$ to see that the given
embedding acts by a base conjugation. Equality at almost all places
also identifies any omitted trace, by comparing at a different
coefficient prime if necessary. This proves the claim, including
normality of $E/B$.

Put $h=|H|$ and $m=8/h$. There are $m$ coefficient orbits, each
of size $[E:\mathbf Q]=hb$, so the full number of conjugate trace
systems is $8b$. The trace at prime 1 above 31 reduces to an element
of degree eight, hence $[E:\mathbf Q]\ge8$. For $b\le3$ this forces
$h=4$ or $8$. Write $\lambda$ for the selected place of $E$ above
2. Its inertia in $E/B$ is trivial. Otherwise a nonidentity $s$
would preserve all reduced traces at odd places, contradicting the
residual argument above.

At the unique dyadic place $v$ of $F$, put $\alpha=a_v$. It lies
in $B$ because the place is fixed. The lift at 2 is ordinary
by D201, with an unramified quotient reducing to an order-three
character. The unit Frobenius root reduces to this character's
Frobenius value and the other root reduces to zero. Thus
$\alpha\bmod\lambda$ has polynomial $x^2+x+1$ over $\mathbf F_2$.
In particular $b\ge2$. If $b\le3$, primeness of $b$ gives
**$B=\mathbf Q(\alpha)$**.

For $L=D$, take the system in [D201, section 2](modularity-d201.md#necessity-and-the-choice-of-89)
from the unique rational orbit of degree 16 at level one. It is
stable under all base conjugations, so $h=8$, $[E:\mathbf Q]=16$
and $b=2$. This also shows why a cubic $B$ would be impossible
once modularity is established.

## 3. Forcing full inertia at an odd prime

Assume $b\le3$. Since $\alpha$ is real at all embeddings with
$|\alpha|\le2\sqrt2$ and reduces to a primitive cube root, equality
at an endpoint is impossible. Up to replacing $\alpha$ by its
negative, the possible minimal polynomials in degree two are
$$
 x^2-x-5,\quad x^2-x-3,\quad x^2-x-1,\quad x^2-3x+1.
$$
The complete cubic list is below. Here $r$ is the value of $\alpha$
modulo 8 at the unique degree-one dyadic place of $B$. The last
column gives a global unit taking value 3 or 5 modulo 8 there.
For the table only, $\alpha$ denotes the sign-normalized generator.

| Polynomial | Discriminant | $r$ | Unit |
| --- | ---: | ---: | --- |
| $x^3-2x^2-6x+11$ | 469 | 5 | $\alpha-2$ |
| $x^3-2x^2-4x+7$ | 229 | 7 | $\alpha-2$ |
| $x^3-x^2-7x+6$ | 1229 | 6 | $\alpha-1$ |
| $x^3-x^2-7x+8$ | 733 | 0 | $2\alpha-5$ |
| $x^3-x^2-5x+4$ | 469 | 4 | $\alpha-1$ |
| $x^3-6x+1$ | 837 | 5 | $-\alpha$ |
| $x^3-6x+3$ | 621 | 7 | $\alpha-2$ |
| $x^3-4x+1$ | 229 | 3 | $\alpha$ |

All twelve power bases are maximal and all twelve fields have
ordinary class number one. Section 5 explains the certificates.

Take the unique quadratic subfield of the cyclic extension $E/B$.
It is totally real. It is unramified at the prime below $\lambda$
by section 2. In degree two this accounts for the whole dyadic
factorization of $B$. In degree three one additional dyadic place
remains, with completion $\mathbf Q_2$.

Suppose that no odd prime ramifies in the quadratic subextension.
In the cubic case, a quadratic character ramified at the additional
dyadic place would have to be trivial on $-1$ there, by global
reciprocity since all other finite places are unramified and it
is trivial at infinity. The only nontrivial quadratic character of
$\mathbf Z_2^\times$ trivial on $-1$ is nontrivial on 3 and 5
modulo 8, by the description of unit squares. The indicated global
unit contradicts reciprocity. Thus in either degree the quadratic
extension would be everywhere unramified, contrary to class number
one. There must be an odd prime of $B$ ramified in this subextension.

Since every proper subgroup of $H$ is contained in the index-two
subgroup, the inertia in $E/B$ at that prime equals **all of $H$**.
Write $p$ for the underlying rational prime and $\mathfrak P$ for
the prime of $E$. All the $\delta_s$ act trivially on the residue
field. This produces the required trace congruences without knowing
the polynomial of a single odd Hecke eigenvalue.

## 4. Why this inertia suffices

Take the $p$-adic companion in the embedding belonging to $\mathfrak P$,
and let $r$ be its semisimplified residue. For every $s\in H$, reduction
of the trace identities gives $r^s\simeq r$ by Chebotarev and
Brauer–Nesbitt. We check the lifting hypotheses, including the
possibility that $p$ is small.

### One unit calculation for every odd prime

If $r$ is reducible, a character constituent is given on inertia by
a subset of the eight residue embeddings at the primes above $p$.
Indeed $F$ is unramified at $p$, the weights are $\{0,1\}$, and
[Raynaud, Corollary 3.4.4](https://www.numdam.org/article/BSMF_1974__102__241_0.pdf#page=31)
applies exactly as in [D203, section 1](descent-d203.md#1-the-class-number-and-the-unit-test).
With $u=1+\beta$, fix a prime above $p$ to identify those embeddings
with the elements of $\Gamma$. For a subset $J$ put
$$
             c_J=\left(\prod_{s\in J}s(u)\right)^2-1.
$$
By reciprocity $c_J$ vanishes at the chosen prime. Applying the
same character to the squares of **all conjugates** of $u$ shows
that $t(c_J)$ vanishes there for every $t\in\Gamma$, because $\Gamma$
is abelian. Thus $c_J\in p\mathcal O_F$. Since $\mathcal O_F$ has the
integral power basis in $\beta$, every coordinate is divisible by $p$.

For the 254 nonempty proper subsets, the gcd of the eight coordinates
is 1 in 216 cases and 2 in 38. This excludes all such subsets at
**every odd prime simultaneously**. By narrow class number one and
the determinant, reducibility would give $r=1\oplus\bar\epsilon_p$.

### Primes at least five

In the reducible case the characteristic-zero companion is ordinary
at every place over $p$. Indeed if no unramified quotient line
existed, the associated $p$-divisible group and its dual would be
connected, as in [D200, section 2](dyadic-equality-d200.md#2-an-obstruction-from-finite-flat-groups).
The trivial residual constituent gives a finite flat subquotient
with constant generic fiber of order $p$ after forgetting coefficients.
Its unique model is étale since $1<p-1$, by Raynaud's Theorem 3.3.3.
This is impossible for such a connected group. The unramified
quotient and the determinant give the required ordinary ordering.
Apply [Dotto and Thorne, Corollary 1.2.2](https://arxiv.org/pdf/2610.41764#page=3)
to the dual. Its determinant is inverse cyclotomic, $F$ is abelian
and unramified at $p\ge5$, and the characteristic-zero companion is
irreducible. This already gives modularity. Alternatively apply
[Skinner and Wiles, Theorem A](https://www.numdam.org/item/PMIHES_1999__89__5_0.pdf#page=71)
in the positive convention. The character ratio is mod-$p$
cyclotomic, nontrivial locally at every $p$-adic place and odd,
its splitting field is abelian over $\mathbf Q$, and the unramified
quotient reducing to 1 has pro-$p$ image.

If $r$ is irreducible, so is its restriction to $G_{F(\zeta_p)}$.
Otherwise we get a nontrivial quadratic self-twist by the two-line
argument of [D203, section 4](descent-d203.md#4-no-quadratic-twists-and-no-loss-over-the-cyclotomic-extension).
Such a twist is impossible. At $p$ adding the quadratic inertia
exponent changes digits 0 or 1 to $(p-1)/2$ or $(p+1)/2$, disjoint
for $p\ge5$. At every other finite prime inertia is already trivial.
Use the narrow class number again.

### The prime three

Here the residue field of $B$ at the fully ramified prime must
have degree at least two over $\mathbf F_3$. Indeed the totally
ramified local extension $E/B$ is cyclic tame of degree four or
eight, so that degree divides the size of the residue multiplicative
group. A field of size three cannot work. Since $\alpha$ generates
$\mathcal O_B$ as a ring, its residue is nonzero. This is where the
power-basis check matters.

The trace at the place over 2 is therefore nonzero modulo three.
It would be $1+2=0$ in the reducible case by the unit calculation.
If $r$ were irreducible and became reducible over $F(\zeta_3)$, the
Frobenius at the dyadic place would swap the two lines, since its
norm is 2. That would again give trace zero. This argument avoids
both the quadratic digit argument and a residually reducible lifting
theorem in characteristic three.

### Descending the residue

In the remaining case $r$ is absolutely irreducible, also over
$F(\zeta_p)$. Invariance under $H$ extends it to $G_{F^H}$ by the
cyclic intertwiner argument in [D201](modularity-d201.md#sufficiency).
The extension is totally odd since $F$ is totally real. The field
$F^H$ is $\mathbf Q$ if $h=8$, and $K$ if $h=4$. In the former case
use [Khare and Wintenberger](https://www.math.ucla.edu/~shekhar/papers/results.pdf).
In the latter case use the explicitly stated quadratic hypothesis.
This gives a regular algebraic cuspidal witness for the dual residue
by solvable base change. Cuspidality follows from irreducibility on
restriction to $G_F$.

If needed, pass to a parallel weight-two witness over $F$ by the
definite quaternion argument in [Dembélé et al., v3, Lemma 2.1](https://hexagonmath.org/pdf/2611.00071v3#page=7).
Here the base has even degree. Reduce a primitive eigenvector at
sufficiently small level, embed its finite coefficient module into a
sum of regular representations, and pass to the kernel of the finite
local action at $p$. The stabilizers can be made trivial modulo
central units, which act trivially in the algebraic normalization.
Scalar forms on the finite set lift, and the eigencharacter lifts
by the Deligne–Serre lemma. Irreducibility excludes norm characters.

Apply [Allen, Khare and Thorne, Theorem 2.3](https://arxiv.org/pdf/2104.14732#page=5)
to the dual companion in the inverse-cyclotomic convention. This
covers odd $p$, including 3 and 5. It gives modularity over $F$.
In either modular case compatibility gives weak modularity of
$\bar r_L$, and [D201, section 1](modularity-d201.md#1-weak-modularity-suffices)
proves $L=D$.

## 5. Exact arithmetic and scope

The [script](../pivot/theta/tracefield204.py) and
[certificate](../pivot/results/theta_d204/small.json) use the following
finite checks.

* Bound coefficients by elementary symmetric sums in numbers of
  absolute value $<\sqrt8$. For cubics this gives bounds $8,24,22$
  after the leading term. The polynomial must be divisible modulo
  two by $x^2+x+1$. Check irreducibility, positive discriminant and
  the signs of all derivatives at $\pm\sqrt8$. For a polynomial
  with real roots the latter signs are equivalent to containment
  in the open interval by translation and reflection.
* The only repeated prime in any polynomial discriminant is 3.
  For those two cubics translation gives an Eisenstein polynomial
  at 3, hence a maximal local power basis. All other primes are
  immediate from the discriminant-index formula.
* The real Minkowski bounds are $\sqrt{\Delta}/2$ in degree two and
  $2\sqrt{\Delta}/9$ in degree three. All are below eight. For each
  irreducible factor giving a prime ideal of sufficiently small norm,
  exhibit an element in that ideal of precisely that absolute norm.
  The certificate lists the defining factors and generators. Norms
  are computed by resultants.
* The [independent tests](../pivot/theta/test_204.py) use real
  algebraic root isolation with both signs and looser coefficient
  boxes, certified class group and unit calculations, and a different
  recurrence for conjugates of $\beta$ in the simultaneous unit test.

**Remaining gap.** The field generated by the sums of the unknown
characteristic-zero traces is not determined by the residues of the
sums at one dyadic place. The latter are already in $\mathbf F_4$
by fourth powering within each of the two four-element orbits. This
does not imply $b\le3$. No comparison in D198 or D202 makes that
inference valid.
