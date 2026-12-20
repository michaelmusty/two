# The nonsplit mod-3 representation on the explicit curve

20 December 2026. D208. Use $\pi:Y\to C$, $\Omega$, $F$, $M$ and
$H$ from [D207](branch-field-d207.md). Let $X$ be the explicit
quadratic resolvent in [D181](good-reduction-proof-d181.md).
Write $J_Z$ for a Jacobian, $\omega$ for the mod-3 cyclotomic
character, and set
$$
       B=J_Y/\pi^*J_C .
$$
This is a 48-dimensional abelian variety over $\mathbf Q$, dual to
the connected norm kernel used in [D205](switch-d205.md). They are
isogenous, which permits comparisons of rational Tate modules.
Their integral 3-torsion must be distinguished.

**Result.** The explicit $B$ has a rational point of exact order
three. Over $F$ its 3-torsion after extension of scalars to
$\mathbf F_9$ contains two nonsplit extensions
$$
       0\longrightarrow \mathbf F_9
       \longrightarrow W_i
       \longrightarrow \mathbf F_9(\omega)\longrightarrow0
       \qquad(i=1,3).
$$
They have splitting field $H$, and are exchanged by coefficient cubing.
They arise directly from ramified points. Sections 1 and 2 use no
Hecke data. Sections 3 and 4 show that the distinguished modular
reduction of [D206](eisenstein-d206.md) with trivial subcharacter,
taken on a nonsplit lattice, gives **exactly one of these extensions**
up to coefficient embedding. This comparison uses D206.

The common mod-3 field is solvable. It is different from the
nonsolvable mod-2 field we want to identify. We have not exhibited
a rank-two characteristic-zero summand on $B$.

## 1. Actual torsion classes

Let $I\subset\mathbf F_3[\Omega]$ be the kernel of the sum of the
coefficients. For a vector in $I$, lift its entries to integers $n_P$
of sum zero and form the class of $\sum n_P P$ in $B$. This defines
a Galois-equivariant injection
$$
                        I\hookrightarrow B[3].
$$
Indeed $3P=\pi^*(\pi(P))$ as divisors by total ramification. This
gives independence of the lift and annihilation by three.

For injectivity work over an algebraic closure. If a class vanishes,
there exist a degree-zero divisor $D$ on $C$ and a function $f$ on
$Y$ with
$$
              \operatorname{div}(f)=\sum n_P P-\pi^*D.
$$
The pullback of the pushforward of this divisor is three times
itself. Thus $f^3$ is a constant times the pullback of the norm of
$f$. If $f$ were outside the base function field it would generate
a cyclic cubic extension, since the constants contain $\mu_3$.
The cover has transposition ramification by D181, excluding this.
A pulled-back function has valuations divisible by three at all
$P\in\Omega$. Thus every $n_P$ is divisible by three.

The all-ones vector belongs to $I$ and gives the rational class
$$
                  \left[\sum_{P\in\Omega}P-3\pi^*P_{32}\right]
                 \quad\text{in } B(\mathbf Q)[3].
$$
To see this, subtract $9P_0$ from the sum for any $P_0\in\Omega$.
The difference between the two representatives is a pullback of a
degree-zero divisor. In particular the displayed class is nonzero.

Choose an affine coordinate $x:\Omega\to\mathbf F_9$ as in D207.
The action of $G_F$ on points is $x\mapsto a x+b$, with
$a=\omega(g)\in\{1,-1\}$ and all translations realized by $G_M$.
Identify the permutation module with functions on the points,
with action by inverse substitution. Then
$$
 W_1=\langle 1,x\rangle,\qquad W_3=\langle1,x^3\rangle
 \quad\subset I\otimes_{\mathbf F_3}\mathbf F_9.
$$
Each has the indicated characters, and translations act nontrivially
and faithfully on each, proving nonsplitting and the field assertion.
Changing affine coordinates, possibly using the other field
embedding, preserves the unordered pair. The
[finite checks](../pivot/theta/test_208.py) verify the action on
all 72 elements, including the action outside $G_F$.

## 2. The remaining composition factors

In the Grothendieck group of mod-3 Galois modules over $F$ we have
$$
                   [B[3]]=[J_X[3]]+8[1]+8[\omega].
$$
This equality describes semisimplifications only. It accounts for
all $96=80+8+8$ dimensions. It gives a lower bound on each of the
two indicated multiplicities, since $J_X[3]$ might contribute more.

Here are the details. Write $\delta:X\to C$ for the quadratic map,
$i:B_3\to C$ for the nine-point divisor and $k=\mathbf F_3$.
For constructible étale sheaves on $C$,
$$
 [\pi_*k]=[k]+[\delta_*k]-[i_*(k\oplus k(\omega))].
$$
On the unbranched open set, the three-letter permutation module
has successive factors trivial, sign, trivial from constants inside
the augmentation kernel. Over a transposition branch point the two
geometric points in the cubic fibre are distinguished by ramification
index, so both sides give two trivial characters. Over a triple
branch point there is one geometric point in the cubic fibre and the
quadratic fibre has characters $1,\omega$ by
[D77](cm-frame-B3-fiber.md). Equivalently these are the two possible
orientations of the local 3-cycle, interchanged by cyclotomic
inversion. Decomposition into the open and closed parts gives the
identity, without requiring exactness of inertia invariants.

Twist by $\mu_3$ and take the alternating sum of geometric cohomology.
[Finite pushforward](https://stacks.math.columbia.edu/tag/03QN) has
no higher direct images. For each connected smooth projective curve
the three terms are $\omega$, the
[3-torsion of its Jacobian](https://stacks.math.columbia.edu/tag/03RN)
and the trivial character, by Kummer and the degree map.
The point term is $k[\Omega]\otimes(1\oplus\omega)$.
Subtract $[J_C[3]]$ from $[J_Y[3]]$ to obtain $[B[3]]$.
Here $\pi^*$ is injective, since any nontrivial kernel element
would have order three by the norm and give a connected étale
cyclic cubic cover of $C$ through which $\pi$ factors. Equivalently
apply the function argument of section 1 with zero coefficients.
The contribution of the point term after subtracting the end
cohomology is $I\otimes(1\oplus\omega)$. The normal translation
3-group acts trivially on each simple constituent in characteristic
three. The involution permutes the nine points by four transpositions
and a fixed point, so on $I$ each sign occurs four times. This
proves the formula.

## 3. The extension selected by the modular representation

Let $V$ be the modular 3-adic representation at the degree-48
orbit's prime $\mathfrak P$ of D206. It is absolutely irreducible
in characteristic zero, with semisimplified reduction $1\oplus\omega$.
Choose a stable lattice giving a **nonsplit** extension with
subcharacter 1 and quotient $\omega$ by
[the lattice construction in D203](descent-d203.md#2-what-reducibility-would-give).
That argument uses odd residue characteristic and distinct real
eigenvalues, both available at 3.

This lattice is unique up to homothety for this ordering of
characters. A real conjugation gives integral plus and minus
eigenlines, and every stable lattice is a direct sum of lattices
in them since 2 is a unit. In a basis adapted to the order, the
lower left entries vanish modulo the maximal ideal. At least one
upper right entry must be a unit or the reduction would split.
This fixes the relative scaling of the lines. The same description
holds after extending the coefficient field.

Over $M$ this extension gives a nonzero homomorphism
$\ell:G_M\to\overline{\mathbf F}_3$ with additive target. Restriction
is injective on extension classes since $[M:F]=2$. We show it factors
through $\operatorname{Gal}(H/M)$.

* Away from 2 and 3 this is unramified. At 3 the argument in D203
  section 2 applies since the absolute ramification index of $F$ is
  $1<3-1$. Every prime-field coordinate of the extension is finite
  flat, with constant subgroup and multiplicative quotient by
  [Raynaud's uniqueness theorem](https://www.numdam.org/article/BSMF_1974__102__241_0.pdf#page=29).
  The connected part maps isomorphically onto $\mu_3$ and splits the
  extension. Thus $\ell$ is trivial locally above 3.
* The only prime of $M$ over 2 has residue field $\mathbf F_4$.
  Its principal units are pro-2. The global units $\mu_3$ surject
  onto the residue units and must be killed there by global
  reciprocity since all other places are unramified and $M$ is
  totally imaginary. This removes dyadic ramification as well.

By class field theory $\ell$ is a nonzero linear functional on
$U=\operatorname{Gal}(H/M)\cong\mathbf F_3^2$. Its line is stable
under the order-eight action of $\operatorname{Gal}(M/\mathbf Q(\zeta_3))$.
Indeed D206 section 1 identifies base conjugation on $V$ with a
coefficient automorphism in the inertia group at $\mathfrak P$.
Extend the latter to coefficient inertia in $\overline{\mathbf Q}_3$,
so it acts trivially on all residues. Transport of the stable lattice
preserves the ordering and nonsplitting. The uniqueness just proved
therefore gives the same residual extension up to isomorphism. The
functional is determined up to a scalar by that extension.

On $U\simeq\mathbf F_9$ a generator acts by multiplication by a
primitive element. The only stable lines of linear functionals
over $\overline{\mathbf F}_3$ are spanned by $b\mapsto b$ and
$b\mapsto b^3$. Both are injective on $U$. Thus $\ell$ has image
of order nine and the full representation cuts out $H/F$.
Since restriction determines the extension class, the lattice
reduction is isomorphic to $W_1$ or $W_3$. Both occur if one allows
coefficient cubing. No match of a preferred embedding is asserted.

## 4. Consequence for the degree-514 polynomial

Combine [D206](eisenstein-d206.md#4-a-single-ideal-on-the-polynomial-side)
with section 3. The following are equivalent under the cited inputs.

* The explicit splitting field equals Dembélé's field.
* Some [D205 lift](switch-d205.md#1-the-new-target) of the simple
  mod-2 representation from the polynomial has a 3-adic companion
  with a lattice whose reduction is one of $W_1,W_3$.

Indeed under equality take the modular lift, and conversely such a
reduction implies reducibility and hence equality by D206.
Sections 1–2 establish actual geometric information independently of
that equivalence. They give no comparison of the polynomial's 2-torsion
representation with a characteristic-zero summand of $B$. See
[D209](prym-d209.md) for a sufficient endomorphism condition and
the remaining mod-2 intersection.
