# Reduction over the quadratic subfield

Let $K=\mathbf Q(\rho)$, $\rho=\sqrt2$, and $R=\mathbf Z[\rho]$.
In the [D193 root field](../../certificates/field-d193.md) $M$,
every algebraic integer outside $K$ generates $M$ over $\mathbf Q$
by the [two cycles at 31](polredabs-bound.md#which-elements-generate-the-field).
The goal is the absolute `polredabs` polynomial. We can use $K$ to
organize the search without changing PARI's absolute objective.

**Result.** Both reductions recover the same best generator as the
ninth pass. The [exact exclusion](#an-exact-exclusion) rules out all
integral generators of the form $ax+b$ with $a,b\in K$ whenever
$x$ is a single column, a sum or a difference from the three lists.
The canonical polynomial remains unknown.

## Which cosets matter

We work with $\mathcal O_M/R$. A nonzero class has a unique lift
of smallest $T_2$. If the relative trace of a representative is
$a+b\rho$, subtract the element of $R$ obtained by rounding $a/257$
and $b/257$ separately. This centers the trace at $u+v\rho$ with
$-128\le u,v\le128$. For the resulting element $\alpha$ put
$w=\alpha-(u+v\rho)/257$. Then

$$
T_2(\alpha)=T_2(w)+\frac{2(u^2+2v^2)}{257}.
$$

The two terms are orthogonal because $K$ is totally real and $w$ has
relative trace zero. The odd denominator prevents ties in the rounding.
We use the projected coordinates for reduction and score the actual
integral lifts. The trace correction can change the ranking.
This is the projection in the [relative Hunter argument](polredabs-bound.md#a-bound-for-the-minimum).

## A benchmark with a provable canonical answer

Take $\epsilon=1+\rho$ and $z^{257}=\epsilon$, as in
[degree514.gp](degree514.gp). Put $F=K(z)$. The discriminant of
$X^{257}-\epsilon$ over $K$ is a unit times $257^{257}$. Translating
by $\epsilon$ makes this polynomial Eisenstein at both primes over
257. Indeed $60^2\equiv2\pmod{257}$, so 257 splits in $K$.
Every intermediate binomial coefficient is divisible by 257 and
the constant term is $\epsilon^{257}-\epsilon$.
It belongs to $257R$, and the norm of its quotient by 257 is 234
modulo 257. Thus $[F:K]=257$ and $\mathcal O_F=R[z]$, by
[the Eisenstein criterion for the local ring](https://math.mit.edu/classes/18.785/2021fa/LectureNotes11.pdf#page=1)
at 257 and the discriminant elsewhere.

Write an algebraic integer as $\sum_{j=0}^{256}c_j z^j$, $c_j\in R$,
and write $c_{j,+},c_{j,-}$ for its two images. Take $\epsilon>1$
in the following expression. Summing over the roots of unity in
each block cancels every cross term and gives

$$
T_2=257\sum_{j=0}^{256}
\left(c_{j,+}^2\epsilon^{2j/257}+c_{j,-}^2\epsilon^{-2j/257}\right).
$$

A nonzero term contributes at least $514|N(c_j)|$. The value at $z$
is $257(\epsilon^{2/257}+\epsilon^{-2/257})=514.0120906\ldots$.
A competing primitive generator must therefore have exactly one
nonzero coefficient, a unit, and $j>0$. The units are
[$\pm\epsilon^k$](centered.md#coefficient-height-in-each-affine-family).
The minimum is attained at $|257k+j|=1$. This gives precisely
$\pm z,\pm z^{-1}$, all primitive since $\rho=z^{257}-1$.
The two equations are related by $X\mapsto-X$ and have the same
discriminant. [PARI's sign convention](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html#polredabs)
selects

$$
X^{514}-2X^{257}-1.
$$

For the benchmark we change basis by an integral matrix with
entries $\min(i,j)$, the product of the unit lower
triangular matrix of ones with its transpose. This mixes the supplied
power basis. The [computed result](../results/height/relative514/bench/relative.log)
is $-z$ after mixing. The [default call](../results/height/relative514/bench/default.log)
also recovers $z$ up to sign. We check the inverse map to the original scaled generator
$\theta=sz$ by [direct substitution](relative_benchmark.py) and
[bounded modular verification](../results/height/relative514/bench/check.log).
The argument above certifies the benchmark independently of what
the reduction finds. The orthogonality of the powers of $z$ is
specific to the benchmark. As a negative control we added 1 to the
winning column. The [trace check rejected it](../results/height/relative514/bench/rejected.log)
even though the modified basis is still unimodular.

## Checks for the D193 calculation

[relative_basis.gp](relative_basis.gp) starts from a copy of the
tenth-pass `primal.bin`. Write $X$ for its real embedding matrix
and $T$ for its integer coordinates in the H07 basis. The columns for
$1,\rho$ in H07 coordinates come directly from
[the trace dual](../reduce/h07_primal.gp). Solving for them in the
tenth-pass basis gives a two-column matrix $B$. Each column has 514
nonzero entries. A Hermite normal form computation on $B^t$ extends
$B$ to a full integral basis. This works because $R$ is the full
intersection of the ring of integers with $K$.

We project away from this plane, apply PARI's `qflll` to the projected
basis rounded after scaling by $2^{200}$, then center each lift. The
precision and the reduction affect which candidates we see.
[relative_traces.gp](relative_traces.gp) separately checks that the
reported change of basis is unimodular over the integers and that every
lift has the correct relative trace.

Here is the exact trace check. Let $Y$ be the integral matrix stored by
[H06](../reduce/h06_two_part.gp), and write $p+\rho q$ for the first
row of the D196 relative trace matrix, with $p,q$ viewed as columns.
Since $l_1=1$, these are the traces of the $l_i$. The two rows of $F$
give the integer components of the relative trace in H07 coordinates.
The H07 basis formula gives

```math
Y F^t=4
\begin{pmatrix}
2q & p\\
p & q
\end{pmatrix}.
```

We propose $F$ from the embeddings and check this entire identity over
the integers. A nonzero determinant of $Y$ modulo a prime certifies
uniqueness. Thus for the new basis matrix $U$ the two rows of $FU$
give the traces without any numerical assumption. The final two
columns must represent $1,\rho$ and the first 512 must have both
components in $[-128,128]$.

## What the two reductions found

Both runs used PARI/GP 2.17.4 on Châtelet with the same
[inputs](../results/height/relative514/inputs.sha256). PARI's
[`qflll` flag 1](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Vectors__matrices__linear_algebra_and_sets.html#qflll)
disables the recursive FLATTER routine. The default call used flag 0.
Each run recovered the [pass-nine element](centered.md#what-the-equations-accomplish)
up to sign and translation by $R$. This is an equality of integer
coordinates. The values of $T_2$ in the table are numerical.

| Reduction | New classes versus pass ten | Least $T_2$ among new columns | Best $T_2$ overall | Choices screened |
| --- | ---: | ---: | ---: | ---: |
| [Default](../results/height/relative514/default/relative.log) | [497](../results/height/relative514/default/traces.log) | 11,181,386.01 | 10,175,660.12 | [498,919](../results/height/relative514/default/rank.log) |
| [Flag 1](../results/height/relative514/classic/relative.log) | [497](../results/height/relative514/classic/traces.log) | 12,035,145.36 | 10,175,660.12 | [502,860](../results/height/relative514/classic/rank.log) |

[The numerical screen](rank.py) considered 261,632 sums and differences
per run and retained a selection for shifts and powers of $1+\rho$.
The numbers screened can include repetitions. The [default](../results/height/relative514/default/ranking.json)
and [flag 1](../results/height/relative514/classic/ranking.json)
rankings also left the 3,410-bit coefficient record intact.

## An exact exclusion

Combine the 514 centered columns from pass ten and the first 512
columns from each reduction. Discard zero and identify equal elements
up to sign. This gives $m=1474$ representatives $x_i$ of nonzero
classes modulo $R$. For each

$$
x=x_i \quad\text{or}\quad x=x_i\pm x_j \quad (i<j)
$$

**every algebraic integer $a x+b$ with $a,b\in K$ and $a\ne0$
has $T_2\ge3190$.** By the [global bound](polredabs-bound.md#a-sharper-bound-by-changing-the-metric-on-the-subfield),
none can give the absolute reduced polynomial. The
[calculation](../results/height/relative514/moments.log) tests
$m^2=2{,}172{,}676$ expressions, including pairs drawn from different
runs. Two expressions can describe the same family.

In particular, the canonical generator cannot be a single column
or a translated and rescaled sum or difference. The subsequent
[pair calculation](pairs.md) treats arbitrary ratios of coefficients
on two columns and allows the first 152 columns of pass ten as well.
The [triple calculation](triples.md) extends this to three columns
beyond those 152. The earlier
[proof for $1,A,B,C$](centered.md#what-the-equations-accomplish)
covers all ratios in that particular span.

### Centered traces

Write $n=257$, $s_j=\mathrm{Tr}_{M/K}(x^j)$, $\mu=s_1/n$ and
$N=N_{K/\mathbf Q}$. For $k=2,3$ use
$Q_k(x)=n^{k-1}\mathrm{Tr}_{M/K}((x-\mu)^k)$. Explicitly,

$$
Q_2=n s_2-s_1^2,\qquad
Q_3=n^2s_3-3n s_1s_2+2s_1^3 .
$$

These are integral for integral $x$ and
$Q_k(ax+b)=a^kQ_k(x)$. At a real place $e$ of $K$, let
$t_e$ be the sum of $|\sigma x|^2$ over $\sigma$ above $e$.
Subtracting the mean can only decrease this sum. Thus

$$
|e(Q_k)|\le n^{k-1}
\sum_{\sigma\mid e}|\sigma(x-\mu)|^k
\le n^{k-1} t_e^{k/2}.
$$

Taking the product and using $4t_+t_-\le T_2(x)^2$ gives
$2^k|N Q_k(x)|\le n^{2k-2}T_2(x)^k$.
For $a\in R$ nonzero, $|Na|\ge1$. If $T_2(ax+b)<3190$ then

$$
4|N Q_2(x)|<(257\cdot3190)^2,\qquad
8|N Q_3(x)|<257^4\cdot3190^3.
$$

The absolute value of the centered residue of any integer is a
lower bound on its absolute value. [The checker](relative_moments.gp)
evaluates $Q_2$ by the relative trace pairing at both square roots
of 2 modulo $4611686018427388039$. Their product gives the norm
modulo this prime. This excludes all but 19 expressions. On these
it computes the relative characteristic polynomials independently by
[the D193 field arithmetic](../reduce/x01_modp.gp), using this prime
and $4611686018427388073$. Newton sums reproduce the first two traces
and give the third. Combining the two norm residues excludes all 19.
No archimedean approximation is used in these inequalities.

### Allowing denominators

Let $L_i$ extract the $i$th integer coordinate in the H07 basis.
The forms $\phi_i(y)=L_i(\rho y)+\rho L_i(y)$ are $K$-linear
because $\rho^2=2$. They take $\mathcal O_M$ into $R$. For
$i=1,3,\ldots,127$, put

$$
\Delta_i(y)=\phi_i(1)\phi_{i+1}(y)-\phi_{i+1}(1)\phi_i(y).
$$

For each tested $x$ the gcd of the 64 norms $N\Delta_i(x)$
is 1. The computation stops for a given $x$ as soon as the gcd
reaches 1. To check the coordinate forms, the program solves for
the first 128 columns of $Y^{-1} JY$, where $Y$ is the H06 matrix
and $J$ sends $(u,v)$ to $(2v,u)$. It verifies the defining matrix
identity over the integers. These columns give $L_i(\rho y)$ by
the trace-dual description of H07.

Suppose $ax+b$ is integral with $a,b\in K$. Then
$\Delta_i(ax+b)=a\Delta_i(x)\in R$, so
$a N\Delta_i(x)\in R$ by multiplication by the conjugate.
Bézout's identity gives $a\in R$. Consequently $b\in R$ too.
This completes the exclusion using the
[verification of the integral basis](relative-order.md).

## Reproduction on Châtelet

For the exact checks use [replay_relative.sh](replay_relative.sh) in
this directory with PARI/GP 2.17.4, Sage, Python 3.10 or later, FLINT,
GMP and an OpenMP C compiler. Set `GP` to an absolute path. The
[archive digest](../results/height/relative514/backup.sha256) and
[manifest](../results/height/relative514/replay-inputs.sha256) identify
the inputs. The 131 MiB `exact-inputs.tar.gz` is stored outside version
control. A verified copy is in the local results directory. The remote
copy is under `two_remote_magma/paper_reduce/relative514.5mVh1D`.

```sh
export GP="$HOME/two_remote_magma/reduce_poly/sw/pari-inst/bin/gp"
root="$HOME/two_remote_magma/paper_reduce/relative514.5mVh1D"
TRACE_THREADS=16 bash replay_relative.sh "$root/exact-inputs.tar.gz" "$root/check-new"
```

Choose an unused output directory. The [replay log](../results/height/relative514/replay.log)
records the checks. The driver regenerates the D193 polynomial and
the local basis at 2 using the repository sources. The archived
`coordinates.gp` consists of the three integer basis matrices and
the two-row trace map. The replay checks all four matrices directly.
The numerical embeddings and the choice of reduction routine do not
enter the proof.

To reproduce the search itself, run in this directory on Châtelet
with NumPy and the indicated pass-ten checkpoint. The two output
directories and the benchmark directory must be new.

```sh
paper="$HOME/two_remote_magma/paper_reduce"
order="$HOME/two_remote_magma/reduce_poly"
pass="$paper/center60.Yz2htn/continuation/pass10"
RELATIVE_CLASSICAL=1 bash run_relative.sh benchmark "$paper/test-new"
RELATIVE_CLASSICAL=0 bash run_relative.sh field "$paper/default-new" "$pass"
RELATIVE_CLASSICAL=1 bash run_relative.sh field "$paper/classic-new" "$pass"
src="$PWD"
(
    cd "$paper/default-new/field"
    export GPRC="$src/gprc" RELATIVE_ORDER="$order"
    export RELATIVE_OTHER="$paper/classic-new/field/primal.bin"
    "$GP" -q -D parisizemax=6G "$src/relative_order.gp" </dev/null
    "$GP" -q -D parisizemax=6G "$src/relative_moments.gp" </dev/null
)
```

The files in [the results directory](../results/height/relative514/)
omit PARI stack-growth warnings. The original unfiltered logs remain
on Châtelet. The exact comparison programs are specific to these inputs.
They check the location of the previously known generators and will
stop if a new experiment changes those columns.
