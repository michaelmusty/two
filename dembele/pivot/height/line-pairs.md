# Can products on a single line give a shorter generator?

**22 December 2026.** Let $\theta$ be a root of the
[original equation](../../certificates/field-d193.md), $M=\mathbf Q(\theta)$
and $K=\mathbf Q(\rho)$ with $\rho=\sqrt2$. We recovered 128
quadratic functions from the [213-digit run](../../certificates/trace-d187.md).
Together with $1,\theta$ they give a space $W\subset M$ of dimension
130 over $K$.

**Among integral generators in $W$, the shortest is the centered
$\theta$, up to sign.** In fact every integral element of $W$ outside
$K+K\theta$ has $T_2>2^{1502}$. Since $\theta^2\in W$, this includes
every integral $a+b\theta+c\theta^2$ with $a,b,c\in K$ and $c\ne0$.
We impose no denominator bound in advance. Here $T_2$ is the
[sum of squared absolute values](polredabs-bound.md) over all embeddings.

The conclusion concerns explicit elements of the verified field. It
does not require a geometric identification of the field. The
[projected pass-eight generator](followup.md) already has much smaller
$T_2$ than the centered $\theta$. The canonical equation remains open.

## Which products are included?

Use the normalized values $u_T$ from D187, and the
[D188 scalar action](../../certificates/grouping-d188.md#cross-check-using-scalar-multiplication)
of $\mathbf F_{256}$ with generator $\gamma$ of mask 156.
For a line $L$ put

$$
 a(L)=\sum_{T\in L\setminus\{0\}} u_T,\qquad
 c_j(L)=\sum_{T\in L\setminus\{0\}} u_T u_{\gamma^j T}.
$$

The exponent $j$ is taken modulo 255. Exchanging the factors gives
$c_{-j}=c_j$, leaving 128 indices including zero. This accounts for
all products of two nonzero points on the line summed over simultaneous
scalar multiplication. Each ordered pair occurs once in
$\sum_{j=0}^{254}c_j=a^2$.

The [D189 test](../../certificates/precision-d189.md#local-reconstruction-from-the-matrices)
used 20 sums after grouping by doubling and inversion. Here we
use the [orientation from D202](../../certificates/oriented-traces-d202.md#1-recovering-the-quartic-sums-over-f).
Put $F=\mathbf Q(\zeta_{32})^+$, $\beta=\zeta_{32}+\zeta_{32}^{-1}$,
$\sigma(\beta)=3\beta-\beta^3$ and $\tau=\sigma^2$.
Work at $\beta\equiv69\bmod673$ so that $\rho=\beta^4-4\beta^2+2$
reduces to 283. We test the prediction that $\tau$ acts on scalar
indices by $j\mapsto4j$.

For each orbit $O$ of this action modulo sign, start at the least
representative $j$ and let $d=|O|$. The coefficient at $j$ can be
any element of $F$ fixed by $\tau^d$ if the remaining coefficients
are required to transform by $\tau$. A basis of the possible
coefficients over $K$ is $1,b,\ldots,b^{d-1}$ as follows.

| Orbit length $d$ | Number of orbits | $b$ | Columns |
|---:|---:|---|---:|
| 1 | 4 | 1 | 4 |
| 2 | 6 | $\beta^2-2$ | 12 |
| 4 | 28 | $\beta$ | 112 |

For length two, $(\beta^2-2)^2=2+\rho$ and $\tau$ negates
$\beta^2-2$. For length four, $\beta$ generates $F/K$.
With $s$ the D193 scale, our columns correspond to

$$
 z_{O,k}(L)=2s^2\sum_{i=0}^{d-1}\tau^i(b)^k c_{4^i j}(L)
 \qquad(0\le k<d).
$$

This includes the 38 unweighted orbit sums and their combinations,
including the 20 earlier sums. It excludes the products **off** the
line used for the [D190 basis](../../certificates/quadratic-d190.md),
and the [change of evaluation point](mixed112.md) to AC and CC.

## Recovery and checks

[The line calculation](line_pairs.py) computes the cyclic correlations
on the two fixed lines and one representative of each of the 15
longer Frobenius orbits. For a representative, order the 255 values
by the scalar exponent. Multiply that list by its reversal and add
the two pieces for each cyclic offset. Each coefficient lies in the
power basis modulo $X^{17}+X+131$. The code uses Kronecker substitution
with 33 slots per offset, each 4,096 bits wide, since
$255\cdot17\cdot673^{426}<2^{4096}$.

* Summing over lines reproduces the 255
  [D188 scalar correlations](../results/theta_d188/offsets.json)
  through all 213 digits. We also verify the square identity on each
  representative.
* With the stated weights all 128 relative traces fit the quadratic
  reconstruction test. Reversing the orientation fits 72. This
  checks the choice of weights at the given precision.
* [Recover the columns](line_recover.gp) by testing against
  $1,\theta,\ldots,\theta^{256}$ in the
  [known integral basis](portable.md#the-certificate). We verify a
  257-column minor of the test matrix is invertible modulo 673.
  As in the
  [AA control](mixed112.md#why-fewer-digits-suffice), the trace tests
  determine $Jz+r z$ modulo $673^{213}$, where $J$ multiplies by
  $\rho$ and $r$ is its chosen local value. For each entry use the
  [balanced generator](../../certificates/grouping-d188.md#what-the-uniqueness-test-proves)
  at 192 digits. The two coordinates have absolute value below
  $2^{890}$ and are unique within that box. Check the action of $J$
  and all trace congruences through the remaining 21 digits.
* At the stated scale, 124 columns have an odd coordinate. The
  extra factor of two in $2s^2$ matters. If $O_0$ is the orbit of
  zero, the recovered columns satisfy the **exact field identity**

$$
 z_{O_0,0}+2\sum_{O\ne O_0}z_{O,0}=2\theta^2.
$$

We define $W$ using the recovered integral vectors. Their identification
with the geometric expressions in characteristic zero is conditional.
The identity and the following bounds are exact for the vectors.

## Why cancellation cannot suffice

Put $Z=[\theta,z_{O,k}]$ and form the $514\times260$ integer matrix
$C=[1,\rho,Z,JZ]$ in the certified basis. The
[index and size checks](line_sizes.gp) give full column rank modulo
3 and 673. The determinants on the first and last 260 rows have gcd
$2^{435}$. The index of the column span in its saturation divides
that gcd. The Smith factors of the row module enlarged by
$2^{48}\mathbf Z^{260}$ have the following valuations.

| Exponent at 2 | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Multiplicity | 25 | 75 | 120 | 40 |

Enlarging truncates each exponent at 48. None reaches 48, and
their sum is 435. Thus the index is exactly $2^{435}$ and every
integral $x=Cv$ in the rational span satisfies $8v\in\mathbf Z^{260}$.

Let $b_j$ be the largest bit length in column $j$ of $C$ and
$D=\mathrm{diag}(2^{b_j})$. Every quadratic column, including its
multiple by $\rho$, has $b_j\ge831$. With $H$ the trace pairing
matrix, take 260 independent rows of $HC$ modulo 673 and denote the
corresponding integer matrix by $R$. Round an approximate inverse
of $RD^{-1}$ to a dyadic matrix $U$ with denominator $2^{160}$.
The code checks exactly in maximum absolute row sum norm that

$$
 \|URD^{-1}-I\|_\infty<1/2,\qquad \|U\|_\infty<2^{62}.
$$

Every integral basis element has length below $2^{14}$ by the
[certified embeddings](torsion.md#size-of-the-coordinates). The
proposed lengths are below $2^{13}$ and the entry errors are
below $2^{-100}$. Cauchy–Schwarz bounds every entry of $Hx$
by $2^{14}\sqrt{T_2(x)}$. Since $Rv$ consists of selected entries
of $Hx$, the residual bound gives, for $x\ne0$,

$$
 \|Dv\|_\infty \le 2\|URv\|_\infty
 < 2^{77}\sqrt{T_2(x)}.
$$

A nonzero quadratic coefficient has magnitude at least $1/8$.
This forces $\sqrt{T_2(x)}>2^{831-3-77}=2^{751}$.
In the remaining space $K+K\theta$ the
[exact comparison](mixed112.md#comparing-the-integral-combinations)
gives the centered $\theta$ uniquely up to sign, with
$T_2<3.045\cdot10^{244}$. This proves the claimed minimum.

## Replay on Châtelet

Use the [portable prerequisites](portable.md#replay-from-a-checkout)
and SageMath 10.3 with gmpy2. From `dembele/pivot/height`, run

```bash
work=$(mktemp -d)
bash replay_portable.sh order "$work/order"
bash replay_torsion.sh "$work/order" "$work/torsion"
bash replay_line_pairs.sh "$work/order" "$work/torsion" "$work/pairs" > "$work/check.log"
cmp "$work/check.log" ../results/height/linepairs/check.log
```

The [transcript](../results/height/linepairs/check.log) includes
the digest of `pairs.gp`, with $2\theta$ first followed by the
128 vectors in increasing order of the least orbit representative
and then of $k$. The first two commands can be skipped if their
verified outputs are available. No new torsion lifts are needed.
With those outputs available, the replay on Châtelet took 5 minutes
27 seconds on 22 December.
