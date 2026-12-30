# How the choice of integral basis affects PARI on pass eight

**26 December 2026 · [Issue 3](https://github.com/michaelmusty/two/issues/3).**
The same ring of integers admits two very different inputs to PARI.
The triangular basis in powers of the [pass-eight generator](../followup.md#equations-and-maps)
nearly loses a whole direction when evaluated at the embeddings.
Two bases from our [existing certificate](../portable.md) avoid this.
On Châtelet the integer LLL call then took **under two minutes** in
each case. Neither test improved the best generator by $T_2$.
The [error bound](#a-safe-cutoff-for-the-saved-embeddings) lets us
use the saved approximations to rule out proposed minimizers.
The [follow-up enumeration test](enumeration.md) measures what
remains after LLL in the pass-eight basis.

The [pass-twelve polynomial](../power-degree.md#consequence-for-the-pari-trial)
has smaller coefficients. Its 928,069-bit index still forces a
threshold of at least 1,848,517 bits on exact embeddings for a
triangular basis in its powers. This bound uses the new polynomial
alone and the field discriminant. We kept the long run on pass eight.

| Input to the monitored PARI 2.17.4 build | Proven spread on exact embeddings | Working bits in the first adaptive QR loop | Integer LLL wall time |
|---|---:|---:|---:|
| [Triangular in powers](../../results/height/pari8/probe/profile-events.log#L960-L964) | at least 924,392 | reached 1,860,160 | incomplete when the 72-hour trial ended |
| [First portable basis](../../results/height/pari8/conditioning/original/basis-cost.log) | at most 57 | accepted 1,664 | [101.315 s](../../results/height/pari8/conditioning/original/reduction.log) |
| [Centered pass-eight basis](../../results/height/pari8/conditioning/eight/basis-cost.log) | at most 58 | accepted 1,664 | [103.237 s](../../results/height/pari8/conditioning/eight/reduction.log) |

The timings cover `ZM_lll(Y, 0.99, LLL_KEEP_FIRST)` only. The two
finished tests use rounded embeddings, two QR workers and a 7 GiB
main stack limit. They exclude preparation, recovery of polynomials
and comparison of discriminants. The [72-hour trial](probe/README.md#monitoring-the-72-hour-trial)
included preparation from saved roots. Its [timeout](probe/README.md#outcome-of-the-72-hour-trial)
occurred during the first adaptive QR loop.

## Why the precision keeps growing

Use real coordinates for the $N=514$ embeddings, replacing each
complex pair $a\pm bi$ by $a+b,a-b$. Squared Euclidean length is
$T_2$. For a QR factorization write $S$ for the largest minus the
smallest binary exponent on the diagonal of $R$. Exponents here
are floors of base-two logarithms of absolute values. A common
power-of-two scaling leaves $S$ unchanged.

In `src/basemath/lll.c`, `gramschmidt_dynprec` and `GS_extraprec`
compare the requested bit count with

$$
545+\max(2S+2N,\ C-S-2N),
$$

where $C$ comes from `condition_bound`. The first request is
$545=N+31$. PARI rounds working precisions up to multiples of 64.
The [log](../../results/height/pari8/conditioning/power.log) records
the request and the computed threshold as `a` and `b` in each
`precision` line. At 561,408 working bits, a pass taking 10 h 29 min
49 s raised the threshold to 1,122,541.

Let $\alpha$ be a root of the centered equation $H$. In the
[triangular basis](README.md#the-pass-eight-order) column $j$
has degree $j-1$. The last leading coefficient is $1/D$ with
$D$ of bit length 929,273. [Integer checks](basis_cost.gp) give

$$
\sum_{i=0}^{513}|H_i|730^i < 730^{514},
\qquad D>730^{513}2^{924392}.
$$

Thus all roots have modulus below 730. The first diagonal has
magnitude $\sqrt{514}$. Subtracting a real linear combination of
the first 513 columns from the last can leave just the embeddings
of $\alpha^{513}/D$. The distance to their span is therefore at
most $\sqrt{514}\,730^{513}/D$. This proves $S\ge924392$ and a
threshold of at least **1,850,357 bits on exact embeddings**.
The run used roots at 935,040 bits, rounded evaluations and a scaled
integer matrix. On 28 December PARI [requested 1,860,115 bits](../../results/height/pari8/probe/profile-events.log#L962-L964)
on this input and rounded up to 1,860,160.

### Time and memory in the monitored trial

At 11:54:10 UTC on 26 December the 1,122,560-bit QR had reached
column 116 in 13,206 seconds. In [the worker](probe/qr.inc),
column $j$ applies the $j-1$ preceding reflections. Counting
vector entries in these applications through column $k$ gives

$$
W(k)=\sum_{i=1}^{k-1}(k-i)(515-i).
$$

$W(116)/W(514)$ is only 7.01%. Extrapolating at the rate through
column 116 gives **48.6 hours more for that QR alone**, against
52.7 hours left. Using just columns 65 through 116 gives 48.8 hours.
Both estimates assume stable per-entry costs and host load.

* At this precision the worker budget allows one worker. Each
  stack reservation is about 842 MiB and together they must fit
  in 1.5 GiB. More CPU cores alone would leave that limit in place.
* The main stack already held 28.93 GiB at entry. A dense set of
  $514^2$ mantissas at 1,850,368 bits would take another 56.91 GiB.
  The sum, **85.84 GiB**, exceeds the 76 GiB limit before temporaries.
  Even if the current precision is accepted, one dense set plus
  a triangular copy before `gerepile` would put the estimate at
  80.76 GiB. These are storage estimates. Zeros and actual
  mantissa lengths affect the peak.

## Changing coordinates in the same order

Take $E=[1,\rho]$ for $\rho=\sqrt2$, $F$ the two relative trace
coordinates, and $U$ the first 512 columns of the first change in
[initial.gp.gz](../../results/height/portable/initial.gp.gz).
We tested $B=[E,U]$ and the centered basis

$$
B=[E,V-E\,\mathrm{round}(FV/257)],\qquad
V=U\,\mathrm{BKZU}^{t}
$$

using the [cumulative pass-eight change](../../results/height/projected/pass8/change.gp.gz).
Both have integral entries and determinant $\pm1$ in the verified
order. The third column of the second basis is $x_{5032}$ from the
[pair comparison](../followup.md#the-minimum-over-all-pairs).

Let $A$ be the exact real embedding matrix for either basis.
The [embedding verifier](../pair-embeddings.md#certifying-all-values-at-once)
gives an absolute row error sum `rowerr` in the original coordinates.
Transform its dyadic proposal by $B$ and the real pair conversion
to obtain $Y/q$, $q=2^{320}$. An entry error bound is
$e=2\,\mathrm{rowerr}\max_{ij}|B_{ij}|$. The factor 2 allows for
both components of each complex place. The resulting bounds are
below $2^{-73}$ and $2^{-71}$, respectively.

[basis_cost.gp](basis_cost.gp) proposes a dyadic inverse $Z$ by a
576-bit solve and checks with exact arithmetic that

$$
r=\|I-ZY/q\|_\infty+\|Z\|_\infty Ne < 1/2.
$$

Here the infinity norm is the maximum absolute row sum. Thus
$\|A^{-1}\|_\infty\le K_0=\|Z\|_\infty/(1-r)$ and
$\|A\|_1\le M_0=\|Y/q\|_1+Ne$ in the maximum column sum norm.
Every entry of the exact triangular factor has magnitude at most
$M_0$. Row $i$ of $A^{-1}$ annihilates the preceding columns and
pairs to 1 with column $i$. Its Euclidean norm is at most $K_0$,
so the distance of that column to their span is at least $1/K_0$.

If $M_0K_0<2^w$, the largest entry exponent $b$ and smallest
diagonal exponent $d$ satisfy $S\le b-d\le w$. The backward
recurrence in `condition_bound` starts at $y_N=-e_{NN}$ and uses
$y_i=\max(0,\max_{j>i}(e_{ij}+y_j))-e_{ii}$ for entry exponents
$e_{ij}$, ignoring zeros. Induction gives $y_i\le(N-i)w-d$, so
$C=b+\max_i y_i\le Nw$. For $w=57,58$ the respective exact
thresholds are **at most 28,815 and 29,329 bits**. Both dyadic
tests measured $S=18$ and accepted a request of 1,609 bits.

## A safe cutoff for the saved embeddings

The residual also tells us how to use these coordinates in the
search for the [canonical generator](../canonical220.md).
**Every minimizer has all 514 integral coordinates below $2^{48}$
in absolute value in either basis. Its squared length computed
from the saved dyadic matrix is below 2,920.04.**

Indeed, for $x=Aa$ with $T_2=\|x\|_2^2<2920$ we have
$\|a\|_\infty\le K_0\|x\|_2<57K_0<2^{48}$ by the inverse bound.
Both the [first basis](../../results/height/pari8/conditioning/original/basis-cost.log)
and [pass eight](../../results/height/pari8/conditioning/eight/basis-cost.log)
give $r<2^{-22}$. The definition of $r$ gives

$$
\|Ya/q-x\|_2
\le \sqrt{514}\,Ne K_0\|x\|_2
\le \sqrt{514}\,\frac{r}{1-r}\|x\|_2
< \frac{23}{2^{22}-1}\|x\|_2
$$

for $x\ne0$. Consequently

$$
\|Ya/q\|_2^2
<2920\left(1+\frac{23}{2^{22}-1}\right)^2 < 2920.04.
$$

This gives an exact rejection test using integers. A proposed
column $a$ with $100\|Ya\|_2^2\ge292004 q^2$ cannot be canonical.
The earlier PARI trial used the larger cutoff 3,190.04.
The cutoff only applies to the search for the absolute minimum.
Keep larger candidates when looking for an intermediate record.
Finding the candidates below the cutoff and comparing their true
lengths remain open.

## What the two reductions tried

Each saved integer matrix $T$ has determinant $\pm1$ and fixes the
first two columns. It therefore changes the basis of the full ring
even though PARI reduced the rounded input $Y$. We make no claim
that this is the transformation PARI would return for the triangular
basis or that the exact embeddings satisfy its LLL tests.

We checked the expressions from `polred_aux` in `base1.c` on
each returned basis. These are columns 2 through 514 and both
sums and differences for $1\le i\le3$ and $i<j\le514$.
Of 3,585 expressions, 3,582 lie outside the
[only proper intermediate field](../polredabs-bound.md#which-elements-generate-the-field)
$\mathbf Q(\sqrt2)$ and generate the root field. They represent
1,534 classes up to sign and translation by $\mathbf Z[\sqrt2]$.

For coordinates $a$ in the input basis, [test_lengths.gp](test_lengths.gp)
uses $v=Ya/q$ and $h=\epsilon\sum_i|a_i|$, with a dyadic
$\epsilon>e$. The error in $\|v\|_2^2$ is at most
$Nh(2\max_i|v_i|+h)$. The script repeats the check after subtracting
the [nearest subfield translation](../polredabs-bound.md#a-bound-for-the-minimum)
with coordinates $\mathrm{round}(FBa/257)$.

| Input | Least centered $T_2$, rounded | Classes using at most two input columns outside the subfield | Remaining classes | Lower bound on $T_2$ for those remaining |
|---|---:|---:|---:|---:|
| [First portable](../../results/height/pari8/conditioning/original/lengths.log) | 10,175,660.12 | 1,111 | 423 | 14,046,602 |
| [Pass eight](../../results/height/pari8/conditioning/eight/lengths.log) | 8,240,444.27 | 1,072 | 462 | 10,483,798 |

The first group in each row was already covered by the
[5,542-class pair comparison](../followup.md#the-minimum-over-all-pairs).
The remaining classes use more columns in that particular input basis.
They could still belong to other spans previously checked. Five
expressions in the second test recover the pass-eight generator up
to sign and translation. Every other centered expression in that
test has $T_2\ge8711235$.

This comparison uses the primary objective of `polredabs`.
`polredbest` uses polynomial discriminants in its selection, and
neither diagnostic performs that selection. The [absolute minimum](../canonical220.md)
is strictly below 2,920. The next useful test is whether a proposed
generator outside the known pair spans improves the length. The
[trace method](../portable.md#recovering-an-equation-and-its-field-map)
can recover an equation and a field map for a promising column.
After proving minimality we can apply the [sign rule](../canonical220.md#what-remains-of-the-tie-breaking).

## Replay on Châtelet

From `dembele/pivot/height`, prepare the `order` and `pairs` 8
steps of the [portable replay](../portable.md#replay-from-a-checkout).
Set `pairs8` to the resulting directory `$work/eight`. Separately,
run the [pass-eight order stage](README.md#replay-and-recovery)
with `--order-only`. Set `order8` to its subdirectory containing
`basis.bin` and `input.gp`. Use trusted inputs and the same 64-bit
GP 2.17.4 for the binary checkpoints.

```bash
out=$(mktemp -d)
bash pari_long/compare_bases.sh "$order8" "$pairs8" "$out/replay"
```

[compare_bases.sh](compare_bases.sh) uses stock GP, the verified
inputs and the saved changes for the [first basis](../../results/height/pari8/conditioning/original/field-change.gp.gz)
and [pass eight](../../results/height/pari8/conditioning/eight/field-change.gp.gz).
It recomputes the enclosures, checks both changes of basis and
compares the length logs exactly. The compressed files each contain
one GP integer matrix in text format. On Châtelet the replay took
114 seconds for both inputs. Across runs the GP binary files
differed in bytes. Reading the files in GP and comparing the six
stored objects gave exact equality in both cases.

To time the integer reductions again, supply the absolute path
to `build` from the [monitored build](probe/README.md#repeating-the-monitored-trial).
Only the build step is needed here. Keep `build.sha256` and the
corresponding sources in its parent directory.

```bash
bash pari_long/compare_bases.sh "$order8" "$pairs8" "$out/timed" "$build"
```

[test_portable.sh](test_portable.sh) limits each call to 420 seconds
and 10 GiB of address space. It saves a separate binary change for
the length test. The published reduction logs keep the outer
dimension-514 events except for column progress. The power log
keeps the outer precision and QR events through the start of the
1,122,560-bit pass and its column milestones through column 116.
Preparation logs omit GP stack growth warnings.
