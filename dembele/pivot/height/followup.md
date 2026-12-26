# Passes seven through twelve modulo the quadratic subfield

The [first six passes](projected.md) gave $T_2=8711235.6854\ldots$.
Pass eight lowered this by 5.40%. [Pass twelve](#projected-passes-ten-through-twelve)
lowered it another 3.41%, to $T_2=7959068.8839\ldots$. Translating
the new generator also gives smaller coefficients.
The [bound for the canonical equation](polredabs-bound.md) puts the
true minimum below 3,190, so all the equations here are excluded
as answers to `polredabs`.

## Equations and maps

Let $K=\mathbf Q(\rho)$, $\rho=\sqrt2$, and $R=\mathbf Z[\rho]$.
Write $a$ for the centered lift of the first column of pass eight
in the [raw equation](../results/height/projected/pass8/reduced_poly.gp).
We use $\alpha=-a$ for the sign chosen in the first JSON file.
Its relative trace is $74-64\rho$ and

$$
8240444.2666<T_2(\alpha)<8240444.2667 .
$$

The table counts the bits of all 515 coefficients including the
leading 1. The third row minimizes $T_2$ among the shifts that
reach 3,375 bits below the previous $T_2$ record. The last row
minimizes the actual largest absolute coefficient within the
whole affine family.

| Generator | $T_2$ rounded | Max bits | Total bits |
|---|---:|---:|---:|
| [$\alpha$](../results/height/projected/pass8/centered.json) | 8,240,444.27 | 3,399 | 941,469 |
| [$\alpha+3-5\rho$](../results/height/projected/pass8/total.json) | 8,274,218.27 | 3,392 | 937,217 |
| [$\alpha+16-5\rho$](../results/height/projected/pass8/budget.json) | 8,405,024.27 | 3,375 | 953,488 |
| [$\alpha+21-2\rho$](../results/height/projected/pass8/height.json) | 8,478,470.27 | 3,375 | 960,713 |

Each JSON file gives the absolute polynomial in `coefficients`
and the relative equation $g=u+\rho v$ and map numerator
$\Psi=\psi_u+\rho\psi_v$ in `u`, `v`, `psi_u`, `psi_v`.
All arrays start with the constant coefficient. At the indicated
root $\beta$ the original D193 generator is
$\theta=\Psi(\beta)/g'(\beta)$.

The [interval reconstruction](../results/height/projected/pass8/recover.log)
and the [calculation at 41 primes](../results/height/projected/pass8/h08.log)
gave [identical files](../results/height/projected/pass8/match.log).
The [exact trace method](portable.md#recovering-an-equation-and-its-field-map)
gave the same equation and numerator again. Independently,
[direct substitution](../results/height/projected/pass8/h11.log)
into the original scaled polynomial $f$ gave
$g'^{257}f(\Psi/g')=0\bmod g$. The [root disks](../results/height/projected/pass8/affine.log)
prove separability, so the [field map argument](projected.md#equations-for-the-same-field)
applies. The change of variable in each JSON file is invertible
over $K$.

## Continuing the reduction

We kept the 85-column windows, 260-bit precision and six workers
of the [previous search](projected.md#how-we-found-the-generator).
[Pass seven](../results/height/projected/pass7/reduce.log) used
block size 64 and retained the shortest generator. Its
[fourth column](../results/height/projected/pass7/col4/centered.json)
gave an interim improvement in coefficient height. For that column
$b$, the [generator $16-b$](../results/height/projected/pass7/col4/height.json)
has maximum coefficient length 3,394 bits. Its [GMP check](../results/height/projected/pass7/col4/h11.log)
also passed. [Pass eight](../results/height/projected/pass8/reduce.log)
used block size 66. The [numerical ranking](../results/height/projected/pass8/post.log)
suggested testing the first column for both objectives.

## The minimum over all pairs

The [replay](portable.md#replay-from-a-checkout) adds 508 and 511
classes to the 4,523 from the first six passes. It checks the
cumulative changes of basis and discards duplicates up to sign.
Among integral generators belonging to

$$
\bigcup_{1\le i<j\le5542}(K+Kx_i+Kx_j)
$$

the minimum is attained exactly at $\pm x_{5032}=\pm\alpha$.
The [pair comparison](../results/height/portable/pairs8.log)
uses the [same argument as before](projected.md#the-minimum-over-all-pairs).

* The determinant norms are coprime for all 15,354,111 pairs.
  Thus the coefficients and translation of an integral element
  in each span belong to $R$.
* At both real places of $K$ each projected Gram matrix exceeds
  $1550000 I$. The smallest lower bound for the determinant after
  subtracting this matrix is 4,078,974,596,424. Two nonzero
  coefficients with at least one outside $\{\pm1\}$ therefore
  give $T_2\ge 6\cdot1550000$. For sums and differences the direct
  lower bound is 9,592,207.
* The two individual diagonal lower bounds are 3,956,177 and
  3,828,743. A single nonzero coefficient outside $\{\pm1\}$
  gives at least $4\cdot3828743$. For the other classes even
  the projected squared length is at least 8,711,209. The
  unique nearest translation for $x_{5032}$ is zero because both
  relative trace coordinates are strictly inside $(-257/2,257/2)$.

The [three-column exclusion](triples.md) still covers the
original 1,474 classes only.

## The ninth projected pass

On 26 December 2026 we resumed from the [portable checkpoint](portable.md#continue-a-reduction)
while the [long PARI trial](pari_long/conditioning.md) ran separately
on Châtelet. We kept the parameters of pass eight. The search on
512 projected columns used block size 66, windows of 85, 260-bit
precision and six workers. The [sweep](../results/height/projected/pass9/reduce.log)
took [411.9 seconds](../results/height/projected/pass9/usage.log).
The [change of basis](../results/height/projected/pass9/change.gp.gz)
reproduces the [saved checkpoint](../results/height/portable/pass9.sha256)
from the portable order.

The [full comparison](../results/height/portable/pairs9.log) took
[291.7 seconds](../results/height/projected/pass9/verification-time.log) and
covers all **18,292,176 pairs of 6,049 classes**, including
2,938,065 additional pairs. Every pair passed the same determinant
norm test for integrality as above. The two lower bounds on the
individual diagonals became 3,822,309 and 3,828,743. The minimum
determinant bound after subtracting $1550000 I$ remained
4,078,974,596,424. The bound of 9,592,207 for sums and differences
also held. Every other single class had projected squared length
at least 8,351,966. Thus the same proof gives the minimum at
$\pm x_{5032}$ on the enlarged union of spans. The global minimum
remains open.

The first column was again $x_{5032}$. Of the 512 columns, 507
were new up to sign and subfield translation. The shortest new
centered lift was column 5, now $x_{5543}$, with relative trace
$118-25\rho$ and

$$
8352088.8295 < T_2(x_{5543}) < 8352088.8296.
$$

This is 1.35% above the pass-eight record. To check the new columns
alone after the [pass-nine replay](portable.md#replay-from-a-checkout),
use the enclosures with absolute component errors below $2^{-52}$
and absolute components at most 2,048. Both real places have
weight one. Each real and imaginary component of a complex place
has weight two.

```bash
(cd "$work/nine" && "${GP:-gp}" -fq -s 1024M -D recover=0 -D nbthreads=1 -D parisizemax=4G <<'GP'
[A,bits]=read("certified.bin");
[act,H,G,P,E,tr]=read("action.bin");
[U,W]=read("initial.gp"); read("pass9.gp");
old=5542; n=257;
if(matsize(A)!=[514,6049] || bits!=320 || matsize(P)!=matsize(A),quit(1));
t(j)=(2*norml2(A[,j])-A[1,j]^2-A[258,j]^2)/2^(2*bits);
err=2*514*(4096*2^-52+2^-104);
v=vector(#A-old,i,t(old+i));
best=vecmin(v,&i); j=old+i;
if(vecmin(vector(#v,k,if(k==i,10^20,v[k])))<=best+2*err,quit(1));
z=U[,1..512]*BKZU[5,]~;
if(z-P[,j]!=E*round((read("portable.bin")[6]*z)/n),quit(1));
print("Column 5 gives class ",j," with relative trace ",tr[,j]~);
print("New minimum T2 times 10000 in [",floor(10000*(best-err)),", ",ceil(10000*(best+err)),"]");
quit
GP
)
```

## Projected passes ten through twelve

**26 December 2026.** Column 6 of pass twelve gives the new
[centered equation](../results/height/projected/pass12/centered.json).
Write $\beta=x_{7070}$ for its generator. Its relative trace is
$107+118\rho$, and

$$
7959068.8839<T_2(\beta)<7959068.8840 .
$$

The [three sweeps](../results/height/projected/pass12/batch.log)
ran sequentially from the pass-nine checkpoint on Châtelet. Each
used the same settings as pass nine. Each change below is cumulative
from the initial projected basis. The new class counts exclude
duplicates from all preceding lists up to sign and subfield translation.

| Pass | Wall time in seconds | New classes | Class of first column | Change | Checkpoint |
|---|---:|---:|---:|---|---|
| [10](../results/height/projected/pass10/reduce.log) | [423.0](../results/height/projected/pass10/usage.log) | 509 | 5,032 | [GP](../results/height/projected/pass10/change.gp.gz) | [Hashes](../results/height/portable/pass10.sha256) |
| [11](../results/height/projected/pass11/reduce.log) | [403.2](../results/height/projected/pass11/usage.log) | 508 | 5,032 | [GP](../results/height/projected/pass11/change.gp.gz) | [Hashes](../results/height/portable/pass11.sha256) |
| [12](../results/height/projected/pass12/reduce.log) | [379.9](../results/height/projected/pass12/usage.log) | 510 | 7,067 | [GP](../results/height/projected/pass12/change.gp.gz) | [Hashes](../results/height/portable/pass12.sha256) |

We checked all 512 columns of each change. Selecting just the
first column would have missed the winner. The
[replay](../results/height/projected/pass12/replay.log) checks the
centered coordinates of column 6 against $x_{7070}$. The
[trace calculation](../results/height/projected/pass12/map.log)
recovered the [equation and map](../results/height/projected/pass12/reduced_poly.gp)
in [8.0 seconds](../results/height/projected/pass12/map-time.log).
The [root disks](../results/height/projected/pass12/affine.log)
give 514 distinct roots. Independently,
[GMP substitution](../results/height/projected/pass12/h11.log)
checks $g'^{257}f(\Psi/g')=0\bmod g$ against the scaled D193
input. Thus the [same field argument](projected.md#equations-for-the-same-field)
applies to $\beta$ and its invertible affine changes.

### Pair comparison through pass twelve

The [full comparison](../results/height/portable/pairs12.log) covers
**28,694,100 pairs of 7,576 classes**, an increase of 10,401,924
pairs. Exactly $\pm\beta$ attain the minimum among integral
generators in the union of these $K+Kx_i+Kx_j$. The
[replay](portable.md#replay-from-a-checkout) reconstructs the last
checkpoint along with this proof. The [time](../results/height/projected/pass12/verification-time.log)
includes all twelve changes of basis.

* The determinant norms are coprime for every pair, so the two
  coefficients and the translation belong to $R$ by
  [the coordinate test](pairs.md#why-denominators-cannot-help).
* Subtracting $1550000 I$ at each place leaves positive diagonals
  and determinants at least 3,280,791,894,425. Two nonzero
  coefficients with at least one outside $\{\pm1\}$ give
  $T_2\ge9300000$. The direct bound on sums and differences is
  8,671,750. Both weakest pair bounds occur at $(7069,7074)$.
* Individual projected diagonal entries are at least 3,311,281
  and 3,818,298 at the two places. A single coefficient outside
  $\{0,\pm1\}$ gives $T_2\ge4\cdot3311281$. Each single class
  other than $x_{7070}$ has projected squared length at least
  7,985,902. The two trace coordinates of $\beta$ determine zero
  as the unique nearest translation.

These statements concern those spans. The earlier comparison of
triples covers only the original 1,474 classes.

### Coefficient choices for the new generator

Each JSON file uses the [same constant-first convention](#equations-and-maps)
and includes its own field map. The signs below agree with the files.

| Generator | $T_2$ rounded | Max bits | Total bits |
|---|---:|---:|---:|
| [$\beta$](../results/height/projected/pass12/centered.json) | 7,959,068.88 | 3,377 | 935,256 |
| [$\beta+4\rho$](../results/height/projected/pass12/total.json) | 7,979,292.88 | 3,384 | 935,143 |
| [$7+14\rho-\beta$](../results/height/projected/pass12/budget.json) | 8,169,530.88 | 3,360 | 940,790 |
| [$6+15\rho-\beta$](../results/height/projected/pass12/height.json) | 8,192,144.88 | 3,360 | 940,261 |

Up to the previous $T_2$ record, only slopes $\pm1$ are possible
in this affine family by the individual diagonal bounds. For the
shift $\beta-a-b\rho$ the change in $T_2$ is

$$
514(a^2+2b^2)-4(107a+236b).
$$

The increase is an integer, so the two records give the cutoff
281,375. Of the [1,210 shifts](../results/height/projected/pass12/budget.log)
satisfying it, four minimize the maximum bit length. The third row
has the least $T_2$ among those four. The second row uniquely
minimizes total bits up to sign under this cutoff.

For the smallest **absolute coefficient maximum** without a $T_2$
cutoff, the [product test](centered.md#coefficient-height-in-each-affine-family)
excludes nonunit slopes and bounds the unit exponent in absolute
value by 5. The [affine comparison](../results/height/projected/pass12/affine.log)
bounds the shift coordinates by 66. Of 1,012 shifts passing the
product bound only four pass the constant-term test. Of the 44
remaining choices, the last row and its multiple by $1+\rho$ tie
up to sign. We give the one with fewer total bits.

The [power basis calculation](power-degree.md#the-pass-twelve-power-basis)
also rules out improving $\beta$ by an integral element of
relative degree at most 255 in $\beta$. A separate
[absolute test](power-degree.md#the-last-rational-power-for-pass-twelve)
forces degree 513 over $\mathbf Q$.

## Coefficient choices

The following computation concerns the pass-eight generator.
See [the pass-twelve table](#coefficient-choices-for-the-new-generator)
for the current choices.

For $\alpha+h+k\rho$, with $h,k$ integers, the increase in $T_2$ is

$$
514(h^2+2k^2)+4(74h-128k).
$$

The enclosures for passes six and eight give the integer cutoff
470,791 for this increase. The single-column bound above excludes
all other slopes up to sign. The [enumeration](../results/height/projected/pass8/budget.log)
checks 2,036 shifts. Exactly 26 attain the smallest maximum bit
length of 3,375. The unique minimum total length occurs at
$(h,k)=(3,-5)$.

To minimize the maximum absolute coefficient without a $T_2$
cutoff, the [affine search](../results/height/projected/pass8/affine.log)
uses the [product bounds](centered.md#coefficient-height-in-each-affine-family).
It excludes all nonunit slopes, restricts the unit exponent to
$-5,\ldots,5$ and bounds each shift coordinate by 62.
Of 1,205 shifts surviving the product test, 81 survive the
constant-term test. All 891 remaining polynomials are compared
exactly. Multiplying $\alpha+21-2\rho$ by $(1+\rho)^j$ for
$j=0,-1,1,-2$ gives the same optimal maximum up to sign. We
choose $j=0$ for the smallest total length among these four.
