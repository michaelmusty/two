# Adding any three columns to the first 152

Let $V=K+\sum_{j=1}^{152}Kx_j$ for the [same list](pairs.md) in the
D193 field $M$, with $K=\mathbf Q(\sqrt2)$. The first 152 are fixed.
We now let **any three more columns** vary. Every algebraic integer
outside $K$ in the union of the spaces $V+Kx_i+Kx_j+Kx_k$ satisfies

$$
T_2(y)\ge3314.
$$

Since [some primitive generator has $T_2<3190$](polredabs-bound.md#a-sharper-bound-by-changing-the-metric-on-the-subfield),
a minimizer needs at least four additional columns independent modulo
$V$ in any expression in this list. This gives a necessary condition.
The best generator found so far and the equation used in the paper
are unchanged.

## Removing dependencies and denominators

The [pair proof](pairs.md#why-denominators-cannot-help) leaves
1,044 representatives up to sign in $M/V$. Each pair is independent
over $K$. This leaves 189,104,244 triples to check.

The [form verification](triple_forms.gp) uses the same coordinates
for multiplication by $\rho=\sqrt2$ and the same truncated matrix
of size 362 by 154 as the pair proof. We construct another set of
208 integral coordinate forms $L_i$ vanishing on $V$. They have
smaller entries for the determinant calculations. Write $T_0$ for
the truncated matrix. We obtained the [matrix of forms](../results/height/relative514/triples/rows.gp)
as the first 208 columns of the transformation returned by PARI's
[`qflll`](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Vectors__matrices__linear_algebra_and_sets.html#qflll)
on the following input.

```gp
W = qflll(matconcat([matid(362); 2^64*T0~]));
K1 = W[,1..208];
```

The replay checks this matrix $K_1$ directly. Its entries are integers,
$T_0^t K_1=0$, and its rank modulo $4611686018427388039$ is 208.
The forms are the rows of $K_1^t$ with 152 leading zeros restored.
Their common kernel over $\mathbf Q$ is exactly $V$ by dimension.

Four triples are dependent. The relations below are equalities
modulo $V$ checked on every one of the 208 forms. The first column
numbers the 1,044 quotient representatives in order of appearance.
The equations use indices in the full list of 1,474.

| Quotient indices | Relation in $M/V$ |
|---|---|
| 5, 9, 708 | $-x_{157}+x_{161}+x_{1123}=0$ |
| 5, 14, 711 | $x_{157}-x_{166}+x_{1128}=0$ |
| 5, 35, 724 | $x_{157}-x_{187}+x_{1145}=0$ |
| 9, 11, 363 | $x_{161}-x_{163}+x_{658}=0$ |

On each remaining triple the [integer check](triple_integral.c)
takes the forms $p_i(y)=L_i(\rho y)+\rho L_i(y)$ in disjoint
successive groups of three, using at most 207 forms. For each group
let $\Delta$ be its three-by-three determinant on the triple.
The gcd of the absolute norms $|N_{K/\mathbf Q}\Delta|$ reaches 1
in every case. In particular all 189,104,240 remaining triples are
independent over $K$ modulo $V$. For an integral $y$ with outside
coefficients $a_i,a_j,a_k$ in $K$, Cramer's rule gives
$a_i\Delta,a_j\Delta,a_k\Delta\in\mathbf Z[\rho]$. Multiplying by
the conjugate and using the gcd proves that all three coefficients
belong to $\mathbf Z[\rho]$. The four dependent triples are already
covered by the pair proof. For the first triple PARI also computes
all 69 determinant norms directly in the quadratic field. Each agrees
with the integer expansion in C.

## The length calculation

Reuse the [two Schur complements](pairs.md#adding-two-columns-to-the-first-152)
with scale $s=2^{24}$. The unrounded entry error before subtracting
$308I$ in the first step is at most $2\cdot257\cdot4096\cdot4s/2^{50}$.
Including integer rounding, this gives

$$
155\left(1+\frac{2\cdot257\cdot4096\cdot4s}{2^{50}}\right)<308 .
$$

Thus the first diagonal correction already covers 155 columns. The
second correction of $2I$ after projection has to become $3I$ for
triples. [triple_gram.gp](triple_gram.gp) therefore subtracts one
more from the saved diagonals, divides by $s$, rounds to the nearest
integer and subtracts a further $2I$. This last step covers the
rounding error since $\frac12(\sum|u_i|)^2\le\frac32\sum u_i^2$ on
three coordinates. We now have unscaled lower matrices.

For a triple write $D_e$ for the determinant at place $e$ and $m_{e,i}$
for the principal minor obtained by deleting row and column $i$.
The [length check](triple_minimum.c) verifies that the diagonal entries,
two-by-two principal minors and determinants are positive on all
independent triples. Completing the square in the other two variables
bounds the form below by $e(a_i)^2 D_e/m_{e,i}$. If all three
coefficients are nonzero, apply $|N_{K/\mathbf Q}(a_i)|\ge1$ and
choose the strongest of the three inequalities to get

$$
T_2(y)\ge 2\sqrt{\frac{D_+D_-}{\min_i(m_{+,i}m_{-,i})}}.
$$

All entries have absolute value at most 8,192. Hence the positive
minors are at most $2^{26}$, and the determinants have absolute
value below $2^{42}$. Signed 64-bit integers suffice for these values
and the products of pairs of minors. The comparisons of squares use
signed 128-bit integers.

The smallest integer lower bound for three nonzero coefficients is
**3,642**, at quotient indices 45, 405, 737 (columns 197, 710, 1161).
For two nonzero coefficients the earlier bound is 3,314. It is
4,046 for one and 5,344 for none. The least of these gives the stated
result for the whole union.

## Replay on Châtelet

Start in this directory. Use the output of a successful
[pair replay](pairs.md#replaying-the-checks) with the same GP binary.
The C checks also require a C11 compiler with support for 128-bit
integers and OpenMP, plus the GMP library. Choose a new output
directory.

```sh
export GP="$HOME/two_remote_magma/reduce_poly/sw/pari-inst/bin/gp"
root="$HOME/two_remote_magma/paper_reduce/relative514.5mVh1D"
TRACE_THREADS=16 bash replay_triples.sh "$root/pairs-new" "$root/triples-new"
```

See the [driver](replay_triples.sh), [source digests](../results/height/relative514/triples/sources.sha256)
and [replay log](../results/height/relative514/triples/replay.log).
