# Equality of the completions at 2

20 December 2026. D200. This argument uses the prescribed lifts theorem
of Emerton, Gee, Pan and Zhu (EGPZ, December 2026 preprint), Thorne's
automorphy lifting theorem and Dembélé's level-one Hecke computation.
The application of these results and the local argument below should
receive independent mathematical review.

Let $F=\mathbf Q(\zeta_{32})^+$, $v$ its unique dyadic place, $B=F_v$,
and $M/B$ the unramified cubic extension. Fix a place of
$\overline{\mathbf Q}$ over 2. Write $D$ for the Galois field of
[Dembélé, Corollary 3](https://arxiv.org/pdf/0811.4379#page=4) and
$L$ for the [splitting field of the degree-514 polynomial](field-d193.md).
Subscripts 2 denote completions inside the same algebraic closure of
$\mathbf Q_2$.

**Claim.** $D_2=L_2$. In particular Serre's upper bound is attained,

$$
  \mathrm{rd}(D)=2^{1518251/262144}=55.394388728\ldots,\qquad
  |\mathrm{disc}(D)|=2^{13041278786884950}.
$$

This conclusion concerns the full completions. It leaves open the
equality of the global fields and the identification of individual
local representations with specified coefficient embeddings.

The idea is to force a character of conductor 16. Without one, a
modular residual representation would have a nonordinary crystalline
lift at 2. Prescribing the component globally would then produce a
second level-one eigenform in a space where the first eigenvalue
at 31 is already simple.

## 1. A hyperplane in local cohomology

Put $\beta=\zeta_{32}+\zeta_{32}^{-1}$, so $v_M(\beta)=1$ and
$v_M(2)=8$. Write $C=\mathrm{Gal}(M/B)=\langle c\rangle$.
Use sufficiently large finite coefficients $E/\mathbf Q_2$ containing
all embeddings of $B$ and the unramified extension of degree eight,
with integers $\mathcal O$, uniformizer $\varpi$ and residue field $k$.
Enlarge these when needed. Here the cyclotomic character $\epsilon$
has weight **+1**.

For an unramified character $\bar\chi:G_B\to k^\times$ of order three
consider extensions

$$
  0\longrightarrow k(\bar\chi)\longrightarrow\bar r
  \longrightarrow k(\bar\chi^{-1})\longrightarrow0.
$$

With the end terms identified, the class lies in
$H=H^1(B,k(\bar\chi^2))$. Over $M$ the upper entry becomes an additive
map $u:G_M\to k$. Define $H_{\le14}$ by asking that every binary
functional on $u$ have conductor exponent at most 14 over $M$.
This condition is independent of the chosen identifications.

Restriction is an isomorphism onto the $C$-invariants in

$$
(M^\times/M^{\times2})\otimes_{\mathbf F_2} k(\bar\chi^2)
$$

by inflation-restriction, $|C|=3$ and Kummer theory. The twist selects
one of the two nontrivial eigenspaces. Neither valuation parity nor the
unramified quadratic line contributes. By
[the unit computation in D197, section 2](local-d197.md#2-the-full-local-character-space-in-the-projective-case),
the other graded pieces occur at odd unit depths $j=1,3,\ldots,15$
with conductor $17-j$. Each is the additive group of $\mathbf F_8$
with its Frobenius action. It contributes exactly one dimension to
each eigenvalue by the normal basis theorem. Exactness of taking
$C$-invariants now gives

$$
\dim_k H=8,\qquad \dim_k H_{\le14}=7 .
$$

In particular, outside this hyperplane at least one binary character
has conductor 16.

## 2. An obstruction from finite flat groups

Call a crystalline lift of labelled weights $`\{0,1\}`$ at all eight
embeddings and determinant $\epsilon$ ordinary if it has an unramified
one-dimensional quotient after extending coefficients. In the opposite
case its associated 2-divisible group and that group's Cartier dual
both have connected special fiber. Here are details of the integral
argument.

Forget coefficients in a stable lattice in the lift. This is the
Tate module of a 2-divisible group over $\mathcal O_B$. One can use
[Kisin's results as stated in Kim, Theorem 2.3, and Kim, Theorem 4.1](https://arxiv.org/pdf/1007.1904#page=5).
The height-one module of the lattice comes from a 2-divisible group,
and the Tate modules agree over the extension obtained by adjoining
compatible $2^n$-th roots of a uniformizer. Full faithfulness on
crystalline representations (Kisin, Corollary 2.1.14, also used in
[Kim, section 5.3](https://arxiv.org/pdf/1007.1904#page=13)) gives
the isomorphism over $B$.

A nonzero étale quotient of the group gives a nonzero unramified
quotient on rational Tate modules. Taking inertia coinvariants commutes
with forgetting coefficients, and an unramified quotient over $E$
has a quotient line after extending $E$. The same reasoning applies to
the Cartier dual since the rational representation is self-dual up to
the cyclotomic twist by its determinant. This proves the connectedness
assertion by the connected-étale sequence.

The reduction modulo $\varpi$ is a quotient of the lattice modulo 2.
Use schematic closures of generic subgroups and finite flat quotients
over the DVR to realize it as a finite flat subquotient of the
2-torsion. All such subquotients have connected special fiber and
connected dual special fiber. Indeed a connected finite group scheme
over the perfect residue field is local, and its subgroups and
quotients are connected. Apply this also to their duals.

Base change to $R=\mathcal O_M$. Take a nonzero binary functional
$\lambda:k\to\mathbf F_2$ on the subline of the residual extension.
On the generic fiber pull back to $\mathbf F_2\cdot 1$ in the
quotient line and divide by $\ker\lambda$ in the subline. The same
closure and quotient construction produces an extension of two
finite flat groups of rank two over $R$. Write $Q$ for the kernel.
The nonidentity generic point of the quotient is rational and extends
over $R$ by properness. Its preimage is a $Q$-torsor whose generic
character is $\lambda u$.

We give the rank-two calculation explicitly. A generator $x$ of the
augmentation ideal in the coordinate algebra of $Q$ satisfies

$$
x^2=ax,\qquad \Delta x=x\otimes1+1\otimes x-bx\otimes x,\qquad ab=2 .
$$

Indeed the ideal is free of rank one, the counit gives the displayed
form of the coproduct, and evaluating at the two nonidentity inputs
gives $2a-ba^2=0$ with $a\ne0$. Thus $1-bx$ defines a map
$Q\to\mu_2$ that is generically an isomorphism. If $b$ were a unit
the map would be an isomorphism over $R$, contradicting connectedness
of the special fiber of $Q^\vee$.

Pushing the torsor forward gives a $\mu_2$-torsor with equation
$z^2=w$ for a unit $w\in R^\times$ by flat Kummer theory and
$\mathrm{Pic}(R)=0$. Pull $z$ back to the original torsor
algebra. Its coaction is $z\mapsto z\otimes(1-bx)$, so modulo $b$
it descends to a scalar by faithfully flat descent for the torsor.
Write $z=d+by$ for $d\in R^\times$. Since $b\mid 2$, squaring gives
$w\equiv d^2\bmod b^2$ in the torsor algebra and hence in $R$ by
faithful flatness. Therefore $w/d^2$ belongs to $1+\beta^2R$.
The depth-two term can be removed by a square. This bounds the
conductor by 14 for every $\lambda u$, proving

$$
   \text{nonordinary crystalline lift}\quad\Longrightarrow\quad
   [\bar r]\in H_{\le14}.
$$

## 3. Filling the hyperplane

Let $\eta$ be the unramified Teichmüller lift of $\bar\chi$.
Choose one embedding $B\hookrightarrow E$ and let $\psi$ be the
corresponding Lubin–Tate character, with weight 1 at that embedding
and 0 at the other seven. It is crystalline and reduces to 1 since
the residue field of $B$ is $\mathbf F_2$. See also
[Diamond and Savitt, section 4](https://arxiv.org/pdf/1304.7649#page=25)
for the use of Lubin–Tate characters with labelled weights.

Take the following characters for the subline and quotient, respectively,

$$
A=\eta\epsilon\psi^{-1},\qquad J=\eta^{-1}\psi.
$$

Their product is $\epsilon$. For $T=\mathcal O(AJ^{-1})$ and
$V=T[1/2]$, the eight weights of $V$ are seven $+1$'s and one
$-1$. The [Bloch–Kato exponential sequence](https://www.math.u-bordeaux.fr/~dbenoua/Documents/p-adic-Hodge-final.pdf#page=118)
gives

$$
  \dim_E H^1_f(B,V)
   =\dim_E H^0(B,V)+\dim_E D_{\mathrm{dR}}(V)/\mathrm{Fil}^0=0+7.
$$

The finite classes are exactly those giving crystalline extensions
of $J$ by $A$, by tensoring with $J^{-1}$.

The character on $T/\varpi$ and its Tate dual are both nontrivial.
Thus $H^1(B,T)$ is torsion free, $H^2(B,T)=0$ by local duality,
and reduction identifies $H^1(B,T)/\varpi$ with $H$. In detail the
vanishing of residual invariants kills $\varpi$-torsion in $H^1$,
and the discrete dual in degree zero has no $\varpi$-torsion and
hence vanishes. The intersection with $H^1_f(B,V)$ is a saturated
rank-seven submodule. Its reductions therefore have dimension seven.

Every resulting extension is nonordinary. Neither constituent is
unramified, since both have some nonzero weights. Consequently
section 2 places all seven dimensions inside $H_{\le14}$, proving
equality. We have established the equivalence

$$
  [\bar r]\in H_{\le14}\quad\Longleftrightarrow\quad
  \bar r\text{ admits a nonordinary crystalline lift of the stated type}.
$$

The statement includes the split class. A lifted class gives a lift
of a chosen residual matrix representation by lifting a change of
basis if necessary.

We will also use the **ordinary** construction. Set $\psi=1$ instead.
All eight weights of the ratio are now $+1$, the finite subspace
has dimension eight, and the same saturation argument lifts every
class in $H$. This holds with any lift of the unramified character
through unramified characters. The ratio is always cyclotomic times
an unramified character with nontrivial reduction.

## 4. Prescribing a nonordinary component

EGPZ prescribes irreducible components, so existence of a local point
alone requires an additional argument. Work first with framed local
lifts of determinant $\epsilon$. In the semistable generic fiber of
the indicated Hodge type over $B$ itself, the crystalline locus is
a union of components. Its generic fiber is regular of pure dimension

$$
\dim\mathrm{SL}_2+[B:\mathbf Q_2]\dim\mathbf P^1=3+8=11
$$

by [Bellovin and Gee, Theorem 3.3.8 and the paragraph immediately before it](https://arxiv.org/pdf/1708.04885#page=33).
In particular distinct crystalline components are disjoint.

Here the ordinary locus is also a union of crystalline components.
To see this, choose a Frobenius lift $\gamma\in G_B$. Its residual
eigenvalues are distinct since $\bar\chi$ has order three.
Hensel factorization at $\gamma$ gives two ordered eigenlines in
the universal framed lift. For each ordering, requiring the selected
subline to be stable and the quotient to be unramified is closed.
Omit any ordering that fails on the residue. These two conditions
for the allowed orderings describe all ordinary points.

For each allowed ordering the resulting framed functor in the
unrestricted fixed-determinant space is formally smooth of relative
dimension 11. Indeed, in coordinates adapted to the residual line
one chooses

* the lifted stable line, with one parameter,
* the unramified quotient character, with one parameter,
* an extension cocycle, with nine parameters.

For clarity, the line has a unique graph coordinate. Use its normalized
generator and the fixed complementary vector as a basis. The determinant
then fixes the subcharacter. Lifting the upper cocycle through a small
extension is unobstructed since $H^2$ of the residual ratio vanishes
by local duality. The tangent space for this choice is $Z^1$ of the
ratio, of dimension $8+1$ since the coboundaries have dimension one.
The line is recovered from $\gamma$, so forgetting it adds no fibers.

All characteristic-zero points of this smooth locus are crystalline
of the required weights by the last paragraph of section 3, applied
to the appropriate ordering. The inclusion of generic fibers follows
by density of closed points in the reduced generic fiber of the
formal power series ring. This gives a closed irreducible subset of
dimension 11 in the crystalline generic fiber, hence a component.
It follows that the crystalline component through the mixed-weight
lift of section 3 is entirely nonordinary. Dualizing preserves all
the component assertions, with determinant and weights dualized.

## 5. From a local lift to a level-one form

Let $\bar r$ now be either one of Dembélé's global representations over
$F$. It has image $`S=\mathrm{SL}_2(\mathbf F_{256})`$, is absolutely
irreducible, and is unramified at every odd prime by
[Dembélé, Theorem 2](https://arxiv.org/pdf/0811.4379#page=3).
The local shape of section 1 follows from
[Proposition 4](https://arxiv.org/pdf/0811.4379#page=5).
Some real conjugation acts nontrivially on each representation. In
fact $D$ is totally complex by the real discriminant bound after
Proposition 4, so some real conjugation is nontrivial in at least
one factor. Conjugation over $\mathbf Q$ interchanges the factors
and carries real conjugations to real conjugations.

Suppose the class at $v$ is in $H_{\le14}$. Use sections 3 and 4
to choose a nonordinary crystalline component. Apply
[EGPZ v2, Definition 2.1.2 and Theorem 4.2.1](https://arxiv.org/pdf/2606.25485v2#page=8)
to the **dual** residual representation, with the dual component,
$`\Sigma=\{v\}`$, determinant $\epsilon^{-1}$ and semistability field
$B$ itself. EGPZ uses cyclotomic weight $-1$, so the dual has their
Hodge type $`\{0,1\}`$. Both oddness conditions hold, $F(\zeta_2)=F$
and the image is nonsolvable. We obtain a characteristic-zero lift
$R^\vee$ unramified away from 2, with $R$ crystalline nonordinary at
$v$ in our convention.

The dual residual representation is isomorphic to $\bar r$ by the
determinant pairing. It has a regular algebraic cuspidal modular
witness by construction. Equivalently one can lift the level-one
system through the finite torsion-free integral Hecke algebra on the
characteristic-zero space. The witness is essentially self-dual as
usual for $\mathrm{GL}_2$. Thus the irreducibility, image, real-place,
residual automorphy and local hypotheses of
[Thorne, Theorem 6.1](https://www.dpmms.cam.ac.uk/~jat58/p_equals_2.pdf#page=24)
all hold for $R^\vee$. This gives automorphy over $F$.

In Thorne's normalization the weights $`\{0,1\}`$ give parallel weight
two and the determinant $\epsilon^{-1}$ gives trivial central
character. Local-global compatibility, including monodromy at $v$,
gives level one. Indeed the representations away from 2 are unramified
and the crystalline representation at $v$ has unramified Weil–Deligne
representation with zero monodromy. See
[Skinner, equations (1) and (2) and Theorem 1](https://ems.press/content/serial-article-files/26055#page=2).
In particular the Hecke eigenvalue at $v$ is a nonunit. In weight two
the Frobenius polynomial has constant term 2 in the classical
normalization. A unit trace would give slopes 0 and 1, hence
ordinarity. Equivalently, in $D_{\mathrm{cris}}(R^\vee)$ the slope-zero
line would have Hodge number zero by weak admissibility and give
an unramified subcharacter, dual to an unramified quotient of $R$.

## 6. Simplicity at 31 and the conclusion

Fix one prime $\mathfrak q$ above 31. On the 57-dimensional level-one
parallel weight-two cusp space the reduced characteristic polynomial
of $T_{\mathfrak q}$ is

$$
x^{41}(x^8+x^4+x^3+x+1)(x^8+x^6+x^5+x^2+1)
$$

by [Dembélé, proof of Theorem 2](https://arxiv.org/pdf/0811.4379#page=3).
Our fixed residual system has a nonzero eigenvalue at $\mathfrak q$.
This value is forced for any modular lift in section 5 by compatibility
at $\mathfrak q$ and reduction of the trace. The convention for duals
does not change the residual trace since the determinant is 1 modulo 2.

Every nonzero root is simple even over $\bar{\mathbf F}_2$. The
characteristic-zero eigenvalues are integral, so exactly one, counted
with multiplicity, reduces to the specified root. Its eigenspace is a
line preserved by every Hecke operator. The known modular system on
this line has unit eigenvalue at $v$ by Dembélé's Proposition 4.
This contradicts the nonunit in section 5.

Thus **each** residual system has a binary character of conductor
16 over $M$. By [D199, section 1](identification-d199.md#1-a-local-inclusion-at-2)
the full character space of $D_2/M$ equals $\ker(1+c+c^2)$.
Indeed the powers of $\tau-1$, where $\tau\beta=\beta^3-3\beta$ and
$\tau$ fixes the unramified cubic subfield over $\mathbf Q_2$, take
a depth-one class through all eight odd depths. The cubic action
spans the two binary dimensions at each depth. This is exactly the
space of $L_2/M$ by D197, proving equality of completions. In either
field the absolute ramification index is $2^{19}$ and the residue
degree is 3. Both fields have the same global degree, are Galois and
are unramified at every odd prime. The discriminant assertions now
follow from [D197, section 3](local-d197.md#3-exact-exponent-in-the-projective-case).

In the distinct-field alternative of [D199, section 2](identification-d199.md),
**both** $LD/D$ and $LD/L$ would be everywhere unramified with group
$S^2$, with every prime above 2 split completely. Each field is totally
complex. Local equality alone does not exclude this alternative.

## 7. Reproducing the two finite calculations

Run `sage -python -B dyadic200.py` in `dembele/pivot/theta`.
The [script](../pivot/theta/dyadic200.py) checks the
[record](../pivot/results/theta_d200/local.json) against three saved
inputs, including their hashes. These checks cover the following
arithmetic independently of the lifting argument.

1. Use the raw level-one characteristic polynomial from
   [the level survey](../magma/58_levelraise_p2k.m) and the
   [norm-two Brandt matrix](../magma/72_stable_graph_brandt.m).
   Remove the Eisenstein eigenvalues 32 and 3. Over $\mathbf Q$,
   $T_{\mathfrak q}$ has multiplicity-one irreducible factors of
   degrees 32 and 16. On either rational summand the commuting $T_v$
   acts by an element of the corresponding number field. Thus the
   entire summand uses a single rational irreducible factor of $T_v$.
   Only the degree-eight factor of multiplicity four has room for
   32 dimensions. This exhausts it. The only remaining factor with
   room for 16 dimensions is $x^2-x-1$ of multiplicity eight.
   Exactly the degree-16 summand supplies the two octics modulo 2,
   so all its $T_v$-eigenvalues are units. This check needs no
   identification of bases between the two files.
2. Work in $\mathcal O_M/(\beta^{16})=\mathcal O_M/(4)$ with
   $t=\zeta_7+\zeta_7^{-1}$. The relations modulo four are
   $t^3+t^2-2t-1=0$ and $\beta^8+2=0$. Use generators
   $1+t^i\beta^j$ for $0\le i\lt3$ and $j$ odd below 16, removing
   even layers by squares. Truncation loses only the unramified
   line among unit square classes, which is $C$-trivial. Compute
   the action of $c:t\mapsto t^2-2$ and $\tau$ on all 24 basis
   elements. On the norm kernel the ranks of $(\tau-1)^i$ are
   $16-2i$ for $0\le i\le8$, and on one nontrivial eigenspace
   they are $8-i$. Each image equals the subspace of conductor
   at most $16-2i$, checked separately using its leading coordinates.

The [tests](../pivot/theta/test_200.py) also check products of every
pair of basis elements, squares, and generation from a single primitive
character. They do not verify the modularity or lifting theorems.
