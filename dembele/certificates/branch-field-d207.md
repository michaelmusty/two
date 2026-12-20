# The branch points generate the Hilbert class field

20 December 2026. D207. This concerns the **explicit** cubic
$\pi:Y\to C$ of [D181](good-reduction-proof-d181.md). Let
$\Omega$ be its nine totally ramified geometric points, identified
by $\pi$ with the points of $B_3$. Put
$$
 F=\mathbf Q(\beta),\qquad \beta=\zeta_{32}+\zeta_{32}^{-1},
 \qquad M=F(\sqrt{-3}).
$$

**Result.** The field $F(\Omega)$ is the Hilbert class field $H$ of
$M$. Over $F$ its group is $(C_3)^2\rtimes C_2$ with inversion action.
A small defining polynomial for the original point over $\mathbf Q$ is
$$
 g(X)=X^9-4X^8+8X^7-32X^5+80X^4-104X^3+80X^2-34X+8 .
$$
Its root field has discriminant $2^{31}3^4$. Its splitting field
over $\mathbf Q$ has degree 72. **Adjoining $F$ matters**, since
$[H:\mathbf Q]=144$. The identification uses no Shimura curve
hypothesis. [D208](branch-module-d208.md) uses these points to
construct Galois modules on a quotient of the Jacobian.

## 1. Two exact changes of generator

The [degree-nine polynomial](../data/computed/cm_frame_nonic_polynomial.txt)
of [D70](cm-frame-marks.md#3-the-degree-nine-divisor-and-its-residue-field)
is for $X_{15}/X_{16}$ in the model used in D181. It equals the
coefficient list in [the exact input](../pivot/exact_lists.m).
Let $u$ be a root of $g$. The first row of
[the witness](../pivot/results/theta_d207/witness.json) under
`coordinate`, divided by the indicated denominator, gives a
polynomial in $u$ with **exactly** the original minimal polynomial.
Both fields have degree nine. This transfers the Galois set, including
the action on each root. Total ramification gives a unique point
above each member of $B_3$.

Put $\gamma=\beta\sqrt{-3}$, $T=\mathbf Q(\gamma)$. Its polynomial
$$
 t(X)=X^8+24X^6+180X^4+432X^2+162
$$
is irreducible. The field $T$ is cyclic of degree eight. Indeed the
automorphism $\beta\mapsto3\beta-\beta^3$ fixing $\sqrt{-3}$ acts
by $\gamma\mapsto3\gamma+\gamma^3/3$ with orbit of length eight.
It is the involution combining $\beta\mapsto-\beta$ with
$\sqrt{-3}\mapsto-\sqrt{-3}$ that fixes $T$ in $M$. In particular
$TF=M$.

Use the `conjugate` rows of the witness to form
$$
 w=\frac{1}{102384}\sum_{j=0}^7\sum_{i=0}^8 b_{ji}u^i\gamma^j .
$$
The [check](../pivot/theta/branch207.py) in the degree-72 field
$N=\mathbf Q(u,\gamma)$ verifies that $u$ and the eight images of
$w$ under $\operatorname{Gal}(N/\mathbf Q(u))$ are nine distinct
roots of $g$. Here the degrees are coprime. Since the second root
has orbit of size eight over the first, $N$ is the splitting field.

The subgroup $U=\operatorname{Gal}(N/T)$ has order nine. It acts
regularly on $\Omega$ since a point stabilizer has order eight.
Conjugation by the stabilizer of $u$ is transitive on the eight
nonidentity elements of $U$ by the calculation with $w$. This
excludes a cyclic group of order nine. Thus $U$ is a two-dimensional
vector space over $\mathbf F_3$ and a generator of the stabilizer acts
as multiplication by a primitive element of $\mathbf F_9$. Indeed
it has order eight, no invariant line, and generates the field
$\mathbf F_9$ in the endomorphism ring. This also recovers the
affine group of D70 directly from polynomial identities.

## 2. Ramification

The saved calculations give $\operatorname{disc}(g)=2^{33}3^4 79^2$.
The element
$$
 \frac{u^8+68u^7+6u^6-42u^5-54u^4-16u^3+8u^2+24u-44}{158}
$$
is integral by its [monic polynomial](../pivot/results/theta_d207/field.json).
Replacing the last power of $u$ by this element gives an integral
lattice of discriminant $2^{31}3^4$. This alone excludes ramification
away from 2 and 3 in the root field, its conjugates and $N$. The
independent maximal order test verifies that it is the field
discriminant.

At 3 the reduction of $g$ is
$(X-1)(X^4+X^2+X+1)^2$ with the quartic irreducible. The index
158 is prime to 3. There is one degree-one linear factor locally
and one place with $(e,f)=(2,4)$. The normal closure is tame there
and the inertia order is two, by the cycle lengths of a tame
inertia generator on the nine roots. Its intersection with $U$
is trivial. At 2 the completion of $T$ is totally ramified over
$\mathbf Q_2$ of degree eight. Indeed inertia on $F$ has order
eight and adjoining $\sqrt{-3}$ is unramified there. Its image
on $\gamma$ still has order eight. The residue field of $T$ is
therefore $\mathbf F_2$. Its local unit group is pro-2 and has
no nontrivial odd quotient. Local reciprocity shows that the
abelian extension $N/T$ is also unramified at 2.

Base change gives an everywhere unramified abelian extension
$NM/M$ of degree nine, since $[M:T]=2$. The class number of $M$
is nine by [D205, section 4](switch-d205.md#4-a-check-on-the-auxiliary-class-number).
Consequently $NM=H$, and $F(\Omega)=FN=H$. The nonidentity
element of $\operatorname{Gal}(M/F)$ acts on $\gamma$ by negation.
It therefore acts on $U$ by the fourth power of the cyclic
generator, namely inversion. This proves the assertions over $F$.

## 3. Verification

The recorded rational identities avoid factoring the original
large-coordinate discriminant. For discovery one can clear the
denominator $a$ of the original monic polynomial $f$, apply PARI's
`polredbest` to $a^9 f(X/a)$ with a short list of local primes,
then find a second root in the compositum with $T$ and express it
in the indicated tensor basis. The optional `--discover` run
repeats this search and checks the identities irrespective of which
conjugate is found. The [tests](../pivot/theta/test_207.py) check
the degree-nine resultant at ten distinct rational arguments,
compute the maximal orders, check
the small Galois group with PARI and reject two altered witnesses.
