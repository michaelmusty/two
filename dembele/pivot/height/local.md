# The mixed torsion function at 2 and 3

The [completed 112-digit experiment](mixed112.md#completed-comparison)
recovers the predicted odd parts for all three columns without
prescribing their factors. The exponents at 2 are 31, 34 and 37
for AA, AC and CC respectively.

For the [evaluation points A and C](mixed673.md) the corrected
calculation at 3 predicts theta intersection lengths **6 and 4**.
The corresponding pole bounds are $3^{24}$ for AA, $3^{20}$ for
AC and $3^{16}$ for CC. The first agrees with the actual
[D193 scale](../../certificates/field-d193.md#1-the-two-polynomials).
The interpretation for AC and CC depends on the hypotheses below.
In particular, summing the values on a line can lower a denominator.

With the [predicted multiplicities above 3](cover.md#implication-for-the-mixed-sum),
the ratio of AC to AA scales away from 2 becomes

$$
 \frac{3^{20}(q_Aq_C)^2}{3^{24}q_A^4}
 =\frac{(q_C/q_A)^2}{81}=0.18848187\ldots .
$$

A smaller scale than D193 therefore requires an exponent **at most
33** at 2 under these predictions. At 34 the ratio including 2
already exceeds one. For exponents 31, 33 and 34 the differences
of the scaled AA and AC still [separate the lines modulo 673](mixed673.md#which-combinations-separate-the-lines).
The fixed-line differences are 631, 276 and 27, respectively.
The recovered AC denominator is $1.5078549\ldots$ times the
AA denominator. Even combining the three recovered columns gives
no improvement over centering AA.

## Which lattice to use at 3

We use the notation of the [cover calculation](cover.md#the-trace-free-equations).
Here $K$ is the canonical divisor on the genus-16 base curve,
$D$ is A or C and $D'=K-D$. Let $R_2$ be the simple ramification
divisor and $R$ the reduced divisor over $B=B_3$. For
$D_Y=\pi^*D+2R$ the Serre dual class is $\pi^*D'+R_2$.
Use the smooth models over $\mathbf Z_{(3)}$ described in
[D181, section 6](../../certificates/good-reduction-proof-d181.md#6-the-prime-3).
Use closures of the horizontal divisors. The scheme-theoretic
fibre of the map above a base point has length three. The
specializations of the simple ramification points lie over the
distinct points of $Z+P$ in the table of D181. Thus the section
1 of $\pi_*\mathcal O_Y(R_2)$ stays nonzero in every fibre, even
at the common point of $Z$ and $B$. It gives a subbundle with
rank-two quotient $F$,

$$
 0\longrightarrow\mathcal O_C\longrightarrow
 \pi_*\mathcal O_Y(R_2)\longrightarrow F\longrightarrow0.
$$

Over the generic field the trace splitting identifies $F$ with
the trace-free summand in the earlier calculation. Over 3 the
projection using division by 3 needs to be replaced.

At the generic point of the special fibre, take $t=Z_{\rm cub}/G$
with $Z_{\rm cub}$ the cubic coordinate. Write $q$ for D181's
shifting quadric divided by $G$. Scale $G$ to be a unit at the
generic point. Then $t=q+3z$, and $1,z,z^2$ is a basis of the
étale algebra there. Its trace pairing is perfect. The coefficients
$a,b$ in $2t^3+3at+b=0$ satisfy

$$
 a\equiv q^2\bmod 3,\qquad b\equiv-2q^3-3a q\bmod 27 .
$$

Both follow by expanding the integral cubic in D181. The elements
$q,a,b$ are units. For a section represented by $v$ modulo the
constants, the coordinates $w=\mathrm{Tr}(tv)$ and
$u=\mathrm{Tr}((t^2+a)v)$ are well-defined since both multipliers
have trace zero. The lattice of integral pairs is the image of

$$
 \begin{pmatrix}
 q & 3 & 0\\
 q^2+a & 6q & 9
 \end{pmatrix}
$$

on the three trace coordinates of $v$ against $1,z,z^2$.
Eliminating the first column gives $u-(q^2+a)w/q$ divisible
by 9. This suffices too, since the last column supplies 9 and
$3(q^2-a)/q$ is a multiple of 9. Moreover

$$
 qb-2a(q^2+a)\equiv -(2q^2+a)(q^2+2a)\equiv0\bmod 9.
$$

In the common target coordinates $W=bw$ and $U=2au$ this says
**$U-W$ must be divisible by 9**. The horizontal equation
$U-W=\psi h$ therefore uses nine times the primitive third
space. A common multiplier moving all three spaces to the
canonical ring can be chosen to be a unit at the generic point.
On a smooth model with integral special fibre, a rational section
already regular horizontally extends precisely when it is integral
at this vertical generic point. This explains why the calculation
uses primitive lattices inside the canonical ring.

## What the calculation assumes

We use the characteristic-zero description of the horizontal
sections by the three spaces in [the earlier calculation](cover.md#the-three-common-spaces).
This includes the stated conditions on the index divisor of the
cubic basis. We assume that the [reconstructed spaces](cover.md#integer-reconstruction-and-checks)
for A and C are the intended rational spaces. Their reductions
were checked at 324 primes. No height bound for uniqueness of those
rational lifts has been established. The residue calculations
below are reproducible for the supplied inputs independently of
these hypotheses. Their geometric interpretation is conditional.

The intersection calculation uses the theta divisor with its
determinant-of-cohomology multiplicity. For a degree $g-1$ class
with no generic sections the length of the first cohomology over
the local base is its intersection length. Equivalently, one can
use the valuation of the determinant of a square presentation
by free modules. The sequence defining $F$, twisted by $D'$,
adds the lengths on the base and on $F$.

## Measuring the lengths

Choose two canonical sections $f,g$ with no common zero on the
special fibre. We check that $fH^0(3K)+gH^0(3K)=H^0(4K)$
after reduction, which suffices since $4K$ has no base points.
For $L=F(D')$ the pencil gives the sequence

$$
 0\longrightarrow L\longrightarrow L(K)^2
 \xrightarrow{(f,g)} L(2K)\longrightarrow0 .
$$

The first cohomology of $L(K)$ vanishes. Indeed the twist upstairs
has degree $63+90>126$, so vanishing on the special fibre and
then over the local base follows by duality and base change. The
quotient inherits the vanishing. The same argument works at twist
two. The map on global sections therefore gives a square
presentation of size 120. The [calculation](local_pencil.m) can
take the elementary divisors of the map into the ambient free
module, since its target kernel is saturated.

The [base calculation](local_base.m) uses $D$ by duality. It
represents the 30 sections of $D+K$ inside $3K$. For A multiply by
a section $t$ of $K-2P$ and require $v r$ to lie in
$tH^0(3K-Z)$ for further $r$ in $H^0(K-2P)$. For C intersect
the conditions of vanishing through $Z$, $3B$ and $P$ in
characteristic zero, then take the primitive lattice. In both
cases the dimensions reach the value given by Riemann–Roch.
The pencil now gives a map from 60 sections into $4K$. Both
base contributions at 3 vanish. Also $H^0(K-3B)=0$ modulo 3,
by a rank-16 check after multiplying by every quadratic monomial.
Thus the base classes cannot coincide there, since
$D_A-D_C=-K+3B+3P$.

For the cover, the inputs are three row spaces of ranks 20, 40
and 29 in $4K$ at each point. Multiplying by the 16 canonical
sections and taking primitive spans increases each rank by 30
per twist. The two twists require $5K$ and $6K$. We build their
multiplication tables using the same pencil. The classes of
$f u+g v$ in the next degree are pairs modulo the relations
$(-g r,f r)$. The program checks all commutations of the 16
multiplication maps, the dimensions and surjectivity. At 3
all six product spaces at each twist already have full rank
after reduction.

At twist one take the kernel of the sum map on the three spaces
with the last multiplied by $3^e$. It has rank 60. Multiply
its basis by $f$ and $g$ and use coordinates at twist two, where
the kernel has rank 120. The positive valuations of the elementary
divisors of this last map give the following [results](../results/height/local/check.log).
The rows with $e=0,1$ are controls for the correction.

| $e$ | A, valuations | A, sum | C, valuations | C, sum |
|---:|---|---:|---|---:|
| 0 | fourteen 1s, two 2s | 18 | sixteen 1s | 16 |
| 1 | two 1s | 2 | none | 0 |
| 2 | two 1s, two 2s | 6 | four 1s | 4 |

As a numerical cross-check, for $e=2$ the indices of the three
sum maps at twists 0, 1 and 2 have valuations $(92,86,86)$ for
A and $(90,86,86)$ for C. The alternating sums with weights
$(1,-2,1)$ agree with the pencil. The [normalized Weil bound](../../certificates/theta-proposal-d186.md#1-normalize-before-summing)
allows four times the intersection length for a square and twice
each length for a mixed product. Summing on a line preserves
these upper bounds on pole orders.

## Controls and limitations at 2

At 7 both points have a base contribution of one and only C
has a further one on the cover. At 29 the index valuations on
the cover stay $(5,5,5)$ for both points. The pencil gives zero
on the cover, with a base contribution of one for C. This is
consistent with the earlier working products above 3.

At 2 the uncorrected calculation gives pencil sums 68 and 84,
whereas the two alternating sums are 60 and 74. Even the
multiplication spaces need saturation. The good-reduction
argument at 3 does not apply there. **We do not use these
numbers as dyadic pole orders.** The observed exponent 34 comes
from the recovered AC sum. It does not determine the individual
pole orders.
The [exact tests for D190](torsion.md) concern different
functions.

## Replay on Châtelet

Use Magma V2.30-1 and Python 3.10 or later in `dembele/pivot`.
The [driver](local_check.py) reads the [six reduced matrices](../results/height/local/rows.txt.gz)
with rows in order A then C, three spaces per point. Entries
are reduced modulo $2^{29}3^{21}7^7 29^7$. The two runs use
different pencil choices and precisions $(24,29)$ at 2, $(16,21)$
at 3 and $(5,7)$ at 7 and 29. Each division by $p$ in the
saturation loses a digit. We verify the relations at the remaining
precision and require all reported elementary divisors to be
visible strictly inside it.

```bash
src=$PWD
work=$(mktemp -d)
cp results/C_model_good_at_odd_primes.m "$work/exact_lists.m"
echo 'cx_A:=[]; cx_P:=[]; cx_exps4:=[]; cx_exps7:=[]; cx_j:=0;' > "$work/cx_in.m"
(cd "$work" && DMAX=4 OUT=ring4.m magma -b "$src/37_integral_ring.m" > build.log)
sha256sum -c results/height/local/inputs.sha256
python3 -B height/local_check.py "$work/ring4.m" > "$work/check.log"
cmp "$work/check.log" results/height/local/check.log
```

If `ring4.m` is already available, skip the ring build. To compare
the supplied residues with a [full lift](cover.md#replay-on-châtelet),
add `--lifts "$work/samples"` with the path to the six original
`lift-i-j.txt` files.
