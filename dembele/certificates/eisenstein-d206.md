# An Eisenstein congruence at 3

20 December 2026. D206. Keep the notation and the type of
[D205](switch-d205.md#1-the-new-target). Write $v$ for the unique
dyadic prime of $F=\mathbf Q(\zeta_{32})^+$, and
$\Gamma=\operatorname{Gal}(F/\mathbf Q)$. Use arithmetic Frobenius.

**Result on the modular side.** In the degree-48 orbit of parallel
weight two, level $v^2$ and trivial central character, let $a$ be
the eigenvalue at the chosen prime over 31. At the distinguished
prime $\mathfrak P$ above 3 with $v_3(a+1)=1/8$ the system satisfies
$$
            a_{\mathfrak q}\equiv 1+\mathrm N\mathfrak q
                   \pmod{\mathfrak P}\qquad(\mathfrak q\nmid6).
$$
Here $v_3(3)=1$. This is a congruence for **all** good traces. The
maximal order has residue field $\mathbf F_9$ there, while the good
traces generate just $\mathbf F_3$ after reduction. The congruence
already fails modulo $\mathfrak P^2$ at the prime over 31.

**Consequence for the explicit field.** $L=D$ if and only if for some
D205 lift of $\bar r_L$ there is one place over 3 giving the displayed
congruence for almost all $\mathfrak q$. Equivalently, some such
3-adic companion has reducible residue. Section 4 gives the precise
logical dependencies. **We have not proved the congruence for any
lift of the explicit representation.**

## 1. Full coefficient inertia and descent

First work entirely on the modular side. Write $E=\mathbf Q(a)$ and
$h$ for the irreducible degree-48 polynomial of $a$ in
[D205, section 5](switch-d205.md#5-why-the-test-is-necessary).
The orbit is unique since it fills the new space. Thus each
$s\in\Gamma$ acts by an automorphism of $E$ sending
$a_{\mathfrak q}$ to $a_{s\mathfrak q}$. The action is faithful.
Reduce at a prime over 2 giving one of the two nonzero residual
systems of [D51](target-realization.md#2-the-integral-all-hecke-congruence).
Odd powers of a generator exchange the simple kernels, and nontrivial
even powers act by nontrivial powers of fourth powering on an element
of degree eight at 31. This uses the actions on the two modular
constituents in [Dembélé](https://arxiv.org/pdf/0811.4379#page=3)
and [the coefficient table](../data/computed/constituents.json).
In particular $E/E^\Gamma$ is cyclic of degree eight.

By the slope calculation of D205 the places with $v_3(a+1)=1/8$
contribute 16 to $\sum ef$, each with $8\mid e$ and $f\le2$.
Every conjugate under $\Gamma$ has the same $f$, so still lies on
this edge. Indeed the other slopes of $h(X-1)$ are $0$ and $-1/2$.
The first corresponds to factors of $h$ modulo 3 other than $X+1$,
all of degree at least four. On the second divide $h(a)=0$ by
$3^{10}$ and reduce. For $y=(a+1)^2/3$ this gives
$$
               (y^4+2y^3+y^2+y+2)^2=0,
$$
with the quartic irreducible modulo 3.

If $f=1$, there are at most two conjugate places, so the relative
decomposition group has order at least four and is all inertia.
This is impossible. In a tame cyclic local extension inertia has
order dividing the residue cardinality below minus one, since
conjugation by Frobenius acts by that cardinality on inertia.
Four cannot divide two. Thus $f=2$, $e=8$, and the place
$\mathfrak P$ is unique on the edge. Its relative decomposition
group is all of $\Gamma$. Nontrivial residue action would give
inertia order four over $\mathbf F_3$, impossible again. Hence all
of $\Gamma$ acts trivially on $\mathcal O_E/\mathfrak P$.

Let $r$ denote the semisimplified residual representation at
$\mathfrak P$. We have $r^s\simeq r$ for every $s\in\Gamma$ by the
trace identities. Suppose $r$ is absolutely irreducible. Extend it to
$\tilde r$ on $G_{\mathbf Q}$ by the cyclic intertwiner argument
of [D201](modularity-d201.md#sufficiency). This extension is odd
since $F$ is totally real. Twisting it by a character of $\Gamma$
does not change its restriction or its trace at 31, which is $-1$
since 31 splits in $F$.

## 2. The small classical levels

At 3 the extension is finite flat. Indeed $F/\mathbf Q$ is unramified
there and $r$ comes from a crystalline weight-two representation
over $F$. After passage to an unramified completion the finite flat
model of the residual representation is unique since the absolute
ramification index is $1<3-1$. Thus the descent isomorphisms of
the generic fiber extend uniquely and satisfy the cocycle condition.
Descend along the finite étale extension of valuation rings. This
uses [Raynaud's uniqueness theorem](https://www.numdam.org/article/BSMF_1974__102__241_0.pdf#page=29)
after restriction of coefficient scalars to $\mathbf F_3$. Also
$\det\tilde r$ on inertia at 3 is the mod-3 cyclotomic character
$\omega$.

At 2 let $I$ be rational inertia, $P$ its wild subgroup and
$J=I\cap G_F$. The image of $J$ has order one or three by D205.
The quotient $I/J$ is $\Gamma$, and $P$ maps onto it by total
wild ramification. Consider the two possibilities.

* If the image of $J$ has order three, the images of $P$ and $J$
  commute. They are normal of coprime orders in the image of $I$.
  A 2-subgroup commuting with a nonidentity unipotent matrix in
  dimension two in characteristic three is scalar. Its character
  factors through $P/(P\cap J)=\Gamma$. Twist it away globally.
  The remaining inertia is a transvection group, of conductor
  exponent one and trivial determinant.
* If the image of $J$ is trivial, diagonalize the cyclic action of
  $I/J$ and twist by the inverse of one character. The remaining
  inertia has characters $1,\chi$ with $\chi$ a character of
  $\Gamma$. The conductor is the conductor of $\chi$, one of
  $1,8,16,32$. Either choice of the initial eigencharacter is
  allowed, so we may interchange $\chi$ and $\chi^{-1}$.

There is no other prime-to-3 ramification. The determinant divided
by $\omega$ factors through $\Gamma$ and is determined on $I$, so
it is exactly the described character (trivial in the first case).

By [Serre modularity over the rationals](https://www.math.ucla.edu/~shekhar/papers/results.pdf#page=2)
in its weight and level form (Khare–Wintenberger and Kisin), the
twisted extension occurs in weight two at the prime-to-3 Artin
conductor with this nebentypus. Here the weight-two condition is
finite flatness with cyclotomic inertia determinant, as in
[Khare–Wintenberger II, section 3](https://www.math.ucla.edu/~shekhar/papers/proofs.pdf#page=23).
For levels $1,2$ the character is trivial. At levels $8,16,32$ it
is primitive even. The dimensions at these five levels, for one
character in each Galois orbit, are respectively $0,0,0,1,3$.
In level 16 the sole $T_{31}$ value is $-8$, distinct from $-1$
modulo 3. We are left with level 32.

## 3. The level-32 eigenspace is Eisenstein modulo 3

Put $t=\zeta_8$ and take the even character $\chi$ modulo 32 with
$\chi(5)=t$. We use the prime above 3 defined by $t^2+t-1=0$
in the residue field. This entails no restriction. The two irreducible
quadratic factors of $t^4+1$ modulo 3 are interchanged by inversion,
and the inverse character is allowed in section 2.

The characteristic polynomial of $T_{31}$ on $S_2(32,\chi)$ is
$$
       g(X)=X^3+(4t^3-4t-4)X^2-8X-64t^3+64t+96.
$$
At $-1$ the value is divisible by three and the derivative reduces
to $8(t-t^3)\ne0$. There is exactly one eigenline with that trace
in the reduction of the integral Fourier expansion lattice.

To identify the eigenline use the [weight-two Eisenstein series
on $\Gamma_1(32)$](https://www.wstein.org/msri06/refs/stein-book-on-modular-forms.pdf#page=100)
$$
 G(q)=-B_{2,\chi}/4+
        \sum_{n\ge1}\left(\sum_{d\mid n}d\chi(d)\right)q^n .
$$
The constant term is $(-5t^3-t^2-3t-7)/2$, which vanishes at
the chosen prime. The series has eigenvalue $1+l\chi(l)$ at
each prime $l\nmid 32$. In particular its value at 31 is 32.

In the cusp space take the three forms whose coefficients at
$q,q^2,q^3$ form the identity matrix. Their sum $f$ satisfies
$$
            f\equiv G \quad\text{through }q^{128}
$$
at the chosen prime. The index of $\Gamma_1(32)$ in
$\mathrm{SL}_2(\mathbf Z)$ is 768, so $2\cdot768/12=128$ suffices
by [Sturm's theorem](https://www.wstein.org/msri06/refs/stein-book-on-modular-forms.pdf#page=182).
The basis is integral at this prime. Indeed cusp forms in the space
have bounded denominators by the normalized eigenbasis in this
primitive character. If a basis element had a denominator, multiplying
by a minimal power of a uniformizer would give an integral form
nonzero modulo the prime but with all coefficients through the bound
zero, a contradiction. One can clear remaining denominators away
from the prime. The three pivot coefficients identify this lattice
with three copies of the local ring, also after coefficient extension.
The Eisenstein series is integral here directly from its formula.

Thus the reduction of $f$ is nonzero and has the Eisenstein
eigenvalues at every prime away from 2 and 3. Explicitly the
divisor sums $b_n$ above satisfy
$b_{ln}+l\chi(l)b_{n/l}=(1+l\chi(l))b_n$, taking the second
term to be zero when $l\nmid n$. This is exactly the action
of $T_l$ on the Fourier coefficients in the cusp space. Any normalized
eigenform giving the putative extension of $r$ must reduce to
that line by simplicity at 31. Its determinant is $\omega\chi$,
so Chebotarev and Brauer–Nesbitt identify its semisimple reduction
with $1\oplus\omega\chi$. This contradicts absolute irreducibility
even on restriction to $G_F$.

It follows that the original $r$ is reducible. The unit argument
of [D205, section 3](switch-d205.md#reducible-case) gives
$r=1\oplus\omega|_{G_F}$, proving the announced congruence.
At the chosen prime over 31,
$$
         v_3(a-32)=v_3((a+1)-33)=1/8,
$$
so the congruence ideal in the local maximal order is exactly
$\mathfrak P\mathcal O_{E,\mathfrak P}$.

## 4. A single ideal on the polynomial side

For any lift $R$ of the type in D205 let
$$
 A_R=\mathbf Z[a_{\mathfrak q}:\mathfrak q\nmid 6],
 \qquad
 J_R=(3,\ a_{\mathfrak q}-1-\mathrm N\mathfrak q:
                   \mathfrak q\nmid 6)\subset A_R.
$$
Then
$$
 L=D\quad\Longleftrightarrow\quad
 \text{there is such an }R\text{ with }A_R/J_R\ne0.
$$
Indeed a nonzero quotient must equal $\mathbf F_3$ since all the
algebra generators reduce to rational integers. Its maximal ideal
lifts to a place of the trace field by integrality. Conversely a
single place giving the congruence at almost all primes gives it
everywhere away from 6 by density and compatibility. The determinant
is cyclotomic, so this is equivalent to reducibility of the residue
by D205 section 3.

If $L=D$, take the modular lift of [D205, section 5](switch-d205.md#5-why-the-test-is-necessary)
obtained directly from D51. Sections 1–3 prove the required
congruence. Conversely apply only the **reducible case** of D205
and its sign comparison. In particular this equivalence needs
neither the quadratic Serre hypothesis of D204 nor the irreducible
mod-3 lifting argument. The proof that the space of lifts is
nonempty even without equality still uses EGPZ v2.

In fact if $L=D$ the lift is unique for a fixed residual embedding.
Thorne makes every lift of this type modular, and each of the
nonzero binary roots of $h$ occurs just once modulo 2. Thus a
second distinct lift or a certified failure of this ideal test for
a single lift would disprove equality. The ideal is in the trace
ring of the **unknown lift**. The classical Sturm bound in section
3 is not a cutoff for testing its generators. In particular it
cannot be applied to the 44 comparisons of D198.

## 5. Reproduction

The [Sage script](../pivot/theta/eisenstein206.py) extracts the
$T_{31}$ matrix from the coefficients numbered 31, 62 and 93 of
the echelon basis and also compares it with the Hecke matrix
characteristic polynomial. The [record](../pivot/results/theta_d206/congruence.json)
stores the dimensions, the matrix and polynomial, twice the constant
term and the first 128 positive-degree coefficients of $f$. Each
entry in $\mathbf Z[t]$ uses ascending powers of $t$ through $t^3$.

The [independent checks](../pivot/theta/test_206.py) use PARI
with Conrey label 5 and the basis returned by `mfinit`. Solve for
the vector with first three coefficients $(1,1,1)$ and compare
all 128 coefficients exactly. A separate calculation constructs
$\chi$ in $\mathbf F_9$ directly from powers of 5 and checks
every divisor sum. The tests also verify the other two edges
used in section 1 and enumerate the possible local decomposition
and inertia orders.
