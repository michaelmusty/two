# How many quadratic torsion functions does a short generator need?

**All 255 in the D191 basis**, together with the original line
sum. More precisely, every integral generator with $T_2<3190$
has nonzero coefficients on all 514 rational basis vectors below.
The odd part of its common coordinate denominator exceeds $2^{769}$.
Every individual rational coordinate has odd denominator greater
than $2^{760}$. This applies to a canonical generator by the
[absolute bound](polredabs-bound.md).

This is a statement about one particular basis in the explicit field.
An expression using a new function such as [AC](local.md) could
already have dense coordinates in this basis. The result also
allows short expressions using products of the basis elements.

## The basis and its identification

Let $\rho=\sqrt 2$, $K=\mathbf Q(\rho)$ and $R=\mathbf Z[\rho]$.
Let $\theta$ be the [D193 generator](../../certificates/field-d193.md)
of $M$. The [D190 construction](../../certificates/quadratic-d190.md#coordinates-and-fast-sums)
assigns quadratic sums $h_b$ to each line using the scalar with
mask 156. The [D191 reconstruction](../../certificates/production-d191.md#recognition-and-scaling)
used $S=s/4$ where $s$ is the scale of D193. Its relative basis
corresponds to

$$
  1,\quad \theta/4,\quad S^2h_b\quad(0\le b\le254).
$$

We work with integral columns $U=(1,\theta,q_0,\ldots,q_{254})$,
where $q_b$ corresponds to $2S^2h_b$. Our rational basis matrix
is $C=[U,\rho U]$. All columns use the [certified integral
basis](portable.md#the-certificate) for coordinates. We **define**
the $q_b$ by [these integer vectors](../results/height/torsion/quadratic.gp.gz).
We can check the identification with the exact D191 data as follows.

* The [form calculation](torsion_forms.gp) recovers multiplication
  by $\theta$ from its action on 1 and commutation with a cyclic
  generator. Undo the scaling of $U$ to obtain the columns $l_i$
  of the relative basis above.
* Compute both $\mathrm{Tr}_{M/K}(l_i l_j)$ and
  $\mathrm{Tr}_{M/K}(\theta l_i l_j/4)$ with the absolute trace
  form. For an element $v$, its relative trace coordinates are
  $\mathrm{Tr}(v)/2$ and $\mathrm{Tr}(\rho v)/4$ with absolute
  traces on the right. Divisions are checked exactly.
* The 66,306 pairs of integers reproduce the SHA-256 digest
  `crt.matrix_sha256` in the [original polynomial file](../results/theta_d191/polynomial257.json)
  under the [D191 encoding](../theta/pencil191.py). The two
  pairings determine multiplication by $\theta$ and the first
  column is 1. Since $\theta$ generates $M/K$, this identifies
  the basis uniquely.

Thus the proof concerns explicit algebraic numbers. The further
interpretation of the reconstructed numbers as geometric evaluations
still rests on the original recognition.

## What cancels at 2 and 3?

The [local calculation](torsion_local.gp) finds full rank 514
modulo 3. Consequently no denominator at 3 is available even if
all columns can be combined and arbitrary translations in $K$ are
allowed.

For 2, work over $R$ localized at $\rho$. Replace a column $u$
by $P(u)=257u-\mathrm{Tr}_{M/K}(u)$. This kills constants and
identifies the quotient by the base with trace-zero elements up
to the unit 257. Write $v_2(x)$ for the largest integer $j$ such
that all coordinates of $x$ are divisible by $2^j$. Then

$$
v_\rho(x)=\min(2v_2(x)+1,\ 2v_2(\rho x)).
$$

Here $v_\rho$ measures divisibility in the module by powers of
$\rho$. Each projected column is primitive. The projected
quadratics all agree modulo $\rho$ and their common residue is
independent of the projected $\theta$.

For each pair of quadratic columns we compare the plain difference
and the greatest divisibility attainable after multiplying one
column by a local unit. If $x$ denotes a projected quadratic,
the $R$-linear functional
$\lambda(x)=(\rho x)_1+\rho x_1$ is a unit for every such $x$.
Two columns are proportional modulo $\rho^j$ by a unit if and
only if their normalizations $x/\lambda(x)$ agree modulo $\rho^j$.
This exhausts the possible multipliers. Reduction modulo $2^{16}$
suffices since every difference has valuation below 32.

| Exact exponent of $\rho$ | Plain difference | Best unit multiple |
|---|---:|---:|
| 8 | 28,927 | 28,927 |
| 9 | 1,280 | 1,280 |
| 10 | 336 | 272 |
| 11 | 1,732 | 1,796 |
| 12 | 108 | 108 |
| 13 | 2 | 2 |

The two maximal mask pairs are $(61,239)$ and $(122,156)$.
These exponents concern powers of $\rho$. For **all** columns
combined the Smith exponents of $C$ over $\mathbf Z_2$ have sum
4,099 and maximum 13, now in powers of **2**. Computing the
Smith form of the lattice enlarged by $2^{48}\mathbf Z^{514}$
truncates all exponents at 48. None reaches 48.

## Size of the coordinates

Write $x$ for the integral coordinate vector of an element $z$ and
$c=C^{-1}x$. Set $D=\mathrm{diag}(2^{b_j})$ where $b_j$ is the
bit length of the largest absolute entry in column $j$ of $C$.
The two columns from $\theta$ have exponents 439 and 441.
Every quadratic column and its multiple by $\rho$ has $b_j\ge837$.

The [bound calculation](torsion_bounds.gp) rounds an approximate
inverse of $CD^{-1}$ to $V/2^{150}$. Put $W=V/2^{150}$. With
the maximum absolute row sum norm we check exactly that

$$
\|WCD^{-1}-I\|_\infty<2^{-20}.
$$

In particular $C$ is invertible and
$\|Dc\|_\infty\le 2\|Wx\|_\infty$.
Let $H$ be the trace matrix and $X$ the matrix of real and
imaginary embedding rows, one pair per nonreal place. The
[embedding test](pair-embeddings.md#certifying-all-values-at-once)
as adapted in the [portable calculation](portable.md#verifying-the-search)
bounds the error of each entry of the proposed $X$ by $2^{-100}$.
We check $\|WH^{-1}\|_\infty<2^{84}$, so each entry of
$WH^{-1}X^t$ has error below $2^{-16}$.

Each row of this last matrix has weighted Euclidean norm below
$2^{47}$ on the proposals, even giving weight two to the real
places. The error increases the bound by less than one. With
weights 1 for real rows and 2 for the other rows, the trace
pairing uses these weights with a minus sign on the imaginary
parts. Applying Cauchy–Schwarz to $Wx=WH^{-1}Hx$ gives

$$
  \|Dc\|_\infty<2^{49}\sqrt{T_2(z)}\qquad (z\ne0).
$$

Thus if $T_2(z)<3190$, every quadratic coordinate has absolute
value below $2^{-782}$. If all quadratic coordinates vanished,
$z$ would be in $K+K\theta$. In the proof below any zero coordinate
forces a common denominator below $2^{22}$. The same size bound
on the $\theta$ coordinates then forces both to vanish as well,
leaving $z\in K$.

## The odd index forces every coordinate to occur

The [index calculation](torsion_index.gp) solves for $\theta^2$ in
the basis $C$ and checks the solution by integer multiplication.
Its least common denominator is $4m$ where $m$ is odd with
407,981 bits. For the numerator vector $w$ we get

$$
  Cw=4m\,x(\theta^2),\qquad
  \min_i\gcd(w_i,m)=1,\qquad
  \max_i\gcd(w_i,m)=329 .
$$

The class of $w/m$ has order $m$ in
$C^{-1}\mathbf Z^{514}/\mathbf Z^{514}$. In particular
$2^{4099}m$ divides $|\det C|$. For the opposite bound,
Hadamard's inequality on $WCD^{-1}$ gives the factor
$(1+2^{-20})^{514}<3/2$. Using the exact determinant of $V$,
we check

$$
 \frac{2^{150\cdot514+\sum b_j}}{|\det V|}
 < \frac54 \, 2^{4099}m.
$$

The product of the two factors is below 2. This proves
$|\det C|=2^{4099}m$ without factoring the odd part. In particular
the odd quotient is cyclic with generator $w/m$.

For any integral $z$ let $d$ be the odd part of the common denominator
of $c$. The vector $2^{13}c$ modulo integers belongs to the odd
quotient, still with order $d$. Thus for some $k$,

$$
  2^{13}c\equiv k w/m\pmod{\mathbf Z^{514}},\qquad
  d=m/\gcd(k,m).
$$

The odd denominator at position $i$ is exactly
$d/\gcd(d,w_i)\ge d/329$. A zero coordinate forces $d\le329$,
as used above. For a generator with $T_2<3190$ at least one
quadratic coordinate must be nonzero. Its size below $2^{-782}$
and denominator at most $2^{13}d$ force $d>2^{769}$. Hence every
coordinate has odd denominator greater than $2^{760}$.

This gives a necessary test for a search in the original torsion
coordinates. A single $k$ modulo $m$ must bring **all 510**
quadratic residues $kw_i/m$ within $2^{-769}$ of integers. The
calculation gives no such $k$ for a canonical generator.

## Replay on Châtelet

Use the [portable prerequisites](portable.md#replay-from-a-checkout)
and run from `dembele/pivot/height`. The first step can reuse a
previously verified order by skipping the order command and giving
its path to the last command.

```bash
work=$(mktemp -d)
bash replay_portable.sh order "$work/order"
bash replay_torsion.sh "$work/order" "$work/torsion"
```

The [transcript](../results/height/torsion/check.log) includes
the local checks, the inverse bound and the exact index test.
For provenance only, [the export](torsion_build.gp) takes the
two indicated files from the [older calculation](pair-embeddings.md#recovering-multiplication-by-the-d193-generator).
The replay uses the compressed columns directly and checks
their two trace forms independently.
