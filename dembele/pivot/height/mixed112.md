# Recovering a line sum in the known degree-514 field

**23 December 2026.** The 112-digit run recovered both new columns.
**Centering the original generator still gives the shortest integral
generator up to sign in the full span of AA, AC and CC over
$\mathbf Q(\sqrt2)$, including translations.** The
[pass-eight record](followup.md#equations-and-maps) is unchanged.

We can recover all 514 integral coordinates of
the original generator $\theta$ and the denominator of its unscaled
line sum AA from **104 digits at 673**. The denominator search takes
no list of candidate primes. The same answer passes the remaining
eight digits. This is a test using the [known root field](portable.md)
and the [original AA archive](../../certificates/trace-d187.md).

## Completed comparison

For each [line sum](mixed673.md), write the recovered fraction as
$z/d$ in the verified integral basis, with $d$ the least positive
integer clearing all 514 coordinates. The [full transcript](../results/height/mixed112/final.log)
gives the first successful precision for finding $d$ without any
prescribed factors and the number of additional digits checked at
673. Use the [products $q_A,q_C$](cover.md#implication-for-the-mixed-sum)
from the cover calculation.

| Sum | First recovery | Extra digits | Denominator $d$ | Minimum $T_2$ in the individual span, rounded |
|---|---:|---:|---|---:|
| AA | 104 | 8 | $2^{31}3^{24}q_A^4$ | $3.044918\cdot10^{244}$ |
| AC | 104 | 8 | $2^{34}3^{20}(q_Aq_C)^2$ | $1.091492\cdot10^{248}$ |
| CC | 108 | 4 | $2^{37}3^{16}q_C^4$ | $3.364812\cdot10^{256}$ |

The numerator of CC has 460-bit coordinates, outside the 450-bit
box at 104 digits. When supplied with multiples of the predicted
denominators, the separate rounding test succeeded for all three
at 104 digits. After reduction the two methods agreed exactly.

All odd parts match the prediction. AC saves four powers of 3 but
needs one more power of 2 than the [cutoff of 33](local.md).
Indeed $d_{AC}/d_{AA}=8(q_C/q_A)^2/81=1.5078549\ldots$ and
$d_{CC}/d_{AA}=(d_{AC}/d_{AA})^2$. The denominator comparison alone
would leave open cancellation in a combination.

For the three numerators and 1, together with their multiples by
$\rho=\sqrt2$, **all eight Smith factors are 1**. Thus every integral
combination already has coefficients in $\mathbf Z[\rho]$ in this
basis. The [minimum calculation](#comparing-the-integral-combinations)
tests the three individual spans, AA with AC, and all three together,
always including the quadratic subfield. In both joint comparisons
the centered AA numerator wins up to sign. In the CC span alone
the winning multiplier is $\rho-1$ up to sign, followed by centering.
The proof is exact for the recovered elements. Equality with the
geometric sums in characteristic zero is still conditional.

### Run and verification

The [242 batch receipts](../results/height/mixed112/batches.json)
cover all 3,855 CC records. With 16 workers on Châtelet the main
run took 13 h 30 min, from 18:08 UTC on 22 December to 07:38 UTC
on 23 December. Including the one-record pilot gives 13 h 32 min
elapsed and 211.66 CPU-hours summed over the batches. These times
belong to the later reduction search. The [original discovery](../../../writeup/timings.md)
used different runs.

A fresh replay from the [CC values](../results/height/mixed112/values.jsonl.gz)
and the prepared order, traces and embeddings took 31 seconds.
All 3,855 labels, signs and square identities passed. The moments,
recovered columns and minimum certificates matched the automatic
analysis byte for byte.

## Why fewer digits suffice

The [original construction](../../certificates/production-d191.md)
had to recover a field. Now we know its ring of integers, its
multiplication by $\theta$ and the correspondence between its roots
and the AA sums at 673. For a new sum we need one element of the
field. The 257 relative traces against powers of $\theta$ provide
enough data. The only size assumptions in the following uniqueness
test concern the coordinates of that element and its denominator.

Write $K=\mathbf Q(\rho)$ with $\rho=\sqrt2$, $M=K(\theta)$,
$p=673$, $q=p^{112}$ and let $r$ be the root of 2 modulo $q$
congruent to 283 modulo $p$. For a line $\ell$ write $x_\ell$
for its AA sum multiplied by the [D193 scale](../../certificates/field-d193.md#result).
For the column of unscaled sums $v_\ell$ under test form

$$
t_j=\sum_{\ell} x_\ell^j v_\ell \pmod q,\qquad 0\le j\le256 .
$$

[The moment calculation](mixed_coordinates.py) uses the two fixed
lines and one representative of each of 15 orbits of length 17.
In the longer orbits use the trace in the unramified ring with
modulus $X^{17}+X+131$. We check $t_0$ separately by summing
the traces over all 3,855 point representatives.

In the [certified absolute integral basis](portable.md#the-certificate),
write $J$ for multiplication by $\rho$, $T$ for multiplication by
$\theta$ and $F$ for the two rows of the relative trace in the
basis $1,\rho$. The [preparation](mixed_prepare.gp) constructs a
$257\times514$ matrix $D$ with rows $(1,r)FT^j\bmod q$. We check
$DJ=rD$ modulo $q$ and an invertible 257-column minor modulo $p$.
If the line sums are represented by $z/d$, with integral column
$z$ and positive integer $d$ prime to $p$, then

$$
D z=d t\bmod q.
$$

[Solve](mixed_recover.gp) $Du=t$ by lifting a solution one digit
at a time on the chosen minor. The vector $w=(J+rI)u\bmod q$ is
independent of the lift. Indeed, the two projectors $(I\pm J/r)/2$
give complementary free summands of rank 257 over the local ring.
Their ranks follow by reduction modulo $p$, since $J^2=2I$,
$\mathrm{Tr}(J)=0$ and $514<p$. The minus summand is killed by
$D$, and the plus summand maps isomorphically by surjectivity.
Consequently

$$
 (Jz)_i+r z_i=d w_i\bmod q,\qquad 1\le i\le514.
$$

This argument works at every smaller precision too. Although we
compute $w$ once, its reduction to $k$ digits uses only those digits
of $t$ and the field data.

## Finding the denominator

For $m=p^k$, use the [balanced generator](../../certificates/grouping-d188.md#what-the-uniqueness-test-proves)
$a+b\rho$ of the kernel of evaluation at $r$ modulo $m$.
Its absolute norm is $m$. For a proposed denominator $d$, each
residue $d w_i$ determines at most one pair $(x_i,y_i)$ satisfying

$$
 x_i+r y_i=d w_i\bmod m,\qquad |x_i|,|y_i|<H,
 \qquad 2H(|a|+2|b|)<m .
$$

Divide the residue by $a+b\rho$ and round both coordinates of
the quotient. Subtract the corresponding multiple of $a+b\rho$.
The inequality bounds both rounding errors by less than one half.
The resulting vectors must satisfy $x=Jy$, and $y$ must pass
the original trace equations through all 112 digits.

To determine $d$ itself, [use the first eight positions](mixed_free.gp).
In dimension 17 take all vectors

$$
 (2^{32}d,x_1,y_1,\ldots,x_8,y_8)
 \quad\text{with}\quad x_i+r y_i=d w_i\bmod m .
$$

Let $L$ be the basis matrix after PARI's LLL reduction, with
vectors as columns. Check that the change of basis is unimodular
and invert $L$ exactly. For every row after the first of $L^{-1}$,
check that its absolute row sum times $H$ is below 1. Then any
lattice vector of maximum absolute coordinate below $H$ is an
integer multiple of the first column. Indeed, the remaining
coefficients are integers of absolute value below 1.

Orient the first column to have positive denominator $d_0$.
Recover all coordinates of $z_0$ by rounding and check the
first eight pairs against that column. Require $\gcd(d_0,z_0)=1$,
where the gcd includes all entries of $z_0$. For uniqueness beyond
the first eight positions, set

$$
 B=\max\{\|Jz_0\|_\infty,\|z_0\|_\infty\},\qquad
 g=\left\lfloor\frac{H/2^{32}-1}{d_0}\right\rfloor.
$$

Any competing denominator below $H/2^{32}$ equals $j d_0$ for
$1\le j\le g$. At any position the difference of the competing
pair and $j$ times the recovered one is divisible by $a+b\rho$.
We check $(|a|+2|b|)(H+gB)<m$. Both coordinates after division
are integers of absolute value below 1, hence zero. Thus **the
fraction is unique throughout this box**. The code also permits a
repeat with 16 positions if eight are inconclusive.

### Control on AA

Each entry below is an exponent. The denominator and the maximum
coordinate of $z,Jz$ must be strictly below the indicated power of 2.
The fourth column bounds the largest tested row sum times $H$.
The last column applies to the separate rounding test when a
denominator is supplied.

| Digits | Denominator | Coordinate | Row sum times $H$ | Fixed denominator coordinate |
|---:|---:|---:|---:|---:|
| 104 | 418 | 450 | $-9$ | 486 |
| 108 | 433 | 465 | $-13$ | 505 |
| 112 | 448 | 480 | $-17$ | 524 |

All three [checks](../results/height/mixed112/check.log) give exactly
$z_0=\theta$ with coordinate bit lengths 439 and 441 for $z_0,Jz_0$.
The denominator is exactly $2^{31}3^{24}q_A^4$ with
[$q_A$ as before](cover.md#implication-for-the-mixed-sum).
The field and the weights $x_\ell$ use the original scale. This
tests recovery of the fraction from the moments, with that same
field as reference. It gives no independent proof of the geometric
interpretation. Perturbing digit 111 of $t_0$ after training at
104 digits causes rejection.

For a second test we supply multiples of the predicted denominators.
We allow $2^{55}$ at 2 for all three columns and use odd parts
$3^{24}q_A^4$, $3^{20}(q_Aq_C)^2$, $3^{16}q_C^4$ for AA, AC, CC
respectively. Remove common factors of the scale and all numerator
coordinates. We require both methods to agree whenever both succeed.
A failure in either size range leaves larger possibilities open.

## Evaluating two new functions with one lift

At each nonzero label, the point values satisfy $(AC)^2=AA\cdot CC$.
Reuse the 213-digit AA archive, compute only CC, and lift the sign of AC from
the [common pencil at 673](mixed673.md). All three residues are
nonzero and 673 is odd, so Hensel lifting is unique. We compute an
inverse square root of $u=AA\cdot CC$ starting with the inverse of
the stored AC residue, doubling the precision by
$v\mapsto v(3-uv^2)/2$. Check $(uv)^2=u$ and the sign modulo 673.
Only then do we sum over each line.

[The Magma builder](mixed_lift.py) uses the [Newton lift](../../certificates/trace-d187.md#pilot-and-production-run)
and [precision changes](../theta/56_Y_precision.m) of D187 and D190.
For CC it uses the [section spaces at C](functions17.md#a-mixed-evaluation-on-the-genus-64-curve).
The two spaces of quadrics through $Z$ and $2B_3$ are intersected
by taking the kernel of the stacked matrices with opposite signs.
At each stage we check the ranks and the lifted kernel identities.

### A second determinant formula

For the [D186 setup](../../certificates/weil-y-d186.md#a-rational-evaluation-point)
write $M_0$ for the degree-66 bundle on the curve $Y$, and $D_0$
for a varying degree-63 evaluation point. Put
$S=H^0(Y,D_0+M_0)$. For base point free pencils $(a,b)$ on
$M_0$ and $(A,B)$ on $M_0+T$ with $2T=0$, use a fixed
trivialization of $2T$. Form the ratio of the determinants of the
maps $S^3\to H^0(Y,D_0+3M_0)$ given respectively by

$$
 (A^2,AB,B^2),\qquad (a^2,ab,b^2).
$$

Call it $R(D_0)$. The two relations $(-B,A,0)$ and $(0,-B,A)$
give the kernel of the first map of sheaves as two copies of
$\mathcal O_Y(D_0+T)$. This follows locally where either section
is nonvanishing. The untwisted kernel is two copies of
$\mathcal O_Y(D_0)$. The other two bundles in each sequence
have vanishing first cohomology by degree. Taking determinants
in families therefore gives divisor
$2(\Theta-T)-2\Theta$ for $R$ by the determinant description
of theta. Hence it differs from the [Weil function](../../certificates/theta-proposal-d186.md)
by a constant. Evaluating at our two points with the same pencils,

$$
 \frac{R(D_C)}{R(D_A)}=\frac{AC}{AA}.
$$

[The ratio check](mixed_ratio.m) uses the same 198 evaluation
positions throughout. Normalize the $66\times198$ matrix for $S$
to $[I\mid L]$. Divide columns of the twisted determinant by $B^2$
and put $r_j=A_j/B_j$. These column factors cancel between the two
evaluation points. Eliminate the first 66 columns using the bottom
block. Subtract $r_i$ times middle row $i$ from top row $i$.
For $U_{ij}=L_{ij}(r_{66+j}-r_i)$ the remaining determinant is
the stack of $U\,\mathrm{diag}(r_{67},\ldots,r_{198})$ above $U$.
The code checks the untwisted control and all required units.

The [pilot](mixed_pilot.py) compares both methods at labels $(1,0)$
and $(0,244)$ through 112 digits and at $(1,1)$ through eight.
It also repeats $(1,0)$ with a changed pencil. All comparisons
agree. Both methods share the Newton inputs. For the two full
comparisons the CC calculation took about 101 and 102 CPU seconds
per point after setup, versus 107 and 108 for the quotient.
We use CC in production, with the checks of D187.

## Comparing the integral combinations

The [span calculation](mixed_span.gp) accepts the integral numerators
of any recovered columns. In particular **among all integral generators
in $K+K\theta$, the centered $\theta$ is shortest up to sign**.
Its relative trace is $-17+127\rho$ after centering, and

$$
3.0449177467\cdot10^{244}\le T_2\le3.0449177468\cdot10^{244}.
$$

This covers arbitrary slopes and translations in $K$. The result
follows directly from the original field. It makes no assumption
on either new column.

Form $C$ from the numerators and their products by $\rho$, with
$E=[1,\rho]$ last, all in integral coordinates. Take the row
Hermite basis $R$ of $C$ and check that $CR^{-1}$ is integral with
last columns $E$. This gives every integral vector in the rational
span, since $Cw$ is integral precisely when $Rw$ is integral.
For AA the four Smith factors are all 1.

For the remaining columns $L$ project off the subfield by forming
$P=257L-EFL$. Compute the proposed Gram matrix $G$ of $P/257$
using the [certified embeddings](torsion.md#replay-on-châtelet).
Use the ordinary weight 1 on real rows and 2 on each real and
imaginary row for a conjugate pair. Apply an integral change of
basis proposed by LLL, verifying determinant $\pm1$, and recompute
$G$ for the changed columns.

If $P$ has $m$ columns and $N=514$, bound the relative norm error by
$\epsilon$ with

$$
\epsilon^2\ge
\frac{2Nm\,2^{-200}}{257^2}
\sum_j \|P_j\|_1^2 (G^{-1})_{jj}.
$$

Indeed, each embedding entry has error below $2^{-100}$. For any
vector $v$, use $|v_j|^2\le(G^{-1})_{jj}v^tGv$, the triangle
inequality and Cauchy–Schwarz on the $m$ terms. Thus the true squared
projected norm lies between $(1\pm\epsilon)^2 v^tGv$.

For a projected vector take the unique nearest lift by centering the
two relative trace coordinates in $[-128,128]$. The exact term to add
for centered trace $u+v\rho$ is $2(u^2+2v^2)/257$. The first column
with the maximum centering term supplies an upper bound $U$.
Enumerate all nonzero integer vectors up to sign satisfying
$v_j^2\le U(G^{-1})_{jj}/(1-\epsilon)^2$. Require strict separation
of the best interval. For AA the coefficient bounds are $1,0$.

[An artificial test](mixed_controls.sh) uses the known reduced
columns $x,y$ from the [order certificate](portable.md#the-certificate)
in place of new data. The columns $\theta,\theta+8x,\theta-32x+16y$
must yield the pass-six generator up to sign after saturation.
The winning expression has coefficient denominator 16. This tests
the division step needed for the [degree-17 example](functions17.md#minimum-for-all-six-products-together).

## Replay on Châtelet

### Checks using the public repository

Use the [portable prerequisites](portable.md#replay-from-a-checkout)
in `dembele/pivot/height`. The first two commands build the order
and verify the embeddings. Reuse their output directories if available.
The remaining checks use Python 3 and PARI/GP 2.17.4.

```bash
work=$(mktemp -d)
bash replay_portable.sh order "$work/order"
bash replay_torsion.sh "$work/order" "$work/torsion"
(
  set -e
  echo Pilot
  python3 -B mixed_pilot.py
  bash mixed_order.sh "$work/order" "$work/prep" "$work/torsion"
  bash mixed_check.sh "$work/prep" "$work/control"
  bash mixed_controls.sh "$work/prep" "$work/control" "$work/fixtures"
  echo 'All short-lift controls passed'
) > "$work/check.log"
cmp "$work/check.log" ../results/height/mixed112/check.log

data=../results/height/mixed112
echo "43ec9ca6937f47c6f1ac230cf504b73f2b8d2089ce5fe6331b6a493903ef9aef  $data/values.jsonl.gz" | sha256sum -c -
bash mixed_check.sh "$work/prep" "$work/full" "$data/values.jsonl.gz" > "$work/full.log"
cmp "$work/full.log" "$data/final.log"
echo "4b1373839a8ff014bc58132615ab5f3dd0d0425865b054774b8b33d74a63e1a9  $work/full/columns.gp" | sha256sum -c -
```

The [pilot records](../results/height/mixed112/pilot.json) contain
unscaled CC and quotient coefficients in increasing powers of the
degree-17 generator. The replay checks them against the AA archive
and all three residues. The full replay uses the saved CC values
and lifts AC from the three residues and AA. Neither check needs
the original model.

### Recomputing the pilots and lifting all points

The following commands use Magma V2.30-1 and the original D187 inputs
on Châtelet, including the model at 213 digits and 16 files of torsion
labels. The [staging script](mixed_stage.py) checks all 22 input
digests and reuses the D187 workers and controller in a separate
directory. Use a fresh destination for a new run.

```bash
parent="$HOME/two_remote_magma/pivot_lift"
run="$parent/theta_ac112"
python3 -B mixed_pilot.py --model "$parent/prec_213"
python3 -B mixed_stage.py "$run"
(
  set -e
  cd "$run"
  python3 -B -u worker187.py 0 1 1 --move --group pilot
  python3 -B -u campaign.py --jobs 16 --batch 16
)
bash mixed_check.sh "$work/prep" "$work/final" "$run/values.jsonl.gz"
```

For status run `python3 -B campaign.py --status` in the run directory.
If interrupted, restart the controller there with the same arguments
after the old workers have stopped. It checks completed rows and
resumes at the missing records. The analysis compares every available
single column, the AA and AC pair if present, and the full span of
the recovered columns. If a column fails both recognition tests it
is omitted. Check the output for each name before interpreting a
minimum. Recognition alone will not prove that a candidate equals
the geometric sum in characteristic zero.

### Off-host recovery

On the Mac, [the backup script](mixed_backup.py) uses the existing
CoCalc configuration. It copies only complete rows checked on
Châtelet and checks the transfer hashes. Run from the same source
directory as above.

```bash
backup=../results/height/mixed112/backup
python3 -B mixed_backup.py "$backup" --watch
```

The watcher polls every four minutes while connected. Repeating
the command resumes copying. If the Mac sleeps, the calculation
on Châtelet continues independently. After a server loss, restore
the original model and labels from the [D187 backup](../theta/backup187.py),
stage a fresh `theta_ac112`, and copy the backup directory there
or to another readable location. With the copied directory as
`$backup`, run the following from the source directory on Châtelet.

```bash
python3 -B mixed_backup.py "$backup" --restore "$run"
(cd "$run" && python3 -B -u campaign.py --jobs 16 --batch 16)
```

The restore verifies the pilot receipt and every recovered record
before a restart. The backup files and original model remain separate
from the public repository.
