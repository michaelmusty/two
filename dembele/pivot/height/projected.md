# Six reductions modulo the quadratic subfield

See [passes seven and eight](followup.md) for the current record.
The [replay from a checkout](portable.md#replay-from-a-checkout)
now reproduces both pair comparisons and the search checkpoints
without the original basis archive.

Let $M$ be the [degree-514 D193 field](../../certificates/field-d193.md),
$K=\mathbf Q(\rho)$ with $\rho=\sqrt 2$, and $R=\mathbf Z[\rho]$.
Among integral generators of $M$ we want to minimize
$T_2(x)=\sum_\sigma|\sigma(x)|^2$, counting both members of a complex pair.

The first column of pass six gave a generator $\alpha$ with

$$
8711235.6854 < T_2(\alpha) < 8711235.6855 .
$$

This improves the [previous best](centered.md#what-the-equations-accomplish)
by 14.39%. It also gives smaller coefficients. The
[absolute minimum](polredabs-bound.md) is below 3,190, so we can
exclude every equation here as the answer to `polredabs`.

## Equations for the same field

The table gives $T_2$ rounded to two places and the maximum and sum
of the bit lengths of the 515 absolute coefficients, including the
leading 1. Each JSON file gives the monic absolute polynomial in
`coefficients` and the relative polynomial and field map in `u`,
`v`, `psi_u`, `psi_v`. The coefficients are decimal strings,
constant first.

| Generator | $T_2$ | Max bits | Total bits |
|---|---:|---:|---:|
| [$\alpha$](../results/height/projected/pass6/centered.json) | 8,711,235.69 | 3,408 | 945,309 |
| [$\alpha+2-2\rho$](../results/height/projected/pass6/total.json) | 8,718,123.69 | 3,406 | 944,359 |
| [$\alpha+5-3\rho$](../results/height/projected/pass6/budget.json) | 8,734,657.69 | 3,404 | 947,924 |
| [$(1+\rho)^{-2}(\alpha+15-9\rho)$](../results/height/projected/pass6/height.json) | 153,056,259.74 | 3,402 | 1,085,786 |

Write $g=u+\rho v$ and $\Psi=\psi_u+\rho\psi_v$ in the
[equation and map for column 1](../results/height/projected/pass6/reduced_poly.gp).
The absolute polynomial is $u^2-2v^2$, and the D193 generator is
$\theta=\Psi(\alpha)/g'(\alpha)$. After a change of variable the
same formulas apply with the new coefficients and generator.

The [interval calculation](#recovering-a-polynomial-directly-from-the-embeddings)
and the [reconstruction modulo 41 primes](../results/height/projected/pass6/h08.log)
gave [identical files](../results/height/projected/pass6/match.log).
The [GMP check](../results/height/projected/pass6/h11.log) independently
verified $g'^{257}f(\Psi/g')=0\bmod g$ over $R$, where $f$ is the
[D193 factor after scaling](../review/r02_export.py).
The [514 disjoint root disks](../results/height/projected/pass6/affine.log)
certify separability. Thus $g'$ is invertible modulo $g$.
Since $f$ is irreducible, the induced map between two $K$-algebras
of dimension 257 is an isomorphism. As $v\ne0$ and $\deg v<257$,
each generator recovers $\rho=-u/v$ and has absolute degree 514.

## What is optimal in this family?

The [affine calculation](affine_reduced.py) considers *all* integral
generators in $K+K\alpha$. The [denominator test](centered.md#coefficient-height-in-each-affine-family)
gives gcd 256 for the centered trace differences. At the prime of
$R$ above 2 the possible common residue is 0, and the norm of
$g(0)$ has 2-adic valuation 2, less than 257. This excludes the
last possible denominator. Both slope and translation belong to $R$.

The trace of $\alpha$ to $K$ is $30-30\rho$. The two sums of squared
distances from the respective means exceed 4,411,110 and 4,300,103.
Any slope other than $\pm1$ or 0 therefore gives $T_2>4\cdot4300103$.
Among translates of $\pm\alpha$, the trace is already centered.
This proves the first minimum.

For the middle rows we required $T_2$ at most the ninth-pass
record of $10175660.1245\ldots$. Translation by $-a-b\rho$ adds

$$
514(a^2+2b^2)-4(30a-60b)
$$

to $T_2$. By the two certified intervals this integer may be at
most 1,464,424. The [enumeration](projected_budget.py) computes
the two bit counts for [all 6,332 eligible shifts](../results/height/projected/pass6/budget.log).
The second row minimizes the sum and the third minimizes the maximum,
breaking ties by the smaller $T_2$.

Without a $T_2$ constraint the [product bounds](../results/height/projected/pass6/affine.log)
exclude nonunits and restrict the power of $1+\rho$ to $-5,\ldots,5$.
After testing the constant coefficient only 165 exact comparisons
remain. The smallest possible maximum absolute coefficient occurs
for shift $(-15,9)$ and powers $-2$ and $-3$, up to sign. We saved
the former as it uses fewer bits in total. The height comparison
here is confined to $K+K\alpha$.

## How we found the generator

We took the default [relative basis](relative514.md) with last two
columns $1,\rho$. For each of the first 512 columns $x$, the
[export](projected_export.gp) uses the orthogonal projection

$$
x-\frac{\mathrm{Tr}_{M/K}(x)}{257}
$$

in the Minkowski embedding of the root field $M$. The two removed
directions give no primitive generators by themselves. Projecting
lets us search for a short class first and choose its shortest
integral lift afterward. We multiplied by $2^{100}$ and rounded
to integers for [windowed BKZ](../reduce/h14_bkz_windows.py).
The windows have length 85 with offsets 0 and 42. Six workers ran
one sweep per call, with 260-bit Gram–Schmidt precision and the
saved state carried into the next call. The first three passes
used block size 62, the last three 64.

The [import](projected_import.gp) checks each cumulative integer
matrix has determinant $\pm1$, applies it to the original columns
and subtracts the nearest element of $R$ to each relative mean.
Both trace coordinates now lie in $[-128,128]$. The [identity
control](../results/height/projected/control/rank.log) recovered
the old ranking. The [first](../results/height/projected/pass1/post.log)
and [second](../results/height/projected/pass2/post.log) passes
gave $T_2\simeq9788247.13$, followed by the
[third-pass improvement](../results/height/projected/pass3/post.log).
Passes [four](../results/height/projected/pass4/post.log)
and [five](../results/height/projected/pass5/post.log) retained
that winner. [Pass six](../results/height/projected/pass6/post.log)
improved on it again. The ranking is numerical.
The proof below starts with the integer changes of basis and does
not require reproducing the BKZ decisions.

## The minimum over all pairs

Append the six sets of centered lifts to the original
[1,474 classes](pairs.md) and keep first occurrences up to sign.
[The resulting list](projected_append.gp) has 4,523 entries.
The additions by pass are 509, 504, 512, 509, 509 and 506.
Pass six starts at $x_{4018}$. We prove that the minimum of
$T_2$ on the primitive integral elements of

$$
\bigcup_{1\le i<j\le4523}(K+Kx_i+Kx_j)
$$

occurs precisely at $\pm x_{4018}=\pm\alpha$. The
[verification log](../results/height/projected/pairs.log) records
the following checks.

* The [same coordinate forms and retraction](pairs.md#why-denominators-cannot-help)
  give coprime determinant norms for all 10,226,503 pairs. Thus the
  two coefficients and the translation belong to $R$ even when the
  search allows arbitrary elements of $K$.
* For each real place of $K$ use the [certified embeddings](pair-embeddings.md)
  and project away the mean. Rounding the components to 32 fractional
  bits and the Gram entries to integers gives
  [error below 2 per entry](pairs.md#a-common-lower-bound-at-each-real-place).
  The [minimum check](projected_minimum.gp) bounds every two-column
  Gram matrix below by $1550000 I$. After subtracting this multiple
  of the identity it lowers each diagonal by 2 and increases the
  absolute off-diagonal by 2. All the diagonal and determinant
  lower bounds are positive.
* The squared embeddings of $u+v\rho$ sum to $2u^2+4v^2$.
  Two nonzero coefficients have combined sum at least 6 unless
  both are signs. This gives $T_2\ge9300000$ in the first case.
  For sums and differences the direct lower bound is 9,592,207.
  A single coefficient other than 0 or a sign gives at least
  $4\cdot4161015$. For single columns with sign the lower bound
  outside column 4018 is 9,157,371. Each signed column has a unique
  [shortest translate](relative514.md#which-cosets-matter).

The [class comparison](projected_match.gp) verifies the stored
coordinate vector against $x_{4018}$ and checks the polynomial
independently. In the absolute quotient modulo $p=1000000007$,
write $z$ for the variable and substitute $\rho=-u(z)/v(z)$,
$t=\Psi(z)/g'(z)$. An inverse substitution $r(t)=z$ is checked in
that quotient. The exact action of $\theta$ gives
$r(\theta)\equiv x_{4018}\pmod{p\mathcal O_M}$. The same congruence
holds for $\alpha$ by the inverse identity and the verified field
map. The absolute polynomial bounds every conjugate of $\alpha$
by 65,536, and the embedding check bounds those of $x_{4018}$ by
4,096. Their difference divided by $p$ is integral with all
conjugates of modulus less than 1. Its norm forces it to vanish.

The [earlier exclusion using three columns](triples.md) concerns
the original list. Extending that calculation to all 4,523
classes would be a separate problem.

## Recovering a polynomial directly from the embeddings

The [same embedding proof](pair-embeddings.md) works at higher
precision. In the [replay](../results/height/projected/recover.log)
we use 2,816 fractional bits and check the row error is below
$2^{-2520}$ and the eigenvalue error for $\theta/s$ is below
$2^{-2600}$, with the D193 scale $s<2^{410}$.
[Selecting the column](projected_select.gp) gives its exact coordinates
in the tenth-pass basis, each of magnitude less than $2^{64}$.
Thus the component errors are below $2^{-2456}$ for $\alpha$ and
$2^{-2190}$ for $\theta$.

Fix one real embedding of $K$. For each extension $i$ to $M$ let
$a_i$ and $t_i$ be the images of $\alpha$ and $\theta$. We form

$$
g(X)=\prod_i(X-a_i),\qquad
\Psi(X)=\sum_i t_i\prod_{j\ne i}(X-a_j).
$$

The two polynomials have coefficients in $R$ since the conjugates
are integral and the Galois action over $K$ permutes the pairs.
Evaluating the second expression at $a_i$ gives $t_i g'(a_i)$.
The [interval code](projected_recover.py) starts with conjugate
pairs and combines disjoint subsets by
$(g_1g_2,g_1\Psi_2+g_2\Psi_1)$. For the two real values $c_+,c_-$
of a coefficient we enclose $(c_++c_-)/2$ and
$(c_+-c_-)/(2\sqrt2)$ using 3,000-bit interval arithmetic.
Each of the 1,030 intervals has width below $2^{-100}$ and
contains precisely one integer. The resulting equation and map
match the modular reconstruction byte for byte. The expensive
embedding step is shared by all columns in this basis.

## Replaying the checks on Châtelet

Run in this directory with Sage and PARI/GP 2.17.4. Use new output
directories. The [driver](replay_projected.sh) runs three checks.

1. The first needs only the checkout. It rebuilds $f$ from the
   [original JSON](../results/theta_d191/polynomial257.json),
   verifies the exact field map with GMP, certifies all root disks,
   repeats the optimizations and compares all four JSON files.
   Use `interim` in place of `equations` to check the earlier
   [third-pass results](../results/height/projected/pass3/), including
   the [shift](projected_tradeoff.py) that first improved all three
   previous records.
2. The second uses the [previously verified basis archive](relative514.md#reproduction-on-châtelet)
   on Châtelet. It checks the archive and file hashes and rebuilds
   the list, the integrality checks, the action of $\theta$, the
   embedding bounds and the minimum. For an independent check of
   the input basis, first run `replay_relative.sh` as described there.
3. The third uses the checked action from the second run. It also
   works with the original [pair replay](pairs.md#replaying-the-checks),
   as the basis of the action is unchanged.

The saved pair and recovery logs omit PARI stack growth messages.
The `proof.sha256` files in passes three and six record the inputs
on Châtelet. The checkout only needs `reduced_poly.gp` from each of
these lists for the first check.

```sh
root="$HOME/two_remote_magma/paper_reduce/relative514.5mVh1D"
export GP="$HOME/two_remote_magma/reduce_poly/sw/pari-inst/bin/gp"
bash replay_projected.sh equations "$root/equations-new"
bash replay_projected.sh pairs "$root/exact-inputs.tar.gz" "$root/projected-pairs-new"
bash replay_projected.sh recover "$root/projected-pairs-new" "$root/recovery-new"
```

To repeat the numerical search, use the original
[inputs and hashes](../results/height/projected/source.sha256)
and a fresh working directory. The default relative run supplied
`field/primal.bin`. Each `change.gp.gz` in the
[results](../results/height/projected/) is the cumulative
`rows.txt.U.gp` from that pass compressed with `gzip -9n`.

```sh
set -eu
src=$PWD
export GPRC="$src/gprc" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
mkdir "$root/projected-new"
cd "$root/projected-new"
ln -s "$root/field/primal.bin" source.bin
ln -s "$src/projected_export.gp" .
ln -s "$src/../reduce/h14_bkz_windows.py" .
"$GP" -q projected_export.gp </dev/null
mv rows.tmp rows.txt
sha256sum -c "$src/../results/height/projected/source.sha256"
for i in {1..6}; do
    size=62
    if ((i > 3)); then size=64; fi
    mkdir "pass$i"
    sage -python -B h14_bkz_windows.py rows.txt "$size" 85 1 260 6
    cp rows.txt.{ckA,ckU,U.gp} "pass$i/"
    (
        cd "pass$i"
        ln -s ../source.bin "$root/projected-pairs-new/coordinates.gp" .
        ln -s "$HOME/two_remote_magma/reduce_poly/geom.bin" .
        "$GP" -q "$src/projected_import.gp" </dev/null
        mv primal.tmp primal.bin
        "$GP" -q "$src/export.gp" </dev/null
        python3 -B "$src/rank.py"
    )
done
```
