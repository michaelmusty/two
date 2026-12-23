# Why a shorter generator needs the last power

**22 December 2026.** Let $\alpha$ be the
[shortest generator found so far](../results/height/projected/pass8/centered.json)
for the [degree-514 field](../../certificates/field-d193.md) $M$.
Put $K=\mathbf Q(\rho)$ and $R=\mathbf Z[\rho]$ with $\rho=\sqrt2$.
Since $[M:K]=257$, every element has a unique expression

$$
 x=c_0+c_1\alpha+\cdots+c_{256}\alpha^{256},\qquad c_i\in K.
$$

**Every integral generator shorter than $\alpha$ must have
$c_{256}\ne0$.** If we omit the last power, the unique shortest
integral generator up to sign is $\alpha$ itself, with
[$T_2$ about 8,240,444](followup.md#equations-and-maps).
In fact, degrees 2 through 255 give $T_2\ge25\,352\,323\,980$.
We allow arbitrary coefficients in $K$ subject only to $x$ being
integral.

For any $c\in K$ let $d(c)$ be the odd part of the least positive
integer $m$ for which $mc\in R$. Beating $\alpha$ requires
$d(c_{256})>2^{3339}$. For **every** generator with $T_2<3190$,

$$
 d(c_{256})>2^{3350}.
$$

This includes [every canonical generator](polredabs-bound.md).
Consequently searching the entire order $R[\alpha]$ cannot improve
the record. The last-power condition leaves a search in the full
ring of integers. It does not prove global minimality.

## The last rational power for pass eight

**23 December 2026.** The [new integral basis](pari_long/README.md#the-pass-eight-order)
gives a corresponding statement over $\mathbf Q$ for pass eight.
Write the same integral generator uniquely as

$$
 x=P(\alpha)=\sum_{j=0}^{513}q_j\alpha^j,\qquad q_j\in\mathbf Q.
$$

**Any improvement must have $q_{513}\ne0$.** The odd part of its
denominator must exceed $2^{3339}$, and must exceed $2^{3350}$ if
$T_2(x)<3190$.

Indeed, the computed triangular integral basis begins with
$1,\alpha,\ldots,\alpha^{511}$. The next element is an integer
polynomial in $\alpha$ divided by 2, of degree 512. The last
element has degree 513. By uniqueness of rational power coordinates,
an integral element of degree at most 512 uses only the first 513
basis elements. Doubling it puts it in $\mathbf Z[\alpha]$.

Take $m$ to be the positive denominator of $q_{513}$ in lowest terms,
with $m=1$ for zero. The integral element
$m x-(m q_{513})\alpha^{513}$ has degree at most 512. Consequently
$2m x\in\mathbf Z[\alpha]$. Reducing an integer polynomial for
$2m x$ modulo the monic relative equation of $\alpha$ over $R$
shows that $2m c_{256}\in R$. So $d(c_{256})$ divides the odd part
of $m$, and the two bounds above follow from the relative result.
This still leaves the elements involving the last power to search.

## Eight choices of starting generator

The same conclusion about degree holds separately for every $z$
in the table, replacing $\alpha$ by $z$ throughout the expression
for $x$. For degrees through 255 the minimum is attained precisely
at the centered $z$ and its negative. Centering subtracts the
nearest element of $R$ to the relative trace divided by 257,
rounding the two coordinates separately.

The first column links to the equations for $z$. We use the original
sign of the saved relative polynomial. Changing sign or translating
by an element of $R$ preserves the spaces of given degree and the
denominator of the leading coefficient. The last column gives $b$
such that $d(c_{256})>2^b$ when $T_2(x)<3190$ and $x$ generates $M$.

| Starting generator | Index exponent $E$ at 2 | Lower bound for $T_2$ in degrees 2 to 255 | $b$ |
|---|---:|---:|---:|
| [Projected pass eight](../results/height/projected/pass8/reduced_poly.gp) | 1 | 25,352,323,980 | 3,350 |
| [Pass seven, column 4](../results/height/projected/pass7/col4/reduced_poly.gp) | 0 | 17,342,914,262 | 3,373 |
| [Projected pass six](../results/height/projected/pass6/reduced_poly.gp) | 0 | 17,109,651,445 | 3,379 |
| [Projected pass three](../results/height/projected/pass3/reduced_poly.gp) | 255 | 15,848,135,879 | 3,130 |
| [BKZ-60 pass nine](../results/height/center60/pass9/reduced_poly.gp) | 0 | 25,579,675,246 | 3,456 |
| [BKZ-60 column 5](../results/height/center60/col5/reduced_poly.gp) | 0 | 38,791,909,066 | 3,391 |
| [BKZ-60 column 1](../reduce/results/bkz60/reduced_poly.gp) | 1,083 | 1,605,516,945 | 2,322 |
| [D193](../../certificates/field-d193.md#result) | 21,521 | $2^{1532}$ | 91,529 |

The lower bound in the third column is weakest at degree two in
every row. These comparisons are within each individual space.
They do not cover sums of powers of different generators. The
[products on one torsion line](line-pairs.md) give a separate
space containing the D193 square.

## What controls the denominators?

Fix one of the eight generators $z$ and write $x=P(z)$ integral,
with $P\in K[X]$ of degree $k\le256$. Let $f$ be the relative monic
polynomial of $z$. We use its discriminant $\Delta$ and first
principal subresultant $J$ with $f'$ as defined in
[D193, §2](../../certificates/field-d193.md#2-exact-certificate-for-the-two-determinants).

**Odd primes.** In all eight cases the norms of $\Delta$ and $J$
have gcd a power of two. Thus at each odd prime of $R$, the
[reduction of $f$](../../certificates/field-d193.md#3-why-every-odd-prime-is-unramified)
has at least 256 distinct roots over the algebraic closure of the
residue field. Otherwise $f$ and $f'$ would have a common divisor
of degree at least two, forcing both determinants to vanish.

If some coefficient of $P$ has negative valuation there, multiply
$P$ by the smallest positive power of a local uniformizer that
clears the coefficients. The resulting polynomial has nonzero
reduction. Yet it vanishes on every reduced root of $f$, since all
the corresponding conjugates of $x$ are integral. This is impossible
for $k\le255$.

**The prime over 2.** Let $E$ be the exponent of 2 in the absolute
index $[\mathcal O_M:R[z]]$. The tower discriminant formula gives

$$
 2E=v_2(|N_{K/\mathbf Q}\Delta|)-(2913-3\cdot257).
$$

Here the absolute field discriminant is $2^{2913}$ and $K$ has
discriminant 8. Localize at $(\rho)$ and write $h$ for the smallest
nonnegative exponent making $\rho^h P$ integral there. We claim

$$
 (257-k)h\le E.
$$

For $h>0$, reduce $\rho^hP$ modulo $\rho$. This gives a nonzero
polynomial of degree at most $k$. Its multiples by $1,X,\ldots,X^{256-k}$
are linearly independent and still have degree at most 256. In
power coordinates their matrix thus has a unit maximal minor.
Consequently the classes of $x,zx,\ldots,z^{256-k}x$ in the localized
quotient $\mathcal O_M/R[z]$ generate a copy of
$(R/(\rho^h))^{257-k}$. Indeed a relation must have all coefficients
divisible by $\rho^h$ by that minor. The quotient has order $2^E$,
giving the inequality. For pass eight $E=1$, so through degree
255 all coefficients already belong to $R$.

## From root distances to a lower bound

At each of the two real places $\sigma$ of $K$, choose a set $U$
of $k+1$ roots of $f^\sigma$. Lagrange interpolation gives the
leading coefficient

$$
 \sigma(c_k)=\sum_{u\in U}
 \frac{P^\sigma(u)}{\prod_{v\in U,\ v\ne u}(u-v)}.
$$

Write $m_\sigma$ for a lower bound on the smallest squared absolute
value of a denominator in this sum. Let $T_\sigma$ be the contribution
to $T_2(x)$ of all 257 embeddings above $\sigma$. By Cauchy–Schwarz,

$$
 T_\sigma\ge \frac{m_\sigma|\sigma(c_k)|^2}{k+1},\qquad
 T_2(x)\ge
 \frac{2\sqrt{m_+m_-}}{k+1}|N_{K/\mathbf Q}(c_k)|.
$$

The second inequality uses the arithmetic and geometric means on
the two contributions. Write $A_k$ for an integer lower bound on
the factor in front of the absolute norm.

[The calculation](power_degree.py) uses the
[certified root disks](affine.md#certified-disks) at each place.
For D193 these describe the roots divided by the scale $s$.
For the other cases take $s=1$. On the grid of denominator $2^{40}$
each component error is at most two grid units. Subtract four units
from each absolute component difference, stopping at zero. Sum the
squares, convert from grid units and round down to multiples of
$2^{-32}$. This bounds squared distances from below.

Start at a point of greatest grid modulus. Repeatedly take the
point maximizing the product of the distance bounds to the selected
points. Only the resulting sets matter for the proof. At each step
compute the smallest product within the selected set, with each
point compared to all the others. Multiply by $s^{2k}$ to obtain
$m_\sigma$. The code rounds the square root down in integer
arithmetic.

For $2\le k\le255$, the denominator bounds imply
$|N(c_k)|\ge2^{-h}$. Hence

$$
 T_2(x)\ge A_k\,2^{-\lfloor E/(257-k)\rfloor}.
$$

We round down again and take the minimum across the 254 degrees.
In every row this exceeds the centered length squared.

For $k=1$ we repeat the [affine test](centered.md#coefficient-height-in-each-affine-family).
A slope with a denominator at $\rho$ forces $(z-r)/\rho$ to be
integral for some $r\in\{0,1\}$. The relative trace fixes $r$
modulo $\rho$, and $N(f(r))$ would be divisible by $2^{257}$.
The recorded valuation is smaller in every case. An integral
slope other than $0,\pm1$ has sum of squared real images at least
4. Four times the smaller of the two sums of squared deviations
from the mean already exceeds the centered $T_2$. For $\pm1$ the
nearest translation is unique because 257 is odd. Constants cannot
generate $M$.

## How large must the last denominator be?

For $k=256$, write $c=c_{256}$ and let $B$ be the odd part of the
norm of the denominator ideal $\{u\in R:uc\in R\}$. The bound
$h\le E$ still holds, so $|N(c)|\ge1/(2^E B)$ and

$$
 B T_2(x)\ge A_{256}/2^E.
$$

In general $B\le d(c)^2$. For the seven reduced equations we
obtain **equality $B=d(c)$** by a further check. An odd prime
ideal in the denominator divides $\Delta$, since the reduction
of $f$ has at most 256 distinct roots there. The two integer
coordinates of $\Delta$ have gcd a power of two. Thus no inert
odd prime can occur, and at a split prime only one of the two
prime ideals can occur. Its norm is the rational prime, whose
exponent in $d(c)$ is exactly the exponent in the ideal.
For D193 we use only $B\le d(c)^2$.

In pass eight the right side of the displayed inequality is at
least $2^{3362}$. Using the full integer bound before rounding
to a power of two gives the two cutoffs stated at the start. The
condition concerns the expression of a generator in this power
basis. It places no lower bound on the size of the coefficients
of its minimal polynomial.

## Replay on Châtelet

Use SageMath 10.3 with gmpy2, a C compiler and Sage's FLINT and
GMP libraries. From the repository root run

```bash
log=$(mktemp)
sage -python -B dembele/pivot/height/power_degree.py > "$log"
cmp "$log" dembele/pivot/results/height/powers/check.log
```

The [transcript](../results/height/powers/check.log) gives both
norm valuations, the bit bounds for the reconstructions and
the comparisons. This run took 3 minutes 23 seconds on Châtelet
on 22 December. The seven reduced equations use two separate
calculations. We [reconstruct](../theta/discriminant193.py)
both determinants by polynomial division above $2^{60}$, then
[verify](../theta/verify193.c) them using resultants and polynomial
inverses at split primes between $2^{59}$ and $2^{60}$. The
[D193 determinant bound](../../certificates/field-d193.md#height-bound)
is evaluated anew for each input. Each prime product exceeds twice
the coordinate bound. The D193 row reuses its
[existing certificate](../results/theta_d193/discriminant.json)
and [independent check](../results/theta_d193/independent.json).

The field identifications come from the earlier substitution tests
for [passes seven and eight](followup.md#equations-and-maps),
[pass six](projected.md#equations-for-the-same-field),
[pass three](../results/height/projected/pass3/h11.log) and
[the three BKZ-60 generators](centered.md#field-maps-and-the-three-output-files).
The replay uses those results and the field discriminant as inputs.
It takes no torsion values or geometric assumptions.
