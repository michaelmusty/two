# Testing the projective action and the Hecke constituent

20 December 2026. D194. Read the [field proof](field-d193.md) first.
This note records the original alternatives. The later
[cubic identity](group-d196.md) proves the projective case and
[D198](labels-d198.md) certifies the labels and all 44 trace comparisons.

Let $K=\mathbf Q(\sqrt2)$ and $F=\mathbf Q(\zeta_{32})^+$.
The remaining alternatives for the group of the degree-257 polynomial
over $K$ are $`\mathrm{PSL}_2(256)\rtimes C_4`$ and $`A_{257}`$.
The experimental results below support the projective group and
Dembélé's constituent b. Section 4 gives a sufficient condition for
excluding $A_{257}$ and explains the missing step.

## 1. Comparing orders at 22 rational primes

[Script 01](../pivot/01_frobenius_order_scan.m) computed mod-2 Hecke
eigenvalue minimal polynomials and Frobenius orders independently
of this polynomial. The two labels a and b are fixed by the
degree-eight factors at the first prime above 31. The
[survey](../pivot/results/frobenius_order_scan_raw.txt) supplies
generators for 21 chosen primes of $F$. The [constituent table](../data/computed/constituents.json)
also gives 31 and a check at 97. See
[Dembélé, Theorem 2 and Table 1](https://arxiv.org/pdf/0811.4379#page=4).

For each generator $g(\beta)$ use the gcd with
$\beta^8-8\beta^6+20\beta^4-16\beta^2+2$ modulo the rational prime.
Check irreducibility and the recorded norm. Reduce
$\sqrt2=\beta^4-4\beta^2+2$ in this quotient. This fixes the choice
of prime of $K$ before comparing outcomes. Every rational prime
here splits in $K$. Factor the scaled polynomial of D193 at that
prime and its conjugate, check squarefreeness, and raise the
permutations to the residue degree of the chosen prime over $K$.
In particular use the fourth power at 7 and the square at 17 and 47.

For the projective action, order 257 means one 257-cycle and each
nontrivial order $e\mid255$ gives two fixed points and $255/e$
cycles of length $e$. A nonidentity unipotent has one fixed point
and 128 transpositions. The trace-zero Hecke value alone does not
separate identity and unipotent. At 7 the observed action chooses
the latter.

[All 44 reductions](../pivot/results/theta_d193/frobenius.json)
match the orders with **b at the chosen prime and a at its conjugate**.
The same assignment works throughout. At the six rational primes
with equal orders this particular test cannot distinguish the two.

## 2. A prediction from the labels at 673

Use the scaled integral roots $\alpha_z$ of $f$, with labels
$z\in\mathbf P^1(k)$, $k=\mathbf F_{256}$ in the script-12 mask
convention. This is a proposed labeling, supplied by the
[D188 partition](grouping-d188.md). In the basis of slopes 132 and
203 the old exponent $r=\log_\gamma y-16\log_\gamma x$ corresponds
to projective slope $y^{16}/x=\gamma^{16r}$. The two fixed labels
are zero and infinity. The other labels are rotated by $t^{-2}$,
where $t$ has mask 2 and order 17. This determines a labeling in
the unramified degree-17 algebra at 673. The [calculation](../pivot/theta/cross194.py)
checks distinctness modulo 673 and the product against the exact
polynomial through all 512 digits. The embedding of $K$ takes
$\sqrt2$ to 283 modulo 673.

For four distinct labels, move the first two to zero and infinity
and take the ratio of the remaining coordinates. Reordering the
four labels replaces this ratio $r$ by an element of its orbit
under inversion and $r\mapsto1+r$. There are 43 unordered ratio
classes, one of size two and 42 of size six. Write

```math
 T_C=\sum_{\{a,b,c,d\}\,:\,\mathrm{class}(a,b,c,d)\in C}
 \alpha_a\alpha_b\alpha_c\alpha_d .
```

For the predicted action on these labels, the classes must be
merged under fourth powering, giving 15 sums in $\mathcal O_K$.
The full set of 43 unmerged classes only needs to be computed
once.

To evaluate the sums, use the 15 moving label orbits in order.
Every 4-set contains a moving label and has orbit size 17. On the
first moving orbit met by the set, rotate one of its $k_0$ labels
to the representative. Weight each resulting set by $12/k_0$.
Precompute the product for every pair and sum by class before taking
the trace with the other pair. At the end divide by 12, a unit at
673. The script checks the combinatorial count in each class and
the sum against the fourth coefficient after the leading term.
It uses all $\binom{257}{4}$ sets.

If a sum is in $K$ then it is integral there. Each root in either
complex embedding has absolute value less than $2^{408}$ by the
coefficient bound in D193 and the geometric series. Thus both
integer coordinates of a sum in $K$ have absolute value below
$2^{1660}$. The [D188 uniqueness argument](grouping-d188.md#what-the-uniqueness-test-proves)
at 384 digits permits 1,802 bits. Repeat at 448 and check the
candidate through 512 digits. These are overlapping checks at one
prime.

| Merging by the indicated map | Sums with candidates | Total |
| --- | ---: | ---: |
| $r\mapsto r^2$ | 8 | 8 |
| $r\mapsto r^4$ | 15 | 15 |
| $r\mapsto r^{16}$ | 3 | 27 |
| No merging | 3 | 43 |

The 15 candidates are distinct, with coordinates of at most 1,619
bits. The [results](../pivot/results/theta_d194/quartics.json)
contain the individual residues and the candidate pairs in the
basis $1,\sqrt2$. A failed test excludes membership in $K$ for
that labeled sum, by the height bound. A successful fit determines
the only possible value **if** the sum belongs to $K$.

## 3. Recovering trace polynomials at other primes

Use the 15 fixed candidates at every survey place whose factor
degrees give a 255- or 257-cycle. No trace is needed to choose
between labelings. These primes split completely in $F$. In the
projective case Frobenius over $F$ belongs to $\mathrm{PSL}_2(k)$.

* For order 255 label the moving orbit by powers of $\gamma$.
  A Frobenius step of size $m$ in the exponents acts by multiplication
  by $\gamma^m$. Order the two fixed roots by residue. Reversing this
  convention replaces $m$ by $-m$ via coordinate inversion.
* For order 257 start at infinity on the orbit of $z\mapsto1/(z+t)$
  for a mask $t$ giving a full cycle. Try steps $m$ prime to 257.
  The points can start at any conjugate since rotating the cycle
  acts projectively.

In each case there are 32 speeds up to fourth powering with these
conventions. For a split torus, the trace of a determinant-one
matrix acting by $z\mapsto\gamma^m z$ is the square root of
$\gamma^m+\gamma^{-m}$. Squaring preserves its minimal polynomial
over $\mathbf F_2$. For the nonsplit torus use the trace recurrence
$u_0=0,u_1=t,u_{i+2}=tu_{i+1}+u_i$.

[The matching script](../pivot/theta/match194.py) groups sets under
cyclic rotation, using the least circular gap sequence. A set with
a stabilizer of order three requires division of its trace by three.
Write $w$ for a root of the large irreducible factor and $w_i$ for
the successive conjugates, followed by any fixed roots. The
calculation forms $\mathrm{Tr}(w w_i w_j w_k)$ using the
matrix of power basis coordinates and the Hankel matrix of
$\mathrm{Tr}(w w_i w^d)$. The matrix products and bin sums
have nonnegative integer terms and stay below $2^{53}$ between
modular reductions. The fourth coefficient checks the total again.
[Tests](../pivot/theta/test_194.py) compare sample entries at both
places over 31 by direct finite field multiplication and traces.

**At each of 28 prime ideals over 18 rational primes exactly one
of the 32 speeds matches all 15 predicted residues.** The minimal
polynomial of the resulting trace matches the Hecke data in every
case, including places where both constituents have the same order.
There are 12 split-torus and 16 nonsplit-torus tests. The check at
673 uses the conjugate place, with root 390. The
[matches](../pivot/results/theta_d194/matches.json) give the speeds,
residues and minimal polynomial masks. This compares traces up to
binary field automorphism. It does not fix an absolute generator of
the Hecke field.

## 4. A sufficient exact test against the alternating group

Let $U$ be the sum for the exceptional unordered class represented
by mask 52, the two roots of $r^2+r+1=0$ in $k$. Use any fixed
labeling, for example the one specified by the lifts at 673.

**If $U\in K$, then $G\ne A_{257}$.** To prove it, suppose the
contrary. In a complex embedding let $U(\sigma)$ denote the same
expression with the roots permuted by $\sigma$. Membership in $K$
makes $U(\sigma)=U$ for every even permutation. The average of
$|U(\sigma)-U|^2$ over even permutations equals its average over
all permutations. Indeed each expanded summand depends on the
images of at most eight labels. Interchanging two unused labels
pairs the even and odd contributions. The average is zero, forcing
$U(\sigma)=U$ for every permutation.

Now take the alternating difference over independently swapping
the entries of the four disjoint pairs

$$
(\infty,2),\qquad(0,3),\qquad(1,4),\qquad(52,5)
$$

in mask notation. A contributing monomial must contain exactly
one member of each pair. Among the sixteen choices only
$(\infty,0,1,52)$ belongs to the exceptional class, as checked by
[direct enumeration](../pivot/theta/test_194.py). The difference
is the product of the four corresponding differences of roots,
which is nonzero. This contradicts constancy.

Thus it would suffice to prove the exact equality with the
candidate at `orbits["2"]` with `labels = [52]` in
[quartics.json](../pivot/results/theta_d194/quartics.json).
The height bound on elements of $K$ cannot be applied to the
difference as if its membership in $K$ were already known. Neither
the local fit nor the checks at 28 places resolve this issue.

## 5. What would identify the field

In the projective case the fixed field of the simple subgroup is
$F$ by D193. Its faithful two-dimensional representation over
$\mathbf F_{256}$ would be unramified outside 2 and have the
[ordinary local shape](field-d193.md#additional-consequences-in-the-projective-case).
If it is realized by a parallel-weight-two, level-one mod-2 Hilbert
cuspidal eigenform over $F$, the two nonzero irreducible constituents
of [Dembélé's computation](https://arxiv.org/pdf/0811.4379#page=3)
are the possibilities up to coefficient automorphism. The order
at the chosen prime over 31 selects b. The normal closure over
$\mathbf Q$ would then be Dembélé's field. That modularity input
is an additional hypothesis. Neither the group structure alone nor
agreement at finitely many primes gives this identification.

## 6. A degree-4112 factor test

Under the dichotomy of D193 the following criterion is exact.

**The projective case holds if and only if $f$ has a monic factor
of degree 17 over some extension of $K$ of degree at most 4112.**

To see this, take the images of $\mathbf P^1(\mathbf F_{16})$
under $`\mathrm{PGL}_2(\mathbf F_{256})`$. Every triple of distinct
points lies on a unique such subline. Indeed the projective
transformation normalizing the ordered triple to $\infty,0,1$ is
unique, and triples on the standard subline can be normalized over
$\mathbf F_{16}$. Thus the number of sublines is
$\binom{257}{3}/\binom{17}{3}=4112$. Every point lies on 272 and
each pair on 17. The field automorphisms preserve the family. In the
projective case the subgroup stabilizing a subline has index 4112
and fixes the product of the 17 linear factors belonging to it.

Conversely the coefficient field of any monic degree-17 factor
lies in the splitting field, even when the proposed extension does
not. Its degree equals the size of the orbit of the subset of roots,
since the polynomial is separable. The alternating group is transitive
on all 17-subsets, giving degree
$\binom{257}{17}=152367009512925568575337200$. This proves the criterion.

### Testing a candidate generator

With the proposed labeling from section 2, write

$$
 b_D=\sum_{z\in D}\alpha_z,\qquad
 g(Y)=\prod_{D\ \mathrm{subline}}(Y-b_D).
$$

The [pilot calculation](../pivot/theta/sublines194.py) generates the
272 sublines through infinity using affine lines over $\mathbf F_{16}$,
then inverts and translates to obtain the rest. It checks the incidence
of every triple. The [saved results](../pivot/results/theta_d194/sublines.json)
give **4112 distinct sums modulo 673**, with 15 fixed by Frobenius
and 241 orbits of size 17. Consequently, if this family is Galois
invariant in the proposed projective labeling, any one sum generates
the desired extension and $g$ is irreducible in $K[Y]$.

Using Newton identities on the first five power sums gives candidate
coefficients below the leading term with respective maximum coordinate
bit lengths 415, 828, 1241, 1654 and 2066. Reconstructions at 480
and 496 digits agree through all 512 digits. The first three are
forced by the incidence counts. The [test](../pivot/theta/test_194.py)
checks those formulas exactly and checks the fourth power sum against
the quartics of section 2. Four distinct labels lie on one subline
precisely when the cross ratio lies in $\mathbf F_{16}$.

### What a full calculation would require

If $g$ is defined over $K$, its coefficients are integral. In either
complex embedding, each coefficient is bounded by
$(1+17\cdot 2^{408})^{4112}\lt2^{1698256}$. This also bounds the
coordinates in the basis $1,\sqrt2$. A sufficient precision for
**uniqueness** is 362,000 base-673 digits. For two distinct candidates
with the same residue the norm of their difference would be a
nonzero multiple of $673^{362000}$ with absolute value less than
$2^{2\cdot1698256+4}\lt673^{362000}$.

This is a conservative bound. The squarefree reduction allows
lifting the roots directly from $f$ without a new geometric run.
A proof still needs an exact factorization check. For example,
construct a monic degree-4112 candidate $g$ and verify that a monic
degree-17 polynomial divides $f$ over $K[Y]/(g)$. Specializing at
any root of $g$ would suffice, even without first proving
irreducibility of $g$. The pilot computes only five coefficients
and does not certify this divisibility.
