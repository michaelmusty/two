# Shorter equations for the degree-514 root field

## The search for the canonical polynomial

The [first six passes modulo the quadratic subfield](projected.md)
and [six further passes](followup.md) lowered the best known $T_2$
by 21.78% in all. The [latest improvement](followup.md#projected-passes-ten-through-twelve)
came from column 6 of pass twelve. Each file contains the absolute
polynomial and a map to the original field. Coefficient lengths
are in bits.

| Choice | $T_2$ rounded | Largest coefficient | Total |
|---|---:|---:|---:|
| [Lowest $T_2$ found](../results/height/projected/pass12/centered.json) | 7,959,069 | 3,377 | 935,256 |
| [Smallest total below the pass-eight record](../results/height/projected/pass12/total.json) | 7,979,293 | 3,384 | 935,143 |
| [Lowest $T_2$ in this family at 3,360 bits](../results/height/projected/pass12/budget.json) | 8,169,531 | 3,360 | 940,790 |
| [Smallest maximum absolute coefficient in this family](../results/height/projected/pass12/height.json) | 8,192,145 | 3,360 | 940,261 |

The first row minimizes $T_2$ over the integral generators in the
[spans of all 28,694,100 pairs](followup.md#pair-comparison-through-pass-twelve)
of 7,576 classes through pass twelve, allowing coefficients and translations in
$K=\mathbf Q(\sqrt2)$. The other rows optimize coefficient lengths
within the affine family of this generator. The paper continues to use D193.

[D220](canonical220.md) proves that the minimum is below **2,920**
and every coefficient of the canonical polynomial has at most **752 bits**.
The minimizer is unique up to sign. We still need to find it, verify
its field map and prove there is no strictly shorter generator.
The record above is more than 2,725 times this upper bound.
The [first two relative traces](canonical220.md#how-much-do-two-relative-traces-tell-us)
satisfy useful congruences, though more than 355 million trace pairs
up to sign still pass those tests and the length bound.

The [replay instructions](portable.md#replay-from-a-checkout)
verify the full ring of integers, the pair comparisons and the
equations using only repository files. They also show how to
[resume reduction](portable.md#continue-a-reduction) from a
reconstructed checkpoint.

The [long PARI trial](pari_long/README.md) starts both `polredbest`
and `polredabs` from the centered pass-eight equation. It separates
the computation of an integral basis in this generator from the
time spent on embeddings, reduction and enumeration. The resulting
basis [forces degree 513 in rational coordinates](power-degree.md#the-last-rational-power-for-pass-eight)
for any generator shorter than the pass-eight one.
The [comparison of integral bases](pari_long/conditioning.md) explains
the high QR precision in this trial. With the portable basis PARI
completed integer LLL in under two minutes. The resulting columns
and signed pairs did not improve the record.
The [inverse check](pari_long/conditioning.md#a-safe-cutoff-for-the-saved-embeddings)
shows that every possible minimizer has squared length below
2,920.04 on the saved dyadic embeddings.
In the [order chosen for enumeration](pari_long/enumeration.md)
after the portable pass-eight reduction, at least $2^{635}$
partial choices have squared cost below 256. These need not
extend to short generators. The [centered orders before PARI](pari_long/enumeration.md#the-columns-before-pari)
for passes eight and twelve each leave more than $2^{548}$ choices
at the same cutoff.

## Can a polynomial in the current generator do better?

For the [pass-twelve generator](followup.md#projected-passes-ten-through-twelve)
$\beta$, the shortest integral generator in the $K$-span of
$1,\beta,\ldots,\beta^{255}$ is $\beta$ up to sign. Every
shorter one must use $\beta^{256}$. For $T_2<3190$ the odd part
of the integer denominator of that last coefficient exceeds
$2^{3339}$. The [proof for nine power bases](power-degree.md)
also rules out improving any one of them by searching the order
it generates over $\mathbf Z[\sqrt2]$, after centering.
The [absolute calculation for pass twelve](power-degree.md#the-last-rational-power-for-pass-twelve)
forces degree 513 over $\mathbf Q$ for any improvement. In these
power coordinates the PARI precision threshold on exact embeddings
is still at least 1,848,517 bits.

## What can cancel in the torsion functions?

In the [original quadratic basis](torsion.md) a canonical generator
must use all 255 quadratic functions. Every integral generator
with $T_2<3190$ needs an odd coordinate denominator larger than
$2^{769}$ in that basis. The check recovers both original trace
forms and measures cancellation at 2 and 3 exactly.

For [products on a single line](line-pairs.md) we recovered 128
weighted sums from the original evaluations. Even allowing all of
them together with $1$ and $\theta$ over $K$, the shortest integral
generator is the centered $\theta$ up to sign. The space includes
every polynomial of degree at most two in $\theta$ over $K$.

The [112-digit calculation](mixed112.md#completed-comparison)
recovered both new functions from a second evaluation point.
AC saves the [predicted four powers of 3](local.md) but needs
$2^{34}$, one power above the cutoff for a smaller denominator.
The centered original generator is shortest up to sign among
all integral generators in the span of 1, AA, AC and CC over $K$.
The [paper and map notes](../../../writeup/reduction.md) connect
these tests with the earlier choices of functions and lines.

## Earlier searches and exclusions

The [three-generator calculation](centered.md) gave the old record
of $10175660.1245\ldots$ and proved optimality on that span.

Two [reductions over the quadratic subfield](relative514.md)
recovered the same best generator after centering. Together with
pass ten they give 1,474 classes up to sign. The [pair calculation](pairs.md)
proves that the ninth-pass generator up to sign minimizes $T_2$
over all integral generators formed from any two of these columns
with arbitrary coefficients and translations in $K$.

Even allowing the first 152 columns of pass ten in addition to
[any three listed columns](triples.md), every integral generator
in those spans has $T_2\ge3314$. The absolute minimum is below 2,920.
A minimizer therefore requires at least four independent columns
beyond this fixed span. See the [basis proof](relative-order.md),
[embedding check](pair-embeddings.md), [pair replay](pairs.md#replaying-the-checks)
and [triple replay](triples.md#replay-on-châtelet).

The [literature review and quotient test](ratios.md) compare small
defining equations with the integral generators required by `polredabs`.
Over a million ratios have $T_2<3190$, all with nonintegral trace.
Rescaling and translating the tested ratios over $K$ gives no integral
improvement. A [degree-17 comparison](ratios.md#what-the-degree-17-example-shows)
locates a known canonical generator in the original torsion coordinates.

The [two-point experiment](functions17.md) changes the function on
torsion. In degree 17 a mixed product and a division by 8 give a
54-fold improvement in $T_2$ over the centered D186 generator.
On Y, [AC and CC separate all 257 lines](mixed673.md) at 673.
The calculation gives inverse changes of generator in the residue
algebra and an exact test for which linear combinations separate
the lines. The [comparison of lengths](mixed112.md#completed-comparison)
rules out a similar improvement from these three columns in degree 514.

The [cubic-cover calculation](cover.md) recovered the three large
primes missed by the base-curve test for A. For C it predicted an
additional prime, 415368206653591, then confirmed the rank drop
directly. Including 7 from both calculations makes the
[predicted scale for AC](cover.md#implication-for-the-mixed-sum)
about 15 times that for AA away from 2 and 3. This estimate assumes
the predicted pole orders and leaves cancellation open.

The [survey of evaluation points](survey.md) screened 57 divisors
on the base and compared 14 choices on the cover. A and C still
give the two smallest products of predicted factors above 3.
The next choice gives 214 times A's product. Independent
[rank checks at 18 primes](survey.md#direct-checks-at-18-primes)
support the predictions. The heights of the new generators
remain unknown.

The ninth-pass equation also gives a [short proof at 2](centered.md#a-short-discriminant-check-at-2).
Its coefficients modulo 64 suffice to recover the two different
exponents 3 and 2910, hence the discriminant exponent 2913.

## Comparing the two searches

The two sessions on Chatelet used the same degree-257 factor $f$ over
$K=\mathbf Q(\sqrt2)$ of the [original degree-514 equation](../../certificates/field-d193.md).
The [basis reduction](../reduce/README.md) supplied the LLL bases for
the dual and primal searches. Those searches tried combinations of
basis elements, units and translations. The other session continued
with block reduction. [BKZ-60](../reduce/results/bkz60/reduced_norm_poly.json)
gave the smallest verified equation by both absolute measures in
those initial searches.

| Generator and map | Largest component over $K$ | Largest coefficient over $\mathbf Q$ | Total bits over $\mathbf Q$ |
|---|---:|---:|---:|
| [Original](../../certificates/field-d193.md) | 102,736 | 205,394 | 53,010,829 |
| [Scaled dual](../results/height/dual/verified-map.json) | 4,666 | 7,338 | 2,177,666 |
| [Primal, scaled by a unit](../results/height/primal/verified-map.json) | 4,132 | 6,935 | 1,996,686 |
| [LLL, unscaled](../reduce/results/lll/reduced_map.json) | 3,478 | 6,935 | 1,864,760 |
| [BKZ-40](../reduce/results/bkz40/reduced_map.json) | 2,008 | 4,007 | 1,119,950 |
| [BKZ-60](../reduce/results/bkz60/reduced_map.json) | 1,722 | 3,439 | 961,548 |

All sizes are in bits, with zero contributing zero. Over $K$ we
measure the two integer components of each coefficient separately.
Over $\mathbf Q$ we measure the degree-514 norm, excluding formatting.

**Why two rows have the same maximum.** The primal and LLL results
both use column 408 of the same basis. Write $\alpha$ for that element
and $g$ for its monic polynomial over $K$. The [primal search](../results/height/primal/search.log)
chose $e\alpha$ with $e=(1+\sqrt2)^{-2}=3-2\sqrt2$.
The polynomial and the numerator of the map sending the original
generator to $\Psi/g'$ transform together.

$$
g_e(X)=e^{257}g(X/e),\qquad
\Psi_e(X)=e^{256}\Psi(X/e).
$$

The derivative $g_e'$ has the same scaling as $\Psi_e$. All 258
coefficients of $g_e$ and all 257 of $\Psi_e$ agree with the saved
primal output. Since $e$ has norm one, the two absolute polynomials
have the same constant term, which is their largest coefficient in
absolute value. They agree only at degrees 0 and 514. The unscaled
version saves 131,926 bits overall.

Both [dual](../results/height/dual/search.log) and
[primal](../results/height/primal/search.log) runs certified their
changes of generator. Both subsequent `polredabs` trials timed out
after 30 minutes. The [BKZ-60 map](../reduce/results/bkz60/reduced_map.json)
passed the [PARI](../reduce/results/bkz60/h09.log),
[Python/GMP](../reduce/results/bkz60/h11.log) and
[bounded modular](../reduce/results/bkz60/accept_check.log) checks.
This proves that BKZ-60 gives the D193 root field and hence the same
splitting field. The [paper](../../../writeup/explicit-field/README.md)
uses the original coefficients for its discriminant, subresultant and
cubic certificate. The map transfers the conclusions to the new field
presentation. Canonical reduction and identification with Dembélé's
extension remain separate questions.

Run `python3 -B dembele/pivot/height/reconcile.py` from the repository
root with both result directories available. It checks the manifests,
recomputes the five norms and sizes, compares the two maps above and
checks the recorded certificate results. For a fresh proof of a map,
see [Checking a result](../reduce/README.md#checking-a-result).

## Affine changes of the original generator

| Generator | Largest coefficient in bits | Total coefficient bits |
|---|---:|---:|
| Original $\theta$ | 205,394 | 53,010,829 |
| [Small translation](../results/height/simple.json) $\theta-s(7+31\pi)/4$ | 205,393 | 53,010,681 |
| [Unit and translation](../results/height/affine.json) with $k=308$ | 204,753 | 78,680,501 |
| [Minimum affine $T_2$](../results/height/t2.json) | 205,490 | 53,064,222 |

The [affine bound](affine.md) shows that every integral primitive
$a\theta+b$ with $a,b\in\mathbf Q(\sqrt2)$ needs at least **204,748
bits** for its largest coefficient. A substantial improvement needs
a generator outside that family. The unit change is within five bits
of the bound and makes the entire equation larger. The small
translation saves 148 bits in total. Neither merits changing the draft.

[shifts.gp](shifts.gp) ranks a sample of translations on a quarter grid,
[affine.py](affine.py) explores powers of $\pi-1$ and shifts near the
real root at the expanded place, and [balanced.py](balanced.py)
centers the trace and explores shifts for total size. These are search
heuristics. For each reported change the exact computation recovers
the D193 digest, distinguishes the two relative factors modulo 31,
computes the new norm and reverses the substitution. See the
[small shift](../results/height/simple01.log),
[unit change](../results/height/affine_recheck.log),
[centering results](../results/height/balanced01.log) and
[byte-for-byte replay](../results/height/replay01.log).

## PARI and the wider search

The direct [relative trial](relative.gp) with PARI 2.17.4 on the
degree-257 equation [hit the 4 GB stack ceiling](../results/height/relative01.log).
No canonical equation for our field has been obtained here.
The [bound for the absolute reduced polynomial](canonical220.md)
gives $T_2<2920$ for every minimizer and at most 752 bits per coefficient.
[PARI's polredabs](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html#polredabs)
minimizes $T_2$ among primitive integral generators and applies tie
breaks. [rnfpolredabs](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html#rnfpolredabs)
also has a relative version of the output, canonical for a fixed base presentation.
Flag 1 asks for a map in both calls.

Both completed searches used the
[staged lattice work](../reduce/README.md) as read-only input. Their
remote directory is `two_remote_magma/paper_reduce`. Check progress
from the repository root with

```sh
python3 -B remote_magma/cocalc.py exec 'cd two_remote_magma/paper_reduce && bash status.sh'
```

[run.sh](run.sh) takes a private snapshot once its file is stable.
It uses separate locks for the two searches' main work and their PARI
follow-ups. Rerun a stopped search with `bash run.sh dual` or
`bash run.sh primal` in `paper_reduce`. Each uses a new work directory.
Do not start a second copy while a search is alive.

* **Dual** takes H06's `dual_basis.bin`. The relative trace dual of
  the maximal order is the inverse different. By D193 the different
  exponent at the degree-256 completion is 2142 and $v_T(\pi)=256$.
  At the linear completion and the odd primes the exponent is zero.
  Thus $\pi^9\mathfrak D^{-1}_{M/K}\subseteq\mathcal O_M$.
  H06's columns have denominator four, so [dual.gp](dual.gp)
  scales their images by $\pm4\sqrt2$. The inverse transpose used by
  the shared geometry gives the Euclidean dual. We negate imaginary
  rows to obtain the trace dual. [orientation.gp](orientation.gp)
  [checks both signs](../results/height/orientation01.log) using
  the second row of the trace matrix, which represents $\theta/4$.
* **Primal** takes H07's `primal.bin` and uses the maximal order
  embeddings directly. In both searches a basis supplies proposed
  elements. The proof below is independent of the basis.

[rank.py](rank.py) screens single columns outside $K$ and pairwise
sums and differences, retaining promising directions by centered
$T_2$ and Mahler measure. It tries units $(1+\pi)^k$ for $-3\le k\le3$
and shifts near the means and real roots. A Fourier transform estimates
coefficient height for a shortlist, including all unmodified columns
outside $K$. The estimate is used only for ranking.

[recover.gp](recover.gp) combines linear factors by a product tree to
form $g=\prod(X-\alpha_i)$ and $\Psi=\sum_i\theta_i\prod_{j\ne i}(X-\alpha_j)$
over $K$. When the top candidate cannot be rounded reliably,
[lift.gp](lift.gp) uses the two reductions of $K$ at split primes,
the trace matrices and [H08 arithmetic](../reduce/x01_modp.gp)
to reconstruct its coefficients. It stops after three unchanged
additional primes or 128 successful primes. Stability alone cannot
certify a map.

## Exact acceptance test

[verify.py](verify.py) builds the integer norm of each proposal and
tries them in increasing order of maximum absolute coefficient.
[check.gp](check.gp) proves

$$
\sum_{i=0}^n f_i \Psi^i(g')^{n-i}=0\bmod g.
$$

Use the submultiplicative weight $w(a+b\pi)=|a|+2|b|$ and
$\|h\|_\rho=\sum_i w(h_i)\rho^i$. Double $\rho$ from 1 until
$\|g-X^n\|_\rho<\rho^n$. Monic reduction modulo $g$ cannot
increase this norm. The sum of $w(f_i)\|\Psi\|_\rho^i\|g'\|_\rho^{n-i}$
bounds each integer component of the remainder. The code uses bit lengths
to bound this sum by a power of two. At each accepted prime above
$2^{61}$ it checks both square roots of 2, including invertibility
of $g'$ modulo $g$. The prime product exceeds the bound. Both
components of every coefficient are therefore zero over the integers.

Consequently $T\mapsto\Psi/g'$ defines a unital map from the field
$K[T]/(f)$ into $K[X]/(g)$. Equal dimensions give an isomorphism.
The nonzero $\pi$ part of $g$ then gives irreducibility of its norm
over $\mathbf Q$. A successful search writes `verified-map.json`,
`verified-equation.json` and `outputs.sha256`. Replay the map inside
the work directory with a fresh output directory or a copy of the inputs.

[try_abs.gp](try_abs.gp) gets a 30-minute trial with one PARI thread,
a 4 GB stack limit and an 8 GiB address space limit. A successful
worker exit by itself says nothing about canonical reduction. Look
for `POLREDABS VERIFIED` in `try_abs.log` and `canonical.gp`, written
only after checking the returned root against the input equation.

## Replay on Chatelet

Run the following in `two_remote_magma/paper_reduce`. The files in
[results/height](../results/height/) include the root hints and compact
changes. The D191 [polynomial257.json](../results/theta_d191/polynomial257.json)
can also be used for `f` in the Sage commands. Keep assertions enabled.

```sh
set -e
f=../reduce_poly/fAB.gp
d=$(mktemp -d replay.XXXXXX)
sage -python -B bounds.py "$f"
sage -python -B balanced.py "$f" --using t2.json
for c in simple affine t2; do
    sage -python -B affine.py "$f" --using "$c.json" --out "$d/$c.json"
done
sage -python -B affine.py "$f" --quarters 7 31 --out "$d/quarters.json"
cmp "$d/quarters.json" simple.json
bash tests.sh
```

The [test suite](../results/height/suite01.log) runs a small field
through `polredabs`, rejects a corrupted map, tests
[both reconstruction modes](../results/height/testcrt01.log) and
[checks a known transformation](../results/height/calibration01.log)
on the actual D193 input at two primes. The [degree-514 test](../results/height/check514.log)
uses the synthetic field $z^{257}=1+\pi$ with $\theta=sz$.
Its 2,765-prime check exercises the full dimension on a different
polynomial. The production searches require their own exact checks.
