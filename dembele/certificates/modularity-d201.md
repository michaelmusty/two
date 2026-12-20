# Two modularity criteria for global identification

20 December 2026. D201. Keep $F,L,D,S,v$ and the weight convention
of [D200](dyadic-equality-d200.md). Fix the simple quotient of
$\operatorname{Gal}(L/F)$ from the degree-257 polynomial and the
natural representation $\bar r_L:G_F\to S$. We allow a single global
embedding of its coefficient field in $\overline{\mathbf F}_2$.

The results below use the lifting theorems cited in D200, including
EGPZ v2. They give two sufficient and necessary conditions. **The
existence required by either criterion is open for the polynomial.**
[D203](descent-d203.md) sharpens the second criterion for the
companions of section 3 to residual symmetry alone.

## 1. Weak modularity suffices

For $\bar r_L$ there exists a characteristic-zero lift $R$ of
determinant $\epsilon_2$, crystalline of weights $\{0,1\}$ at $v$
and unramified away from 2. In fact the set of such lifts up to
isomorphism is finite and nonempty. The local representation has the
order-three ordinary shape by [D193](field-d193.md#additional-consequences-in-the-projective-case).
Use the ordinary construction in [D200, section 3](dyadic-equality-d200.md#3-filling-the-hyperplane),
choose the crystalline components in section 4 and apply
[EGPZ, Theorem 4.2.1](https://arxiv.org/pdf/2606.25485v2#page=8)
as in section 5. Absolute irreducibility follows from the two
opposite unipotent subgroups, the global image is nonsolvable and
$F(\zeta_2)=F$. Every such $R$ is ordinary at $v$, since the simple
factor has a character of conductor 16 by D193 and D200 section 2
excludes nonordinary lifts.

The following are equivalent.

1. $L=D$.
2. $\bar r_L$ is the residue of a regular algebraic essentially
   self-dual cuspidal automorphic representation of $\mathrm{GL}_2$
   over $F$, with arbitrary weight and level.
3. For some finite solvable Galois totally real extension $F'/F$,
   possibly trivial, such a residual witness exists over $F'$ for
   $\bar r_L|_{G_{F'}}$. Even an isomorphism of the two projective
   residual representations suffices here.

**Proof.** In case 1 the simple quotient must be one of the two
modular ones. Automorphisms of $S$ change the natural representation
only by conjugacy and coefficient Frobenius, by
[D198, section 2](labels-d198.md#2-the-full-stabilizer-of-the-colors).
This proves 2 and hence 3.

In case 3 restriction preserves the full image $S$, since a solvable
quotient of $S$ is trivial. For a projective witness the scalar
discrepancy after conjugation is a finite character into
$\overline{\mathbf F}_2^\times$. Twist by the inverse Teichmüller
lift via class field theory. This retains regular algebraicity and
cuspidality and gives the required linear residual representation.

Apply [Thorne, Theorem 6.1](https://www.dpmms.cam.ac.uk/~jat58/p_equals_2.pdf#page=24)
to $R^\vee|_{G_{F'}}$. Its residue is self-dual, is absolutely
irreducible with nonsolvable image, and is nontrivial at real
conjugations by [D197, section 1](local-d197.md#1-exactly-two-real-roots)
and total reality of $F'$. The other hypotheses follow from the
construction of $R$ and the witness. Thus $R^\vee$ is automorphic
over $F'$. Its restriction is irreducible and the determinant supplies
the alternating polarization. Solvable descent
([Barnet-Lamb, Gee, Geraghty and Taylor, Lemma 2.2.2](https://arxiv.org/pdf/1010.2561#page=35))
gives automorphy over $F$.

As in [D200, section 5](dyadic-equality-d200.md#5-from-a-local-lift-to-a-level-one-form),
the resulting eigenform has parallel weight two, trivial central
character and level one. At the chosen prime above 31 the trace
modulo 2 has binary minimal polynomial $x^8+x^6+x^5+x^2+1$ by
[D198](labels-d198.md#4-comparison). Each of its roots occurs once
in the characteristic polynomial. The corresponding Hecke line has
Dembélé's system with that trace. Hence the simple fields coincide
by Chebotarev and Brauer–Nesbitt. Their conjugates coincide, proving 1.

The argument also shows that if the fields agree there is **exactly
one** such $R$ up to isomorphism for the fixed residual embedding.
All choices are forced onto the same eigenline by the same argument.

### Why two potential shortcuts leave a gap

[Thorne, Proposition 6.7](https://www.dpmms.cam.ac.uk/~jat58/p_equals_2.pdf#page=27)
already supplies a witness after a totally real Galois extension
disjoint from $L$. Its Galois group need not be solvable. Descent
in the preceding proof uses solvability.

Likewise a result over the real quadratic field $K=\mathbf Q(\sqrt2)$
alone cannot be applied directly to $\bar r_L$. Conjugation by a
generator of $\operatorname{Gal}(F/K)$ acts on the simple quotient
by a field automorphism of order four up to inner automorphism.
In particular the projective invariant $\operatorname{tr}^2/\det$
at 31 has degree eight over $\mathbf F_2$ and changes under conjugation.
Thus even the projective representation does not descend to $K$.
The obstruction persists after character twists. The
[oriented calculation](oriented-traces-d202.md) gives the action
in the specific ordering of the primes.

## 2. An alternative criterion at 89

Here is a way to use modularity over $\mathbf Q$. In this section
Frobenius is arithmetic and the cyclotomic character has weight $+1$.
Fix $\mathfrak q$ above 31 as in the [Hecke table](../data/computed/constituents.json),
index 1. Write $\sigma(\beta)=-\beta^3+3\beta$ for the generator of
$\operatorname{Gal}(F/\mathbf Q)$ used in that table.

It is necessary and sufficient for $L=D$ to have a continuous
two-dimensional 89-adic representation $V$ over $F$ with the following
properties.

* It is finitely ramified, unramified at $\mathfrak q$, of determinant
  $\epsilon_{89}$ and potentially Barsotti–Tate at all places over
  89, with labelled weights $\{0,1\}$.
* The traces of almost all Frobenii, including the one at
  $\mathfrak q$, are algebraic numbers in a common number field,
  integral at a chosen place over 2. Under one reduction at this place
  they agree with $\operatorname{tr}\bar r_L$.
* The traces of the semisimplified reduction $\bar V$ at 89 are
  invariant under conjugation by $\sigma$. At $\mathfrak q$ the
  residual trace is 54. In addition either $V$ is unramified away
  from 89, or all the residual traces lie in $\mathbf F_{89}$.

The almost-all condition allows a finite exceptional set. More
generally a set of primes of $F$ of Dirichlet density one suffices,
for example all degree-one primes outside a finite set. The residual
invariance condition is global. Testing 31 and 97 cannot establish it.

### Sufficiency

First $\bar V$ is absolutely irreducible. Otherwise write it as
the sum of two characters. We show that each would be valued in
$\mathbf F_{89}^\times$.

* If all residual traces are in $\mathbf F_{89}$, coefficient
  Frobenius permutes the characters by Brauer–Nesbitt. Their values
  at complex conjugation are $1,-1$, so it fixes each.
* For a companion unramified away from 89 this coefficient hypothesis
  can be dropped. Conjugation by $\sigma$ permutes the characters,
  so each is invariant under $\sigma^2$ and extends to $G_K$ for
  $K=\mathbf Q(\sqrt2)$ by cyclicity of $F/K$. Choose a fourth root
  of the character value on the fourth power of a lift of the
  generator to define such an extension. Its inertia at 2 has order
  dividing four, since it is trivial on inertia over $F$. At 89
  both completions of $K$ are $\mathbf Q_{89}$, since
  $25^2\equiv2\bmod89$. A residual character there is trivial on
  wild inertia and its image on tame inertia has order dividing 88
  by [local reciprocity](https://math.ucla.edu/~sharifi/notes/algnum-ch09.html).
  There is no other finite ramification. Its 88th power is therefore
  everywhere unramified, including at infinity. The Minkowski bound
  $\sqrt8/2<2$ gives class number one for $K$, so this power is
  trivial by [global class field theory](https://www.math.ucla.edu/~sharifi/notes/algnum-ch07.html).
  Restrict back to $F$ to obtain the assertion.

But the polynomial at $\mathfrak q$ has discriminant
$$
       54^2-4\cdot31\equiv33\pmod{89},\qquad 33^{44}\equiv-1\pmod{89}.
$$
It does not split over $\mathbf F_{89}$.

The restriction to $G_{F(\zeta_{89})}$ remains absolutely irreducible.
The quotient is cyclic of order 88 since $F$ is unramified at 89.
If the restriction were scalar then the full image would be abelian.
In the other reducible case the two invariant lines are permuted
transitively, by normality and irreducibility, so the permutation
character cuts out the unique quadratic subextension. Frobenius at
$\mathfrak q$ acts nontrivially on it since $31^{44}\equiv-1\bmod89$.
Swapping the two lines would give trace zero, contrary to 54.
In both steps 54 can be replaced by **any nonzero trace for which
the two roots of $X^2-tX+31$ do not both lie in $\mathbf F_{89}$**.

Trace invariance gives $\bar V^\sigma\simeq\bar V$ by
Brauer–Nesbitt. This suffices for an extension to $G_{\mathbf Q}$
since the quotient is cyclic. In detail, take a lift $s$ of
$\sigma$ and an intertwiner $A$ implementing conjugation by $s$.
Then $A^8\bar V(s^8)^{-1}$ is scalar by absolute irreducibility.
Rescale $A$ over $\overline{\mathbf F}_{89}$ to make the scalar 1.
The assignment $s\mapsto A$ now gives a continuous extension.
It is odd since all real conjugations already belong to $G_F$.

Apply [Serre modularity over $\mathbf Q$](https://www.math.ucla.edu/~shekhar/papers/results.pdf)
to the dual extension and use cyclic base change to $F$. The
characteristic-zero modular representation stays irreducible upon
restriction by residual irreducibility on $G_F$. Thus base change
is cuspidal and gives residual modularity of $\bar V^\vee$.
The restriction result above, $89\ge7$ and $88>4$ allow
[Barnet-Lamb, Gee and Geraghty, Theorem 6.1.11](https://arxiv.org/pdf/1006.0466#page=46)
to be applied to $V^\vee$, in their inverse-cyclotomic normalization.
This proves modularity over $F$. Passing to the 2-adic realization
using the specified coefficient embedding gives a witness for
$\bar r_L$ by the trace condition, Chebotarev and Brauer–Nesbitt.
Section 1 finishes the proof.

### Necessity and the choice of 89

Assume $L=D$. Take the level-one weight-two eigenform giving the
specified residue and let $a$ be its $T_{\mathfrak q}$-eigenvalue.
Write $g$ for the degree-16 irreducible factor over $\mathbf Q$ in
[D200, section 7](dyadic-equality-d200.md#7-reproducing-the-two-finite-calculations).
The coefficient field is exactly $H=\mathbf Q(a)$, where $g(a)=0$.
Indeed the eigenspace is a line and all the Hecke operators act on
it over $\mathbf Q(a)$. The degree-16 rational orbit is unique.
The degree-32 simple factor likewise accounts for a whole orbit,
leaving only nine dimensions. Galois conjugation of the base field
commutes with coefficient conjugation and hence preserves the unique
degree-16 orbit. Thus for some automorphism $\delta$ of $H$ the Hecke
traces satisfy $a_{\sigma\mathfrak p}=\delta(a_{\mathfrak p})$ for
all primes. One can see this by comparing the two eigencharacters on
the rational Hecke algebra. They differ by an embedding of $H$ whose
image is again $H$.

The [exact calculation](../pivot/theta/companion201.py) gives
$$
 \begin{aligned}
   g(X)\bmod89&=(X-54)^8 h(X),\\
   h(X)&=X^8+64X^7+35X^6+23X^5+47X^4+21X^3+79X^2+15X+15,\\
   g(54)&\equiv38\cdot89\pmod{89^2}.
 \end{aligned}
$$
Here $h$ is irreducible modulo 89. Lift the two relatively prime
factors over $\mathbf Z_{89}$. The first is Eisenstein after shifting
by 54, since the other factor evaluated there is a unit. Thus there
is exactly one prime of $H$ over 89 of residue degree one, with
ramification index eight. The other has residue degree eight and
ramification index one. This argument avoids an assumption about
the index of $\mathbf Z[a]$. The [record](../pivot/results/theta_d201/prime89.json)
contains all coefficients in ascending order.

Every automorphism of $H$ fixes the degree-one prime and acts
trivially on its residue field. At this prime the 89-adic member of
the eigenform's compatible system, in cyclotomic normalization,
meets the three conditions in section 2 by local-global compatibility
and the relation for $\delta$. This proves necessity.

## 3. What already exists on the polynomial side

For **every** $R$ of section 1 there are 89-adic companions satisfying
the first two bullets of section 2. We give the argument to isolate
the exact missing condition. In particular it does not require weak
modularity over $F$.

Apply [Thorne, Proposition 6.7](https://www.dpmms.cam.ac.uk/~jat58/p_equals_2.pdf#page=27)
to obtain residual modularity over a Galois totally real extension
$F'/F$ disjoint from $L$. The residual image there is unchanged.
Thorne's Theorem 6.1 gives modularity of $R^\vee|_{G_{F'}}$ using the
same real-place argument as before. For every intermediate $F_i$
with $\operatorname{Gal}(F'/F_i)$ solvable, solvable descent gives
modularity of $R^\vee|_{G_{F_i}}$. Each eigenform has parallel weight
two, trivial central character and level one, by local-global
compatibility for this restriction.

Now use the Brauer induction argument in the
[proof of Snowden, Proposition 9.2.1](https://arxiv.org/pdf/0905.4266#page=27).
We use the argument **after** achieving potential modularity by
Thorne, since Snowden's starting hypotheses on the residual prime
are different. Here are the details in our setting.

* Choose a common number field for the finitely many Hecke systems,
  with embeddings at 2 recovering the stated realizations, and
  include the roots of unity of order $[F':F]$. Fix any embedding
  at 89. Write $R_{i,\ell}$ for the two realizations over $F_i$,
  dualizing back to our convention, so $R_{i,2}=R|_{G_{F_i}}$.
* Write $1=\sum_i n_i\operatorname{Ind}_{H_i}^{\Gamma}\chi_i$ by
  Brauer induction, where $\Gamma=\operatorname{Gal}(F'/F)$,
  $H_i=\operatorname{Gal}(F'/F_i)$ are solvable, $\chi_i$ are
  linear characters and $n_i$ are integers. Allow repeated fields.
  Form the virtual representation
  $W_\ell=\sum_i n_i\operatorname{Ind}_{G_{F_i}}^{G_F}
  (R_{i,\ell}\otimes\chi_i)$ for $\ell=2,89$. The projection formula
  gives $W_2=R$.
* The two virtual characters have compatible Frobenius traces away
  from a finite set by the induction formula. Their self-pairings
  for the bilinear form $\dim\operatorname{Hom}$ on semisimple
  representations also agree. In fact Mackey's formula reduces the
  comparison to restrictions of conjugate summands over composita of
  intermediate fields. These restrictions remain absolutely
  irreducible because they are so over $F'$. At 2 this follows from
  the residual image. At 89 the restriction to $F'$ agrees after
  semisimplification with the irreducible 89-adic representation of
  the weight-two Hilbert eigenform over $F'$, by Frobenius comparison.
  The twists are trivial over $F'$. Thus each Mackey term is 0 or
  1 according to equality of the two systems of Frobenius traces,
  which is independent of the embedding.
* The self-pairing is therefore one. Since the virtual dimension is
  two, $W_{89}$ is the class of an actual irreducible representation
  $V$ of dimension two. By trace comparison its determinant is
  $\epsilon_{89}$, and $V|_{G_{F_i}}\simeq R_{i,89}$ for **every**
  solvable subgroup $H_i$ of $\Gamma$, including those outside the
  induction formula. Each finite local decomposition group in
  $\Gamma$ is solvable by the ramification filtration. Taking its
  fixed field realizes the given completion with local degree one.
  Thus $V$ is crystalline of weights $\{0,1\}$ at 89 and unramified
  elsewhere, including at $\mathfrak q$. Likewise the trace at
  $\mathfrak q$ agrees with that of $R$ via the local degree-one
  field. This supplies both of the first two bullets.

**What is missing.** For some lift and coefficient place above 89,
prove invariance of the residual traces under $\sigma$. The companions
just constructed are unramified away from 89 and crystalline at 89,
so [D203](descent-d203.md) removes the Frobenius test for them.
One sufficient approach
would be to realize a compatible system with base conjugation acting
through coefficient automorphisms, with a unique residue-degree-one
prime above 89. The calculation
of the degree-16 Hecke field establishes these features on the
modular side only. The potential modularity argument does not
identify the trace field of the polynomial's lifts. Neither the
exact dyadic comparison nor the oriented mod-2 traces supply that
identification.
