# What a small defining equation can tell us about the canonical one

21 December 2026. The [D193 field](../../certificates/field-d193.md)
$M$ has degree 514 over $\mathbf Q$ and degree 257 over
$K=\mathbf Q(\rho)$, where $\rho=\sqrt2$. Write $R=\mathbf Z[\rho]$.
Our target is [PARI's absolute reduced polynomial](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html#polredabs).
First minimize $T_2(y)=\sum_\sigma|\sigma(y)|^2$ over integral
generators. Discriminant and coefficient comparisons break ties.
These tests used the [then best generator](centered.md) with $T_2$
about 10,175,660 and the [earlier bound](polredabs-bound.md) of 3,190.
See [the current results](README.md) and [D220](canonical220.md) for
the new record and the stronger bound.

## Where the literature points

**Ratios.** Manjul Bhargava and Sameera Vemulapalli,
[The existence of small defining polynomials for number fields, Lemma 2](https://arxiv.org/pdf/2610.20600#page=3),
take two elements $\alpha,\beta$ of a fractional ideal $I$ and use

$$
F(X)=\frac{N_{M/\mathbf Q}(\alpha X-\beta)}{N(I)}.
$$

This polynomial has integer coefficients. Its root $\beta/\alpha$
generates $M$ whenever it lies outside $K$, by our
[subfield calculation](polredabs-bound.md#which-elements-generate-the-field).
There is a further condition for the root to be integral. With
$I=\alpha\mathcal O_M+\beta\mathcal O_M$ and $\alpha\ne0$,

$$
|\mathrm{lc}(F)|=[I:\alpha\mathcal O_M],\qquad
\beta/\alpha\in\mathcal O_M\quad\Longleftrightarrow\quad
I=\alpha\mathcal O_M.
$$

Thus the size of the conjugates and the divisibility of the numerator
are distinct questions. The calculation below tests this idea on our
existing centered elements. It is our experiment, separate from the
authors' existence proof.

**The subfield condition.** [Theorem 2 of their second paper](https://arxiv.org/pdf/2611.09031#page=2)
applies in degree 514 here. There are two real embeddings, and
the only proper intermediate field $K$ has **index 257** in $M$.
In particular $M$ has no subfield of index two. They obtain
$H(M)\ll_{514}|\mathrm{disc}(M)|^{513/1027}$ for the minimum
coefficient height of a defining integer polynomial. The proof allows
a nonmonic equation from the inverse different. The conclusion gives
neither the $T_2$ minimum nor a numerical improvement to the original 777-bit
bound. Our earlier [dual search](README.md#pari-and-the-wider-search)
already used the relative inverse different scaled into the integers.

**Projective representations.** In [Section 4.1 of Mascot's companion forms paper](https://arxiv.org/pdf/1611.01464#page=18)
the scalar quotients permit an inductive reduction. See also
[Section 2 of his certification paper](https://arxiv.org/pdf/1312.6418#page=6).
Our 257 points already represent lines. Squaring permutes the 255
nonzero scalars of $\mathbf F_{256}$, so the successive square
subgroups in that construction give no additional steps here.

**Changing the function on torsion.** In [Derickx, van Hoeij and Zeng, Table 2](https://arxiv.org/pdf/1312.6819#page=8)
the largest projective coefficient for $(k,\ell)=(12,31)$ goes from
1,275 decimal digits to 336 with Mascot's evaluation map. This is
evidence for trying a different function when seeking a smaller
initial equation. It gives no prediction of the absolute minimum.
For our [degree-17 control](../../certificates/normalized-weil-d186.md#results-on-c)
we measured how the canonical root is expressed in the original
line functions. The
[known isomorphism](../results/harbater_witness_d186.json) lets us
check the field independently.

## Quotients of the 1,474 centered representatives

For the [same columns](pairs.md) $x_i$, take $z=x_i/x_j$ with $i\ne j$.
Each ratio lies outside $K$ by the pair independence check. Division
in the field can mix many coordinates of the integral basis.

| Check on Châtelet | Result |
|---|---:|
| Ordered pairs tested | 2,171,202 |
| Ratios with $T_2<3190$ | 1,010,561 |
| Ratios with integral absolute trace | 0 |
| Pairs permitting an integral $az+b$ with $a,b\in K$, $a\ne0$, $T_2<10175661$ | 0 |

The smallest $T_2$ in the raw list occurs at $x_6/x_{514}$ and lies
between 557.0475 and 557.0476. Its absolute trace lies between
$-115.7981$ and $-115.7980$. An algebraic integer must have integer
absolute trace.
The result applies to these specific centered denominators. It leaves
other quotients open, including denominators shifted before division.

## Why the test covers arbitrary coefficients

Suppose $y=az+b$ is integral with $a\ne0$. Then $yx_j=a x_i+b x_j$
is integral. The [pair determinant test](pairs.md#why-denominators-cannot-help)
forces $a,b\in R$, including when they were initially allowed to have
denominators. Put $d=|N_{K/\mathbf Q}(a)|$. Since $az$ is integral,
so is $dz$ by multiplication by the conjugate of $a$ and a sign.

At either real place $e$ of $K$, the [two-column bound](pairs.md#the-minimum-on-every-pair-taken-together)
on the projected form gives a lower bound
$2{,}000{,}000(e(a)^2+e(b)^2)$ on the sum of squared absolute values
of $yx_j$ above $e$. Projection can only decrease this sum. Every
conjugate of $x_j$ has magnitude below 768. Summing the two bounds
and using the arithmetic-geometric mean inequality gives

$$
768^2 T_2(y) \ \ge\ T_2(yx_j)\ \ge\ 4{,}000{,}000 d.
$$

Thus $T_2(y)<10175661$ implies $d< D=2^{21}$. This threshold covers
every improvement or tie with our current best generator.

Let $t_+,t_-$ be the sums of the conjugates of $z$ above the two
real places of $K$, with the positive image of $\rho$ first. Since
$d\,\mathrm{Tr}_{M/K}(z)\in R$, both rational numbers

$$
t_++t_-,\qquad (t_+-t_-)/\sqrt2
$$

have denominators at most $D$. The first is the absolute trace.
It excludes 2,170,574 pairs from the scaled search. The second excludes
the remaining 628.

To justify each exclusion let $u$ be the computed dyadic value with
error below $\epsilon=2^{-53}$. PARI's `bestappr` proposes a reduced
fraction $h/r$. The program verifies

$$
|ru-h|+r\epsilon<1/D,\qquad
r>D\quad\text{or}\quad |ru-h|>r\epsilon.
$$

If $|u-p/d|<\epsilon$ with $1\le d\le D$, the first inequality gives
$|rp/d-h|<1/D$, forcing $rp=dh$. The second test rules this out.
No optimality property of the proposed fraction is required.

## Error bounds for the quotient calculation

[ratios.gp](ratios.gp) reads the [certified embeddings](pair-embeddings.md).
Let $\delta=2^{-87}$ bound the absolute error per complex value.
Every stored modulus is strictly between $1/40$ and 740 by integer
comparison, so stored and true moduli lie between $1/64$ and $B=768$.

At each real place the code computes sums of real parts of
$x_i\overline{x_j}/|x_j|^2$, and of $|x_i|^2/|x_j|^2$ for the lengths.
Each nonreal pair contributes twice. The four arrays represent
$x_i$, $\overline{1/x_j}$, $|x_i|^2$, $1/|x_j|^2$, with real and
imaginary components truncated at scale $s=2^{96}$. Their respective
errors are at most

$$
e_x=\delta+2/s,\quad e_y=64^2\delta+2/s,\quad
e_r=2B\delta+1/s,\quad e_s=2\cdot64^3\delta+1/s.
$$

For example, inversion costs at most $64^2\delta$ by the difference
of the two reciprocals. The error in either the sum or the difference
of the two trace values is bounded by
$514(64e_x+B e_y+e_x e_y)<2^{-54}$. Multiplying the difference by
$\lfloor s/\sqrt2\rfloor/s$ costs at most $514B\cdot64/s$ more,
so the error is below $2^{-53}$. For the lengths it is bounded by
$514(64^2 e_r+B^2 e_s+e_r e_s)<2^{-34}$.
All comparisons use these error allowances, including separation of
the least value from the runner-up. The diagonal quotients give a
check on multiplicities, and three rational inputs test the rejection
criterion at the denominator limit.

## What the degree-17 example shows

[Elkies's answer](https://mathoverflow.net/questions/172148/degree-17-number-fields-ramified-only-at-2)
already reports using `polredabs`. PARI/GP 2.17.4 again returns
his degree-17 equation $H$, whose largest coefficient in absolute
value is 128. Our question is how the root $t$ looks in the
[D186 basis of line functions](../../certificates/normalized-weil-d186.md#results-on-c).
The scaled line sum gave an equation with 2,294-bit coefficients.

[control17.py](control17.py) starts with the
[saved matrices](../results/harbater_moments_d186.json) $B,C$
and the [witness](../results/harbater_witness_d186.json) $w\in\mathbf Q[t]/H$.
It verifies that $w$ and $M_0=B^{-1}C$ have the same irreducible
degree-17 polynomial. For $J$ with columns $M_0^j e_1$ and $W$ with
columns $w^j$ in the power basis of $t$, $0\le j\le16$, the matrix
$S=WJ^{-1}$ identifies the line coordinates with that power basis.
We check the trace pairings and both initial columns.
For $t$ we certify $34.1517807<T_2(t)<34.1517808$ by Rouché's
theorem on disjoint disks about dyadic approximations, using dominance
of the linear term of the translated polynomial on each boundary.
The identification of $H$ as canonical relies on PARI.

* All 17 entries of $S^{-1}e_2$ are nonzero. Their least common
  denominator takes 5,474 bits. The count and denominator depend
  on the particular scaled basis.
* Let $W_k$ be the rational span of the first $k$ line columns.
  A representation $t=a/b$ with $a,b\in W_k$, $b\ne0$, exists
  precisely when $tW_k\cap W_k$ is nonzero. Its dimension is
  $2k-\mathrm{rank}[S_k\mid tS_k]$. For $k=6$ this dimension is zero.
  These six columns include 1 and **all** the chosen linear and
  quadratic orbit sums on the matched packets. It remains zero
  for $k=8$ and becomes one for $k=9$, as forced by dimension.
* Even allowing rational affine changes on each of the 16 nonconstant
  columns separately, every integral generator in those families has
  $T_2>10^{82}$. In a basis of the maximal order starting with 1,
  remove the first coordinate and divide the others by their rational
  content. The remaining primitive integer vector generates all
  integral choices modulo $\mathbf Z$ in that direction. Centering
  its trace gives $y$. Each computed $|\mathrm{Tr}(y^2)|$ exceeds
  $10^{82}$, a lower bound on $T_2(y)$. For any multiple with absolute
  multiplier at least two, the projected length squared is multiplied
  by at least four. Centering removed all but at most $17/4$ of the
  contribution along 1.

This example gives a test for a proposed new function. Check what
denominator it needs as an algebraic integer and whether the resulting
element gets closer to $T_2(t)$. A promising function should produce
an improvement on this known example before a costly new torsion run.
No transfer of its coordinate counts to degree 514 is assumed.

## Reproduction on Châtelet

In this directory, use the same GP binary and a successful
[pair replay](pairs.md#replaying-the-checks) for the 514-dimensional
calculation. The degree-17 test uses just the two repository JSON
files, Python 3 and GP.

```sh
export GP="$HOME/two_remote_magma/reduce_poly/sw/pari-inst/bin/gp"
root="$HOME/two_remote_magma/paper_reduce/relative514.5mVh1D"
sha256sum -c ../results/height/relative514/ratios/inputs.sha256
python3 -B control17.py
src="$PWD"
(
    cd "$root/pairs-new"
    export GPRC="$PWD/gprc" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
    "$GP" -q -D parisizemax=8G -D threadsizemax=1G -D nbthreads=4 "$src/ratios.gp" </dev/null
)
```

The recorded pair output directory was `pair-check`. Replace
`pairs-new` with the output directory of the replay being used.
See the [degree-17 log](../results/height/relative514/ratios/control17.log)
and the [ratio log](../results/height/relative514/ratios/replay.log).
The latter omits PARI stack warnings.
