# Choosing evaluation points on the cubic cover

21 December 2026. **A remains first in this denominator comparison.**
The base-curve test considered 57 divisors. We tested seven choices
and their Serre duals on the cover. The product of the predicted
factors above 3 is smallest for A, then C, then the dual of F. The
third product is 214.21 times the first.

The main gain is a way to test a point on the cover before evaluating
the 3,855 torsion representatives. The [rank checks](#direct-checks-at-18-primes)
successfully distinguish every point from its dual. The product
estimates possible denominators. Actual pole orders, the factors at
2 and 3, cancellation in a sum and its complex size remain open.

## Results

Use the [notation of the trace calculation](cover.md#the-trace-free-equations)
on the genus-16 curve. In particular $K$ is the canonical divisor,
$P=P_{32}$, $Z=D_{17}$ and $B=B_3$. Write $D$ for an evaluation
point on the base. The label `s` appended to a name means $K-D$.
The name B in the first column refers to the earlier evaluation
point. The divisor $B$ in the formulas has degree nine.

For each name let $b_D$ be its base determinant with factors of 2
and 3 removed. Write $d_D$ for the cover index and $d_0$ for the
common index of the [first cover experiment](cover.md#integer-reconstruction-and-checks).
All 14 indices are exactly divisible by $d_0$. Let $c_D$ be the
quotient with factors of 2 and 3 removed. The last two columns give
the bit lengths of $q_D=b_D c_D$ for the point and its dual.
They have the same base determinant by duality.

| Name | $D$ | $b_D$ | Bits for $D$ | Bits for $K-D$ |
|---|---|---:|---:|---:|
| A | $K-Z+2P$ | 8753435369 | 81 | 97 |
| B | $K-2B+3P$ | 7327328888441 | 134 | 160 |
| C | $2K-Z-3B-P$ | 2344829249 | 83 | 94 |
| D | $2K-2Z-B-2P$ | 22309958549 | 114 | 97 |
| F | $4K-4Z-4B-P$ | 2354243563 | 90 | 89 |
| G | $2K-5B$ | 94638627571769 | 130 | 161 |
| H | $4K-3Z-6B$ | 1294451400524065 | 129 | 154 |

The [exact integers](../results/height/survey/indices.json) are
hexadecimal. The [short calculation](survey.py) checks the ratios
and prints the full ordering. For the first three the products are

| Point | $c_D$ | $q_D$ |
|---|---:|---:|
| A | 199336435967633 | 1744878608929482441411577 |
| C | 2907577446575137 | 6817772640462116113782113 |
| Fs | 158766704841131933 | 373775492890955790898997279 |

Under the [pole-order assumptions](cover.md#implication-for-the-mixed-sum)
a mixed product with A would need a scale relative to AA of
$(q_D/q_A)^2$ away from 2 and 3. This gives about 15.27 for C
and 45,887 for Fs. The degree-17 control shows why a scale alone
cannot decide the length of the primitive integral generator.
The [mixed sum AC](mixed673.md) remains a candidate if there is
a reason to expect substantial cancellation.

## Base determinants

The [base scan](survey_base.m) considers every divisor

$$
 dK-aZ-bB-eE-jP,\qquad j=30d-15-17a-9b-18e
$$

with $2\le d\le4$, $0\le a\le4$, $0\le b\le8$, $0\le e\le1$
and $0\le j\le24$. Here $E$ is the [degree-18 divisor](../../certificates/cm-frame-rational-double-cover.md)
in the denominator quadric of the double cover. The
[57 rows](../results/height/survey/base.txt) contain $d,a,b,e,j$
and the part of the determinant prime to 6. The five smallest
are C, F, D, G and H. The next determinant already takes 134 bits.
We took all five forward and added the earlier
[A and B controls](functions17.md#screening-base-points-with-jets).
This is a bounded survey. It does not exhaust rational points of
the Picard variety.

Use the integral canonical ring through degree four in the
odd-prime model. For a marked divisor of degree $h$, compute
saturated spaces of forms through each multiple by products and
division by linear coordinates. Division here keeps a form precisely
when every coordinate times it lies in the given higher space.
The Veronese ratios give the quadrics through $E$. We check the
ranks at each step. In degree $d$ the space vanishing through
the $i$th multiple has codimension $ih$ in dimension $30d-15$.
Use its primitive integer annihilator for the block of restrictions.

For $P$, extend the [primitive tangent calculation](base_jets.m)
to 24 coefficients. A right inverse on the two tangent vectors
fixes the freedom in higher coefficients. The series is checked on
the quadrics by the recurrence. For higher degrees solve for
the series on an independent set of products, then check every
multiplication by a coordinate. Only powers of 2 occur in the
denominators. Adjoin the first $j$ jet functionals to the other
blocks and take the absolute determinant after removing 2 and 3.

G needs care. The characteristic-zero space $H^0(2K-5B)$ has
dimension zero, so its saturated annihilator alone gives the
identity lattice. That procedure loses the desired index. Instead
map quadrics by multiplication with each of the 16 coordinates
to copies of $H^0(3K)/H^0(3K-5B)$ and take the gcd of the maximal
minors of this rank-45 map. Its part prime to 6 is
$17\cdot23\cdot242042525759$.

These are exact integer tests in the chosen model. Interpreting
the primes as theta intersections also requires the restriction
lattices and divisors to specialize correctly. Collisions between
marked divisors or loss of rank within one block can affect this
interpretation. We use the results for screening.

## Reusing the common spaces

The [three spaces](cover.md#the-three-common-spaces) $V_i$ have
dimensions 36, 56 and 45 inside $H^0(4K)$. Keep their integer
bases from the earlier reconstruction. A new point only changes
the residual divisor $J_D$ of degree 16. For the seven listed
forms of $D$ its class is

$$
4K-T_D=(3+d)K-(4+a)Z-(1+b)B-(12+j)P.
$$

For a dual replace $(d,a,b,j)$ by $(1-d,-a,-b,-j)$. A negative
coefficient in the list of conditions at $B$ is handled using
the residual divisor of a section through $B$.

The [projection](survey_project.m) constructs a section $c$ of
$4K-T_D$ and the 31-dimensional space of that class plus $K$.
The first space has dimension one at every sample. For a section
$r$ of the second space, require that $vr/c$ be a section of
$5K$. This contains all $v$ vanishing on $J_D$. We check dimension
89 and then require the intersections with $V_i$ to have dimensions
20, 40 and 29. These are the dimensions for the full sum of the
two vanishing divisors. An overlap can enlarge the intersection,
which is why the dimension checks matter.

We write each subspace in the basis of $V_i$. The pivot columns
are an identity matrix, leaving just 16 columns per space to store.
At the same 324 sample primes as before we computed the 14 choices
with 405 coefficients. We repeated positions 1, 304, 305 and 324
with 741 coefficients and a different seed. All four outputs agree
byte for byte. Each sample tests that its combined matrix has rank 89.

The [integer step](survey_index.m) reuses the known A and C bases
and checks their reductions. For the other 12 choices it uses the
first 304 primes with the [same reconstruction method](cover.md#integer-reconstruction-and-checks).
All 42 row spaces pass at every prime, including the last 20 reserved
for testing. The indices come from Hermite normal form. Agreement
at these primes gives strong evidence for the lifts. We have no
general height bound certifying their uniqueness over the rationals.

## Direct checks at 18 primes

The [independent test](survey_direct.py) reconstructs the three
common spaces directly from the cubic forms, with no integer lifts
or sample matrices. In the notation of the [trace-free equations](cover.md#the-trace-free-equations),
the [Magma code](survey_direct.m) uses the images

$$
 b H^0(4K-3D_0-B),\quad
 a H^0(4K-2D_0-B),\quad
 \psi H^0(4K-3D_0-2B+E).
$$

Here $a,b$ denote cubic coefficients. Divide out the auxiliary
quadric through $E$ while preserving the imposed zeros.
These three spaces span all 105 coordinates at each test prime.

At 31 a simple intersection for As gave an extra dimension.
To keep the vanishing multiplicities, take $v$ inside $V_i$ and
require $vr/c$ to lie in $H^0(5K-F_i)$, retaining the original
zeros $F_i$. The code obtains that space by multiplying $V_i$
by linear coordinates and checking its dimension. This recovers
the required ranks even if the two divisors meet.

We took the largest prime factor of $c_D$ for each of the 14
choices, the other two factors for A, and the controls 31 and 673.
The [rank matrix](../results/height/survey/direct.txt) contains all
252 comparisons. Both controls give rank 89 in every column.
Each of the other 16 rows has exactly one entry of rank 88, in
the predicted column. This tests selected primes. It leaves the
multiplicities and the [problem at 29](cover.md#the-finite-tests)
open.

## Replay on Châtelet

Use Python 3.10 or later and Magma V2.30-1 from `dembele/pivot`.
The short check requires only Python and repository files.

```sh
sha256sum -c results/height/survey/inputs.sha256
python3 -B height/survey.py
```

For the direct rank checks, which need no previous working directory,
run

```sh
python3 -B height/survey_direct.py --jobs 12
```

For the full survey first run the [cover replay](cover.md#replay-on-châtelet)
through the indices. Keep its `work` variable. The following command
reuses its ring and lifted bases. The dedicated directory stores
about 52 MiB of restartable modular samples.

```sh
python3 -B height/survey.py --ring "$work/ring4.m" --lifts "$work/samples" \
    --work "$work/survey" --jobs 16
```

A fresh directory recomputes every sample. Reusing a directory
checks the digest of its samples before the integer reconstruction.
The replay compares the base determinants and all 14 indices with
the recorded data.
