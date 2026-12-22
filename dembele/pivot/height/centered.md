# Three generators of the degree-514 root field

Let $K=\mathbf Q(\rho)$ with $\rho=\sqrt{2}$, and put $R=\mathbf Z[\rho]$.
Write $M$ for the [D193 root field](../../certificates/field-d193.md).
The [bound on the canonical polynomial](polredabs-bound.md) gives
$T_2<3190$ and at most 777 bits per coefficient. Here
$T_2(\alpha)=\sum_\sigma|\sigma(\alpha)|^2$ counts every embedding,
including both members of each complex pair.

## What the equations accomplish

Use $A$ and $B$ for columns 1 and 5 after eight passes at block size 60,
and $C$ for column 2 after the ninth pass. The
[first search](../results/height/center60/rank.log) and
[ninth pass](../results/height/center60/pass9/rank.log) used the
[same screening code](rank.py). The [tenth pass](../results/height/center60/pass10/rank.log)
retained the same best candidate by $T_2$. Its
[integer coordinates](../results/height/center60/compare.log) agree
with those of $C$. The table shows the exact coefficient
bit lengths of the absolute equations. The displayed values of $T_2$
are rounded to two decimal places.

| Generator | $T_2$ | Max bits | Total bits |
|---|---:|---:|---:|
| [Original BKZ-60 element $A$](../reduce/results/bkz60/reduced_norm_poly.json) | 10,362,276.90 | 3,439 | 961,548 |
| [$4-A$](../results/height/center60/col1/budget.json) | 10,354,996.90 | 3,434 | 960,774 |
| [$(\rho-1)(B-33+3\rho)$](../results/height/center60/col5/height.json) | 31,399,728.09 | 3,410 | 1,007,705 |
| [$4+3\rho-C$](../results/height/center60/pass9/centered.json) | 10,175,660.12 | 3,487 | 961,524 |

**Result.** Among all integral primitive generators in the $K$-linear
span of $1,A,B,C$, the minimum of $T_2$ occurs precisely at
$\pm(4+3\rho-C)$. It lies between $10175660.1245$ and $10175660.1246$.
Thus the absolute `polredabs` generator lies outside this span.

We also know the smallest possible maximum coefficient in each of
the three separate affine families. A comparison across *mixed*
linear combinations for coefficient height remains open. The
centering and height calculations include slopes and translations
in $K$ with arbitrary denominators, subject to integrality.

## Field maps and the three output files

The inputs are [A](../reduce/results/bkz60/reduced_poly.gp),
[B](../results/height/center60/col5/reduced_poly.gp) and
[C](../results/height/center60/pass9/reduced_poly.gp).
Each gives a polynomial $g$ over $R$ and a numerator $\Psi$ such that
$\theta=\Psi/g'$ is a root of the degree-257 D193 factor $f$ modulo $g$.
For the proof see [step 7 of the reduction](../reduce/README.md#the-route-taken).
The two independent checks are
[PARI for A](../reduce/results/bkz60/h09.log) and [GMP for A](../reduce/results/bkz60/h11.log),
[PARI for B](../results/height/center60/col5/h09.log) and [GMP for B](../results/height/center60/col5/h11.log),
[PARI for C](../results/height/center60/pass9/h09.log) and [GMP for C](../results/height/center60/pass9/h11.log).
These isomorphisms specify how to regard the three elements in the
same copy of $M$.

For $\beta=u(\alpha-v)$ with unit $u$ and $v\in R$ we use
$G(X)=u^{257}g(v+X/u)$ and $P(X)=u^{256}\Psi(v+X/u)$.
The derivative $G'$ has the same scaling as $P$. We check the reverse
substitution on both arrays and form the absolute equation
$G G^\iota$, where $\iota$ conjugates $K$. Every element outside
$K$ generates $M$ by the [two cycles at 31](polredabs-bound.md#which-elements-generate-the-field).
Hence these degree-514 norms are irreducible. The sign of each
generator makes the first nonzero odd-degree coefficient negative,
as in PARI's final comparison of opposite generators.

Each new JSON file contains decimal strings in order of increasing
degree. `coefficients` gives the monic absolute polynomial.
`u` and `v` give the two components of $G$, and `psi_u` and `psi_v`
give those of $P$. The field `t2_times_10000` encloses $10^4 T_2$
between two integers. The file also gives the SHA256 digest of its
input and the exact affine change.

## A short discriminant check at 2

The [ninth-pass equation](../results/height/center60/pass9/centered.json)
has a useful local property. Its generator $\beta=4+3\rho-C$ satisfies
$\mathbf Z_2[\beta]=\mathcal O_M\otimes\mathbf Z_2$. The
[calculation modulo 64](disc_mod64.py) also proves that the exponent
of 2 in the field discriminant is 2913. It uses only the 515 absolute
coefficients, once irreducibility is known.

Write $P$ for the polynomial. Then

$$
P(X)\equiv X^2(X-1)^{512}\pmod 2,\qquad
P(0)\equiv P(1)\equiv 2\pmod 4.
$$

The two coprime factors lift uniquely over $\mathbf Z_2$ to monic
factors $U,V$ of degrees 2 and 512. Both $U(X)$ and $V(1+X)$ are
Eisenstein by the two evaluations. Each therefore gives the full
ring of integers of its completion by
[Sutherland, Lemma 11.4](https://math.mit.edu/classes/18.785/2021fa/LectureNotes11.pdf#page=1).
The product decomposition gives the assertion for $\beta$.

Modulo 64 the quadratic factor is $X^2+44X+34$. Divide to recover $V$.
For either Eisenstein polynomial $g=\sum_i c_i X^i$ of degree $e$,
the different is generated by the derivative at a root
([Sutherland, Proposition 12.24](https://math.mit.edu/classes/18.785/2021fa/LectureNotes12.pdf#page=9)).
The summands have distinct valuations modulo $e$ because the root is
a uniformizer. The different exponent is therefore

$$
\min_{1\le i\le e}\left(e\,v_2(i c_i)+i-1\right).
$$

A zero coefficient of the derivative modulo 64 contributes at least
$6e$. The [two minima](../results/height/center60/pass9/disc_mod64.log)
are 3 at $i=2$ for $U$, and $512\cdot5+350=2910$ at $i=351$ for
$V(1+X)$. Both residue degrees are one. Thus $3+2910=2913$.
This proof concerns the prime 2. The [odd-prime check](../reduce/README.md#no-odd-prime-ramifies-an-exact-check-on-a-reduced-equation)
constructs an order of discriminant $2^{2913}$ from the same
ninth-pass polynomial. Together the two calculations show that this
order is maximal.

As an independent check, PARI recomputed every exported norm and
its polynomial discriminant. The valuations at 2 are
[6,873 for the translation of A](../results/height/center60/col1/summary.log),
[2,915 for the change of B](../results/height/center60/col5/summary.log)
and [2,913 for the change of C](../results/height/center60/pass9/summary.log).

## The minimum of T₂ on the span

### Matching embeddings

The [span check](linear_span.py) refines approximate roots from each
of the two real embeddings of $K$. For a center $z$ we certify
$257\,|g(z)|<2^{-512}|g'(z)|$. The logarithmic derivative proves
there is a root in the disk of radius $2^{-512}$. We evaluate
$\Psi/g'$ on enclosing rectangles. Within each block we orient
conjugate pairs by the sign of the imaginary part of $\theta$ and sort
by its real part. The intervals for these real parts are disjoint
between distinct pairs and the real root. The two signs distinguish
the members of a pair. This both separates all 257 disks and matches
the conjugates across the three presentations.

Every relative trace used below belongs to $R$. Given enclosures of
its two images $x,y$, the intervals for $(x+y)/2$ and
$(x-y)/(2\sqrt{2})$ each contain a unique integer. This recovers
the traces exactly. All interval calculations are checked again from
the input polynomials, independently of the original basis computations.

### Denominators

Suppose $b+a_1A+a_2B+a_3C$ is integral, with coefficients in $K$.
At a prime where some coefficient has negative valuation, clearing the
largest denominator locally would give a nonzero linear relation
among $1,A,B,C$ modulo that prime times the ring of integers of $M$.

Pair the four elements by relative trace with $1$ and the first three
positive powers of $A,B,C$. The relation would annihilate all full
minors of this ten-by-four matrix modulo the prime. The gcd of their
absolute norms is $2^{24}$, so only the prime $(\rho)$ is possible.

Its residue field is $\mathbf F_2$. Any such relation would say that
$S-c$ is divisible by $\rho$, where $S$ is a nonempty subset sum of
$A,B,C$ and $c$ is the residue of its relative trace, since 257 is odd.
Then the norm of the relative trace of $(S-c)^j$ would be divisible
by $2^j$ for every positive $j$. The [exact checks](../results/height/center60/span.log)
give a contradiction for each subset.

| $S$ | $A$ | $B$ | $A+B$ | $C$ | $A+C$ | $B+C$ | $A+B+C$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $j$ | 9 | 10 | 9 | 9 | 9 | 11 | 12 |
| 2-adic valuation | 8 | 9 | 8 | 8 | 8 | 8 | 11 |

Thus the integral elements of this span have all four coefficients in $R$.

### Centering and cross terms

In each block subtract each generator's mean from its 257 conjugates.
Let $H$ be the real Gram matrix of the three resulting lists with
inner product $\mathrm{Re}\sum_i z_i\overline{w_i}$. For both blocks
every $H_{ii}-\sum_{j\ne i}|H_{ij}|$ exceeds $3799000$.
Bounding cross terms by $2|xy|\le x^2+y^2$ gives

$$
T_2(b+a_1A+a_2B+a_3C)
\ \ge\ 3799000\sum_{i=1}^3 (2x_i^2+4y_i^2),
\qquad a_i=x_i+y_i\rho.
$$

Two nonzero slopes, or a single slope other than $\pm1$ or zero,
therefore cost at least $15196000$. Only a single generator up to sign
and translation can minimize. For relative trace $s+t\rho$ we subtract
the nearest integers to $s/257,t/257$ in the two coordinates. The axes
are orthogonal and there is no half-integer tie. The certified minima
for $A,B,C$ respectively are $10346632.90$, $11154764.42$ and
$10175660.12$ to two decimal places. This proves the assertion.

## Coefficient height in each affine family

The [affine calculation](affine_reduced.py) also checks denominators
separately for each input using the centered traces of
[the earlier proof](affine.md#slopes-and-translations).
For the remaining prime, if all conjugates were congruent to $c$
modulo $\rho$ in the sense of divisibility, then $2^{257}$ would
divide the norm of $g(c)$. Here $c$ is 0 or 1, determined by the
trace. The actual valuation of that norm is at most 3.

Let $h$ be the maximum absolute coefficient of a trial equation.
For a competing integral generator $a\alpha-b$ with $a\ne0$,
write $t_e=b_e/a_e$ at the two real places $e$ of $K$. Let $Q_e(t)$
be the product of the distances from $t$ to the 256 nonreal
conjugates in the corresponding block. By the
[Mahler measure estimate](affine.md#mahler-measure),

$$
|N_{K/\mathbf Q}(a)|^{256}Q_+(t_+)Q_-(t_-)
\le \mathcal M \le \sqrt{515}\,h <23h .
$$

We bound $Q_e$ below on each unit interval of $[-1024,1024]$
using the distances from the certified root disks to that interval.
Outside, each nonreal conjugate has real part of modulus below 512,
so $Q_e\ge 512^{256}$. These bounds force $|N(a)|=1$ in all three
cases. Up to sign the units of $R$ are $(1+\rho)^k$.
Indeed a positive unit strictly between $1$ and $1+\rho$ would have
integer rational coordinate 1, since the other embedding has
modulus less than 1. The integer coefficient of $\rho$ then has
no possible value. Rescaling by powers of $1+\rho$ proves the claim.

For $|k|\ge6$ one embedding of $a$ has modulus greater than 197.
Using just this block gives $\mathcal M\ge197^{256}\min_e\inf Q_e>23h$.
Thus it suffices to consider $-5\le k\le5$. Now $v=b/a=x+y\rho$
is integral. The surviving intervals bound both $|x|$ and $|y|$.
The constant term in absolute value is $|N(g(v))|$ for every unit,
leaving a single shift in each family. We compute all eleven remaining
norm polynomials exactly and compare maximum coefficients before
taking bit lengths.

| Family | Coordinate bound | Shifts after product test | Winning $v$ | $k$ | Max bits |
|---|---:|---:|---|---:|---:|
| [A](../results/height/center60/col1/affine.log) | 45 | 406 | $9+4\rho$ | 0 | 3,424 |
| [B](../results/height/center60/col5/affine.log) | 63 | 908 | $33-3\rho$ | −1 | 3,410 |
| [C](../results/height/center60/pass9/affine.log) | 45 | 1,213 | $-3+17\rho$ | −1 | 3,476 |

For the extra requirement $T_2\le T_2(A)$ in family A, slopes
other than $\pm1$ are already excluded. The relative trace of $A$
is $969-734\rho$. The inequality for $A-x-y\rho$ becomes

$$
(969-257x)^2+2(-734-257y)^2\le 969^2+2\cdot734^2 .
$$

Exactly 69 shifts qualify. Comparing their norm polynomials gives
$v=4$ as the winner. We save 7,280 in $T_2$, five bits on the largest
coefficient, and 774 bits in total.

## Replaying the calculations

The [manifest](../results/height/center60/SHA256SUMS) covers all
41 files copied from Châtelet. Check it with `sha256sum -c SHA256SUMS`
inside `dembele/pivot/results/height/center60`.

With Sage on Châtelet, from the repository root, run

```sh
bash dembele/pivot/height/replay_centered.sh
```

This checks the supplied root disks against the equations, recomputes
the affine minima and the mixed trace calculation, and compares all
three exported JSON files byte for byte. It also repeats the calculation
at 2. See the [replay log](../results/height/center60/replay.log).
The local check alone needs only Python 3.8 or later.

```sh
python3 -B dembele/pivot/height/disc_mod64.py dembele/pivot/results/height/center60/pass9/centered.json
```

To regenerate approximate centers, run [reduced_centers.gp](reduced_centers.gp)
with PARI in a fresh directory containing only the relevant `reduced_poly.gp`.

The replay assumes the input field maps. To prove these from the original
D193 factor, use the [reduction check](../reduce/README.md#checking-a-result)
for A. For B and C use the same command with the corresponding
`reduced_poly.gp` above. The [source check](../results/height/center60/source.log)
identifies the norm of the input with the D193 digest. Neither the
original embeddings nor any saved basis are needed to verify the results.
