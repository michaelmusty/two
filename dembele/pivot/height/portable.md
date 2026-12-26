# Replaying the degree-514 search from two equations

The [first six passes](projected.md) used an integral basis built
from the original trace forms. There is a shorter way to certify the
same computations. Two reduced polynomials have coprime indices in
the ring of integers. This gives a check of the full integral basis,
a way to restart the reduction, and exact equations for new columns
from the files in this repository.

## The certificate

Use the [centered generator from the ninth BKZ-60 pass](../results/height/center60/pass9/centered.json)
for $x$ and the [sixth projected pass](../results/height/projected/pass6/centered.json)
for $y$. Denote their monic absolute polynomials by $f_x,f_y$.
Let $M$ be the degree-514 root field, $K=\mathbf Q(\rho)$ with
$\rho=\sqrt2$, and $\theta$ the D193 generator.

[The calculation](../results/height/portable/order.log) gives the
following absolute polynomial discriminants. Computing these
resultants uses only the two coefficient lists.

| Polynomial | Bit length of absolute discriminant | Valuation at 2 |
|---|---:|---:|
| $f_x$ | 1,909,511 | 2,913 |
| $f_y$ | 1,876,425 | 2,915 |

Their gcd is **exactly** $2^{2913}$. The [check modulo 64](centered.md#a-short-discriminant-check-at-2)
for $x$ shows that the field discriminant has 2-adic valuation
2,913. Once the two generators are in the same field, the field
discriminant divides both polynomial discriminants. This recovers
the field discriminant without factoring either odd part.

Here is the common field and basis check. All proposals in
[basis.gp.gz](../results/height/portable/basis.gp.gz) are integral
matrices. Call them $A,B,J,H,E$, with $e$ the first of the two
columns of $E$. The [verifier](portable_order.gp) works as follows.

1. Write each relative polynomial as $u+\rho v$. The
   [coefficient check](portable.py) verifies $f=u^2-2v^2$.
   A reduction at one of $\rho=\pm8\bmod31$ is irreducible of
   degree 257. Since $0\ne v$ has degree below 257, a root
   recovers $\rho=-u/v$. Hence each $f$ is irreducible over
   $\mathbf Q$ of degree 514.
2. We check $f_x(A)e=0$ and $e^tHe=514$. Irreducibility makes
   $e,Ae,\dots,A^{513}e$ a rational basis. Identify $e$ with 1
   and $A$ with multiplication by $x$. Any matrix commuting with
   $A$ acts by multiplication by its value at $e$. Thus $B$ and
   $J$ give elements $y$ and $\rho$ by the checked commutations.
   We check $J^2=2I$, $Je=E_{*,2}$ and $f_y(B)e=0$. The relative
   equations hold with the same choice of $\rho$.
3. The supplied form $H$ is symmetric and $A^t H=HA$.
   For $0\le j<514$ we verify $e^t H A^j e=\mathrm{Tr}(x^j)$
   by Newton sums. Moving powers of $A$ to the other argument
   identifies $H$ with the absolute trace pairing on the entire
   rational vector space.
4. The lattice $\Lambda$ with these 514 coordinate vectors as
   basis contains both $\mathbf Z[x]$ and $\mathbf Z[y]$, since
   $e,A,B$ are integral. Its trace determinant is $2^{2913}$.
   The squares of the two indices in $\Lambda$ are therefore
   $|\mathrm{disc}(f_x)|/2^{2913}$ and
   $|\mathrm{disc}(f_y)|/2^{2913}$. They are coprime. The index
   of $\mathbf Z[x]+\mathbf Z[y]$ in $\Lambda$ divides both
   indices, so the sum is all of $\Lambda$. In particular every
   member of $\Lambda$ is integral. The field discriminant now
   shows $\Lambda=\mathcal O_M$.
5. With $g,\Psi$ from the file for $y$, we check
   $g'(B)\theta=\Psi(B)e$ on the supplied [coordinate column](../results/height/portable/theta.txt),
   using $J$ for coefficients in $K$. This ties the column to
   the same map as in the [exact substitution check](../results/height/projected/pass6/h11.log).
   To check that substitution against the original input independently,
   use the `equations` command below.

The original matrices were [proposed](portable_build.gp) from
the checked embeddings of the earlier calculation. The five exact
checks above are independent of its rounding decisions. As a control,
we added 1 to the first coordinate of $\theta$ in a scratch copy.
The action and trace checks still passed and the verifier rejected
the modified column at the derivative identity in step 5.

## Verifying the search

[The two initial changes of basis](../results/height/portable/initial.gp.gz)
put the two relative bases into the coordinates just certified.
[The list builder](portable_list.gp) checks their determinants and
traces, reconstructs the original 1,474 classes and applies the
saved cumulative changes of basis. It checks $x=-x_2$ and
$y=x_{4018}$ in that list.

We use the [embedding proof](pair-embeddings.md) with $x$ in place of
$\theta$. Its denominator scale is 1. The driver multiplies both the
action and the proposed eigenvalues by $2^{16}$ when testing the
separation of the discs. This preserves the embedding rows.
[The same determinant test](pairs.md#why-denominators-cannot-help)
uses the first 256 coordinates of $J$ in this basis. The
[comparison of centered Gram matrices](projected.md#the-minimum-over-all-pairs)
is unchanged.

The [export](portable_export.gp) evaluates the original projected rows
at scale $2^{100}$. The absolute values of the 514 entries in the
first row are all distinct and nonzero. Their ranks and signs in
[the original order](../results/height/portable/ordering.json) undo
the permutation and complex conjugations caused by changing the
polynomial. Applying the cumulative integer change to these rows
recreates both saved matrices. The driver checks the SHA-256 digests
of the input rows and of each checkpoint file. Only the search
uses this rounding. The inequalities in the proof use certified
embedding errors instead.

## Recovering an equation and its field map

For a new centered column $z$, [portable_map.gp](portable_map.gp)
uses the power basis of $x$ modulo a prime to propose a matrix $M_z$
taking $A^j e$ to $A^j z$. If needed, it combines modular images.
The program always checks the integral identities $M_z e=z$ and
$M_z A=A M_z$. By cyclicity these uniquely determine multiplication
by $z$.

From $H$ and $J$ we get the two rows of the relative trace by
pairing with $1/2$ and $\rho/4$. Pairing with $\theta/2$ and
$\rho\theta/4$ instead gives the trace after multiplication by
$\theta$. Apply these to $M_z^j e$. Newton sums recover
$g(X)=\sum_{i=0}^{257}c_iX^{257-i}$ with $c_0=1$. The numerator
of the map to D193 is the polynomial part of the following product
at infinity.

$$
\Psi(X)=\left[g(X)\sum_{j\ge0}
\mathrm{Tr}_{M/K}(\theta z^j) X^{-j-1}\right]_{\ge0}.
$$

Indeed the series is the sum over the embeddings above $K$ of
$\sigma(\theta)/(X-\sigma(z))$. Multiplying by $g$ gives the
interpolation formula $\Psi(z)=\theta g'(z)$. This procedure uses
only integer and rational arithmetic. The [replay](../results/height/portable/maps.log)
compares all 1,030 integer components of the two polynomials for
each of the new records. The coordinate row changes because the
original reconstruction used the H07 basis.

## Replay from a checkout

Run these commands from `dembele/pivot/height` on Châtelet or a
similar Linux host. We used SageMath 10.3 with fpylll and gmpy2,
PARI/GP 2.17.4, Bash and GNU utilities. Set `GP` to the absolute
path of the GP executable if it is outside the search path. Use
a fresh work directory. The scripts write their own intermediate
files there. Keep the checkout fixed until they finish.

```bash
work=$(mktemp -d)
bash replay_projected.sh equations "$work/field"
bash replay_portable.sh order "$work/order"
bash replay_portable.sh pairs "$work/order" 6 "$work/six"
bash replay_portable.sh pairs "$work/order" 8 "$work/eight"
bash replay_portable.sh pairs "$work/order" 9 "$work/nine"
bash replay_portable.sh pairs "$work/order" 12 "$work/twelve"
bash replay_followup.sh "$work/order" "$work/equations"
bash replay_followup.sh "$work/order" "$work/latest" "$work/twelve"
```

The first command exports the [original relative polynomial](../results/theta_d191/polynomial257.json)
at the D193 scale, checks the pass-six field map by direct GMP
substitution and reproduces the pass-six JSON files. The `order`
command runs the two discriminant checks and the matrix proof.
The [pass-six](../results/height/portable/pairs6.log),
[pass-eight](../results/height/portable/pairs8.log),
[pass-nine](../results/height/portable/pairs9.log) and
[pass-twelve](../results/height/portable/pairs12.log) comparisons
can then run independently. Each reconstructs its own checkpoint
from the cumulative changes and checks all four saved hashes.
The last two commands verify the equations, field maps, root disks
and affine searches for [passes seven and eight](followup.md)
and [pass twelve](followup.md#projected-passes-ten-through-twelve).
To check the latest result alone, use the `order` step, `pairs`
with 12, and the final command. It checks column 6 against the
coordinates of class 7,070 from `action.bin`. The older coordinate
label `TenthPassCoordinates` denotes the basis used by the portable
order, independently of the projected pass number.
None of these commands needs the original private basis archive.
On Châtelet we used
`GP="$HOME/two_remote_magma/reduce_poly/sw/pari-inst/bin/gp"`
as an exported environment variable.

To repeat the separate GMP substitution for each new equation,
reuse the scaled input from the first step. Allow enough CPU time
for each call. On Châtelet the pass-twelve substitution used
[415 CPU seconds](../results/height/projected/pass12/h11-time.log).

```bash
for dir in "$work/equations"/pass{7,8} "$work/latest/pass12"
do
    cp "$work/field/fAB.gp" "$dir/"
    sage -python -B ../reduce/h11_verify_gmp.py "$dir" > "$dir/h11.log"
    grep -Fx "F(Psi, g') mod g = 0: True" "$dir/h11.log"
done
```

For provenance, the original [six-pass calculations](projected.md#replaying-the-checks-on-châtelet)
give `action.bin` and `coordinates.gp` from `pairs` and `places.bin`
from `recover`. In a fresh directory, link the first two under
their own names and the last as `precise.bin`. Running
`gp -q -D parisizemax=10G -D nbthreads=2 -D threadsizemax=768M /path/to/portable_build.gp`
there reproduced `theta.txt` and the decompressed `basis.gp`
and `initial.gp` byte for byte.

## Continue a reduction

Keep the restored checkpoint intact. Copy its three inputs to a
fresh directory for the next sweep. The following example uses
the settings of the [ninth projected pass](followup.md#the-ninth-projected-pass).
It starts from pass eight to reproduce that step. Use `"$work/twelve"`
in the copy command to continue from the latest checkpoint.
The last command extracts the centered lift of the first column
of the new basis, writing `reduced_poly.gp`.
Select a different column by replacing `1` with its one-based index.

```bash
src=$PWD
mkdir "$work/next"
cp "$work/eight"/rows.txt{,.ckA,.ckU} "$work/next/"
(
    cd "$work/next"
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 sage -python -B \
        "$src/../reduce/h14_bkz_windows.py" rows.txt 66 85 1 260 6
)
bash replay_portable.sh map "$work/order" "$work/next/rows.txt.U.gp" 1 "$work/column"
```

To test a new candidate, copy `fAB.gp` into `"$work/column"`
and run the same GMP check there. The map computation by itself
makes no claim about the length of the new generator. Verify its
root disks and length as in the [affine calculation](centered.md#replaying-the-calculations)
before comparing it to the record.
