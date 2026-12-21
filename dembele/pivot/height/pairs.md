# A necessary condition on the canonical generator

Let $M$ be the [D193 root field](../../certificates/field-d193.md),
$K=\mathbf Q(\rho)$ with $\rho=\sqrt2$, and $R=\mathbf Z[\rho]$.
Use the [same 1,474 classes](relative514.md#an-exact-exclusion)
$x_1,\ldots,x_{1474}$ in the same order. They come from the tenth pass
and two reductions over $K$. Each representative is centered modulo
$R$. In particular the first 152 are the first 152 columns of the
tenth pass, up to shifts by elements of $R$.

Put $V=K+\sum_{i=1}^{152}Kx_i$. We prove two results about
$T_2(y)=\sum_{\sigma}|\sigma y|^2$, always restricting to
$y\in\mathcal O_M\setminus K$. These are exactly the
[primitive integral generators](polredabs-bound.md#which-elements-generate-the-field).

1. In the union of $K+Kx_i+Kx_j$ over all 1,085,601 unordered pairs,
   the minimum occurs precisely at $\pm x_2$. The
   [ninth-pass generator](centered.md#what-the-equations-accomplish)
   is $-x_2$ by the [coordinate comparison](../results/height/center60/compare.log).
   Its $T_2$ lies between 10,175,660.1245 and 10,175,660.1246.
2. In the much larger union of $V+Kx_i+Kx_j$, every such $y$ has
   **$T_2(y)\ge3314$**. This is a lower bound, with no claim of equality.

All coefficients can be arbitrary elements of $K$ subject to integrality
of $y$. Since the [absolute minimum is below 3,190](polredabs-bound.md#a-sharper-bound-by-changing-the-metric-on-the-subfield),
a canonical generator requires **at least three additional columns**
beyond $V$ in any expression using this list. The first 152 columns
are a specific choice. This does not cover every choice of 154 columns,
and it does not locate the global minimum. A [further check](triples.md)
excludes three additional columns as well, raising the requirement
to four.

## Why denominators cannot help

Write $L_i$ for integral coordinate maps in any verified integral basis.
For such a map $L$, the map $p(y)=L(\rho y)+\rho L(y)$ is $K$-linear
because $\rho^2=2$, and takes $\mathcal O_M$ into $R$. Suppose $p,q$ vanish on a subspace
$W$. For $y=w+a x+b x'$ with $w\in W$, the two equations from $p,q$
give $a\Delta,b\Delta\in R$, where
$\Delta=p(x)q(x')-p(x')q(x)$. Multiplication by the conjugate of
$\Delta$ gives $aN(\Delta),bN(\Delta)\in R$. If the gcd of these
integer norms over several pairs of maps is 1, then $a,b\in R$.

For $W=K$, [pair_integral.gp](pair_integral.gp) takes the first
256 coordinate maps in the [H07 basis](relative-order.md) and forms
$p_i$ as above. The norms of the $p_i(1)$ have gcd 1. A Bézout
combination of $\overline{p_i(1)}p_i$ therefore gives a retraction
$\psi$ with $\psi(1)=1$. Replace $p_i$ by $p_i-p_i(1)\psi$.
The determinant test on successive disjoint pairs of maps succeeds
for every pair of columns. Repeating a column gives gcd zero.
Doubling the first column in the first pair gives gcd four.

For $W=V$, [prefix_integral.gp](prefix_integral.gp) uses coordinates
in the tenth-pass basis. Write $e_i$ for its columns before centering.
A rational basis of $V$ consists of $1,\rho,e_i,\rho e_i$ for
$1\le i\le152$, taking $1,\rho$ just once. To check this, remove the
152 standard columns for $e_i$ and their rows. The resulting matrix
of size $362$ by $154$ has maximal minors with gcd 1, already among
the first twelve consecutive sets of 154 rows. Thus it has full rank
and its column module is saturated. This proves

$$
\mathcal O_M\cap V=R+\sum_{i=1}^{152} R x_i .
$$

Hermite normal form supplies 208 independent integral row maps killing
$V$, with zeros in the removed positions. Their rank and vanishing are
checked directly. The common kernel is exactly $V$ by dimension.
On the 1,474 columns the maps give 392 zero images and 1,044 distinct
nonzero images up to sign. Equal or opposite images give the same
extension of $V$. Using these row maps to form $p,q$ as before,
the norm gcd is 1 on all 544,446 pairs of remaining representatives.
This proves integrality of the two outside coefficients. The single
column case follows by adjoining any other representative with
coefficient zero. Subtracting these contributions leaves an integral
element of $V$.

Both computations use multiplication by $\rho$ on integral coordinates.
It is enough to solve for the action on the H06 dual columns, since
multiplication is self-adjoint for the trace pairing. As in the
[earlier denominator check](relative514.md#allowing-denominators),
modular arithmetic proposes the matrix and an integer identity proves it.

## A common lower bound at each real place

For $e:K\hookrightarrow\mathbf R$ subtract the mean from the 257
conjugates above $e$. This is orthogonal projection away from the
constant vector. It removes every translation by $K$ and can only
decrease the sum of squared absolute values. Denote the real Gram
matrix of the projected columns by $G_e$, using the real part of
the Hermitian product. For coefficients $a_i\in K$ the projected
sum at $e$ is the quadratic form of $G_e$ on the real numbers $e(a_i)$.

The [embedding check](pair-embeddings.md) certifies every conjugate
to absolute error below $2^{-87}$. A real and imaginary part are
stored separately for each complex pair. Each has magnitude at most
2,048 before allowing the error. Keeping $b$ fractional bits, with
$b=32$ or 50, gives complex error at most $4/2^b$ and conjugate
magnitudes below 4,096. A Gram entry changes by at most

$$
2\cdot257\cdot4096\cdot 4/2^b
$$

by Cauchy–Schwarz and contraction of the projection. Before rounding,
the computed centered product is the uncentered one minus the product
of the two column sums divided by 257. All these operations are on
integers with a common denominator.

## The minimum on every pair taken together

With $b=32$ and rounding the resulting Gram entries to integers,
the error is below 2 per entry. [pair_minimum.gp](pair_minimum.gp)
checks positive definiteness of every two-column form after
subtracting $2{,}000{,}000 I$. It reduces each diagonal entry by 2
and increases the absolute off-diagonal entry by 2 in the determinant
test. Each diagonal entry alone is above four million.

For $a=u+v\rho\in R$ the sum of squares of its images is
$2u^2+4v^2$. For two nonzero coefficients this gives at least 6
in total unless they are both in $\{1,-1\}$. Hence the lower bound
is twelve million except for the sums and differences. Their smallest
certified lower bound is 10,227,561. For one nonzero coefficient
outside $\{1,-1\}$ the diagonal test gives sixteen million.
For a single column with sign, every column except the second gives
at least 10,227,573. The unique shortest translate of each signed
column is its [centered lift](relative514.md#which-cosets-matter).
This proves the first result.

## Adding two columns to the first 152

With $b=50$ multiply $G_e$ by $s=2^{24}$ and round its entries to
integers. The error is again below 2. Subtract $2\cdot154$ from
each diagonal. The resulting matrix $L$ is a lower bound for $sG_e$
on every set of at most 154 columns, because the error on a vector
$u$ is bounded by $2(\sum_i|u_i|)^2\le 2\cdot154\sum_i u_i^2$.
The following calculation is done separately at each place.

Partition $L$ into the first block $B$ of size 152, the rectangular
upper-right block $C$ and the remaining diagonal block $D$.
[prefix_gram.gp](prefix_gram.gp) uses a numerical [Cholesky factor](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Vectors__matrices__linear_algebra_and_sets.html#qfcholesky) to
propose an upper triangular integer matrix $U$ with diagonal $h=2^{56}$.
The exact check gives

$$
U^t B U\ \succeq\ \mathrm{diag}(d_i),\qquad
d_i=(U^t B U)_{ii}-\sum_{j\ne i}|(U^t B U)_{ij}|>0 .
$$

The inequality follows from $2|x y|\le x^2+y^2$. For the last nonzero
coefficient $a_i$ in the first block, the corresponding coefficient
after applying $U^{-1}$ is $e(a_i)/h$. By the arithmetic-geometric
mean inequality and $|N(a_i)|\ge1$, the sum over both places is at
least $2\sqrt{d_{i,+}d_{i,-}}/(s h^2)$. The least integer lower
bound over the 152 positions is 5,344.

Allow an arbitrary vector in the first block. Minimizing over its
real coefficients leaves the Schur complement $D-C^t B^{-1}C$ on
the added columns. Since $B^{-1}\preceq U\mathrm{diag}(1/d_i)U^t$,
we obtain a lower bound on this complement by replacing $1/d_i$
with $\lceil2^{200}/d_i\rceil/2^{200}$ and using the right-hand side.
Integer rounding of the resulting matrix costs less than 1 per entry.
Subtracting 2 more from the diagonal accounts for this on any pair.

Let the resulting two-by-two lower matrix at place $e$ have diagonal
$a_e,c_e$ and determinant $v_e$. The check verifies positivity.
If both outside coefficients are nonzero, completing the square in
either coefficient and using its partner's nonzero integral norm gives

$$
T_2(y)\ \ge\ \frac{2}{s}
\sqrt{\frac{v_+v_-}{\min(a_+a_-,c_+c_-)}} .
$$

With only one outside coefficient the corresponding bound is
$2\sqrt{a_+ a_-}/s$. [prefix_minimum.gp](prefix_minimum.gp) obtains
4,046 for one addition and 3,314 for two. The smallest two-column
bound occurs at columns 184 and 721 in the combined list. These are
bounds after allowing arbitrary real coefficients on the first block
separately at the two places, so the inequalities still apply when
the coefficients come from $K$.

## Replaying the checks

On Châtelet start in this directory. Use the same unmodified PARI/GP
2.17.4 and [verified archive](relative514.md#reproduction-on-châtelet).
For a fresh verification of the integral basis run `replay_relative.sh`
as described there first. The following replay reuses its checked
inputs and works in a separate new directory.

```sh
export GP="$HOME/two_remote_magma/reduce_poly/sw/pari-inst/bin/gp"
root="$HOME/two_remote_magma/paper_reduce/relative514.5mVh1D"
bash replay_pairs.sh "$root/exact-inputs.tar.gz" "$root/pairs-new"
```

The [source digests](../results/height/relative514/pairs/sources.sha256)
can be checked in this directory with
`sha256sum -c ../results/height/relative514/pairs/sources.sha256`.
The [driver](replay_pairs.sh) checks the archive digest and all input
files, regenerates the three lists, reconstructs and verifies the
embeddings, and checks the determinant and length inequalities.
See the [clean replay log](../results/height/relative514/pairs/replay.log).
The original numerical search files are unnecessary for this replay.
