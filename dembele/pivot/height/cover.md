# A denominator test on the cubic cover

The [follow-up at 3](local.md) explains the correction to the
trace coordinates and compares the implied scales of AA and AC.

21 December 2026. For A, the trace-free calculation detects
**2459, 14423 and 5620469**, exactly the three large primes in the
[D188 scale](../../certificates/grouping-d188.md#a-scale-from-point-sums)
missing from the [base-curve calculation](functions17.md#screening-base-points-with-jets).
For C the [reconstruction](#finding-a-new-prime) predicts **7**
and **415368206653591**. A separate test at the new prime detects
a rank drop for C alone. The resulting [estimate](#implication-for-the-mixed-sum)
removes the apparent advantage of C in the comparison above 3.
This tests where evaluation at the base point could acquire a pole.
It does not compute the valuation of a sum of Weil values.

## The finite tests

Here $D$ is either base point and $D'=K-D$. The first rank is for
$D'$ and the control rank uses $D'+K$. The targets have dimensions
89 and 119. Both runs in the [replay](#replay-on-châtelet) agree
on the [first eleven primes](../results/height/cover/ranks.txt)
and the additional prime predicted below.

| Primes | A | A with twist | C | C with twist |
|---|---:|---:|---:|---:|
| 7 | 89 | 119 | 88 | 119 |
| 29 | 87 | 117 | 87 | 117 |
| 31, 673 | 89 | 119 | 89 | 119 |
| 701, 1783867 | 89 | 119 | 89 | 119 |
| 3023, 3821 | 89 | 119 | 89 | 119 |
| 2459, 14423, 5620469 | 88 | 119 | 89 | 119 |
| [415368206653591](../results/height/cover/large.txt) | 89 | 119 | 88 | 119 |

The same two dimensions are missing at 29 even after twisting.
Our presentation fails a necessary test there. Leave the cover
contribution at 29 unresolved. The earlier base-curve test for C
includes 29 independently. Passing the control is necessary but
insufficient to verify the local model at any prime.

## The trace-free equations

Use the [cubic and branching data](../../certificates/good-reduction-proof-d181.md)
of D181 and the [rational branch half](../../certificates/cm-frame-rational-double-cover.md)
of D76. Work in characteristic zero or at a specialization of
characteristic greater than three where the following divisor,
separability and local unit hypotheses hold. We use $K$ for the
canonical divisor on the genus-16 curve and $B=B_3$, $Z=D_{17}$,
$P=P_{32}$. Write $B_2=Z+P$ and $D_0=Z+3P$.
Let $\pi:Y\to C$ be the cubic map. Its ramification divisor is
$R_2+2R$, with $R_2$ over $B_2$ and $R$ over $B$.

For the theta test at $D_Y=\pi^*D+2R$, Riemann–Roch and duality give

$$
h^0(Y,D_Y)=h^0(Y,\pi^*D'+R_2).
$$

The trace splits off $H^0(D')$, the contribution on the base.
For the other summand put
$V=(\pi_*\mathcal O_Y(2R))^0$, where the superscript denotes the
trace kernel. Its degree is zero by Euler characteristics.
The different identifies its dual via trace with
$(\pi_*\mathcal O_Y(R_2))^0$. We need $H^0(V^\vee(D'))$.

Write $G$ for the [quadric](../results/height/cover/g.m) through
$D_0$, with residual zero divisor $G_0$. Divide the weight-two
coordinate of the cubic by $G$, obtaining a function $t$ with

$$
2t^3+3at+b=0,\qquad a=F_4/G^2,\qquad b=F_7/(\ell G^3).
$$

The vanishing at $G_0$ and the residual zeros of $\ell$ in D181
give $a\in H^0(2D_0)$ and $b\in H^0(3D_0+B)$. Assume $b$ has a
simple pole along $B$. The trace-free sections $t,t^2+a$ give an
inclusion

$$
\mathcal O(-D_0)\oplus\mathcal O(-2D_0)\ \longrightarrow\ V.
$$

The index divisor $I$ has degree 60. At $B$ the pole orders of
$t,t^2$ upstairs are one and two, so together with 1 they form a
basis of the allowed module there. Elsewhere use the discriminant
of the cubic basis, allowing for $D_0$ at its poles. With
$\Delta=2F_4^3\ell^2+F_7^2$ the result is

$$
\mathrm{div}(\Delta)=6G_0+2(\mathrm{div}(\ell)-B)+B_2+2I.
$$

The two trace coordinates of a dual section $v$ are
$w=\mathrm{Tr}(tv)$ and $u=\mathrm{Tr}((t^2+a)v)$, lying in
$H^0(D'+D_0)$ and $H^0(D'+2D_0)$. The local condition is

$$
2au-bw=0\quad\text{on }I.
$$

To see it, trivialize the twists at each point of $I$, and assume
$a$ is a unit there. Over a strictly henselian local ring the simple
root splits off. The difference of the other two roots has valuation
at least the multiplicity of $I$, by the discriminant and the two
unit differences with the simple root. Thus modulo that power of
the base uniformizer, the roots are $r,r,-2r$ with $r=-b/(2a)$.
The function $t^2+a-(b/(2a))t$ vanishes to that order in the
normalization. Pairing with $v$ gives the condition. It imposes
the full index length locally since $2a$ is a unit. This proves
sufficiency as well.

The quadrics $n,d$ have zero divisors $B_2+2B+T$ and $2E+T$,
respectively, with $\deg E=18$. By the D181 identity
$S^2=-3\Delta n d$ the function $\psi=S/(\ell G^3 n)$ has divisor
$I+E-3D_0-2B$. Consequently the desired trace-free space is the
kernel of the map

$$
(w,u,h)\longmapsto 2au-bw-\psi h.
$$

| Section | Divisor | Dimension |
|---|---|---:|
| $w$ | $D'+D_0$ | 20 |
| $u$ | $D'+2D_0$ | 40 |
| $h$ | $D'+D_0+E-B$ | 29 |
| Target | $D'+4D_0+B$ | 89 |

The sheaf map is surjective under the stated hypotheses. Off $I$
the last coefficient is a local generator in the indicated twists.
On $I$ the second coefficient is a unit. After adding $K$ throughout,
the obstruction to surjectivity on global sections vanishes.
Indeed $H^1(V^\vee(D'+K))$ is dual to $H^0(V(-D'))$, which is
contained in $H^0(Y,2R-\pi^*D')$. The latter divisor has degree
$18-45=-27$. This gives the rank-119 control.

## Implementation

The [Magma calculation](cover_screen.m) uses canonical forms
evaluated in the local parameter at $P$ from [script 41](../41_sqrt_discriminant.m).
At 7 we keep three 7-adic digits for the raw cubic, then divide by
the two contents before reducing. We saturate the quadrics through
$Z$ together with the relations of the curve over the integers.
Reducing the supplied rows directly gives only seven of the required
28 dimensions there. To avoid denominators in a particular expression
for $S$, extract the square root of the local series after dividing
by its leading coefficient. Require that it be a section of $9K$
and verify the square up to a nonzero scalar. Only the image of
multiplication by $S$ matters.

For $m=0,1$ corresponding to A and C we have
$D'=Z+3mB+(3m-2)P-mK$. The input spaces are computed as quotients
of canonical sections. For each allowed pole divisor take a section
$q$ vanishing there, raised to the required power. For a numerator
$L$, require $Lq'$ to be divisible by $q$ in the same section
space for other choices $q'$. True sections satisfy these tests.
We require the resulting spaces to reach their Riemann–Roch
dimensions. Quadrics through $E$ are computed with the Veronese
ratios as in [script 15](../15_lift_X_padic.m).

Clearing the common denominator gives forms of weight at most 35,
or 36 with the twist. A nonzero section of $36K$ has at most
1,080 zeros counted with multiplicity. The two runs take 1,081 and
1,121 coefficients and use different seeds for the auxiliary
sections. This test assumes the canonical model and the marked
divisors specialize as required.

## Finding a new prime

The calculation above tests one prime at a time. We used it at
**415368206653591** only after the following reconstruction predicted
that prime for C. Neither the reconstruction nor the choice of sample
primes used its rank. The [two direct tests](../results/height/cover/large.txt)
used different seeds and series lengths. Both give rank 88 for C,
89 for A, and 119 for both controls.

### The three common spaces

Let $T_D=D'+4D_0+B$. View the three coefficients $b,2a,\psi$ in
the trace-free equation as sections with effective zero divisors

$$
 F_w=\mathrm{div}(b)+3D_0+B,\qquad
 F_u=\mathrm{div}(a)+2D_0+B,\qquad
 F_h=I.
$$

Their degrees are 69, 49 and 60. Thus the three images in
$H^0(T_D)$ are the spaces of sections vanishing on each of these
divisors. We need coordinates common to A and C and to all primes.

At each sample prime take a nonzero section $c_D$ of $4K-T_D$.
This space has degree 16 and the computed dimension is one. Write
$J_D$ for its zero divisor. Multiplication by $c_D$ identifies the
three images with

$$
 V_{D,i}=H^0(4K-J_D-F_i)\subset V_i=H^0(4K-F_i).
$$

The three $V_i$ have dimensions 36, 56 and 45. For every sample,
$V_{A,i}+V_{C,i}$ reaches that dimension, so we can recover $V_i$
from the two computations. This considerably reduces the size of
the second reconstruction.

The [projection](cover_project.m) uses the odd-prime model and the
multiplication matrices of [script 37](../37_integral_ring.m). It
checks all products with each of the 16 coordinates through degree
four. To find $c_D$ it imposes

$$
 5Z+(10+3m)P+(1+3m)B
$$

on sections of $(4+m)K$. We impose $5Z$ using the fifth power of
a nonconstant function with poles bounded by $Z$. In particular,
the computed dimension after imposing the conditions at $B$ and $Z$
is $11+3m$. The jets at $P$ cut this down to a line. All three
quotients giving $V_{D,i}$ are checked after clearing denominators.

### Integer reconstruction and checks

The [index driver](cover_index.py) takes the 324 largest primes below
$2^{24}$. None of them divides the new candidate index ratios.
The original run used 676 coefficients and the saved degree-nine
square root. The replay takes 1,081 coefficients and recovers the
square root from its series. Both give the same digest of all
echelon matrices. Only the digest and the resulting indices are
needed in the repository.

The [integer calculation](cover_lift.m) uses 28, 28 and 40 primes
respectively to recover the common spaces. It then uses the first
256 primes to recover the two subspaces inside each common space.
The remaining 68 primes test all the choices. For each reconstruction,
the input matrices have the same initial pivot columns. Combine their
echelon matrices by the Chinese remainder theorem, with modulus $M$.
Complete the rows to a square matrix by adding $M$ times the standard
vectors on the nonpivot columns. This is a basis of the integer
vectors satisfying all the modular row conditions.

Use Magma's LLL and take the initial rows of the required dimension.
Check the rank and equality of row spaces modulo **every** sample
prime. The rows form a primitive lattice in the containing integer
coordinates. Indeed they are part of a basis of a sublattice of
index a power of $M$, and still have full rank at each prime of $M$.
The same argument applies inside each primitive common space.
This produces specific integer matrices with verified reductions.
There is no height bound proving uniqueness over the rationals.

Stack the three reconstructed integer bases for each of A, C and the
common spaces. Take the gcd of maximal minors by Hermite normal form.
Call the three indices $d_A,d_C,d_0$. The first two matrices have
89 rows and 105 columns. The common matrix has 137 rows and 105
columns. The [stored integers](../results/height/cover/indices.json)
are in hexadecimal. The common index has 24,716 bits. We obtain
the exact equalities for these reconstructed matrices

$$
\begin{aligned}
d_A/d_0&=2^{38}3^{18}\cdot2459\cdot14423\cdot5620469,\\
d_C/d_0&=2^{62}3^{16}\cdot7\cdot415368206653591.
\end{aligned}
$$

The common index absorbs the defect at 29, among many others.
Dividing by it tests for effects particular to the base point.
We have no general proof that this quotient gives the theta
intersection multiplicities, or that no primes are missed.
The new prime, the three known primes of A, and 7 all pass direct
rank checks. Those checks use neither the common index nor the
coordinates in $4K$.

### Implication for the mixed sum

Combine the base and cover factors above 3, counting 7 once for
each occurrence. This gives the working products

$$
\begin{aligned}
 q_A&=7\cdot701\cdot1783867\cdot2459\cdot14423\cdot5620469,\\
 q_C&=7^2\cdot29\cdot3023\cdot3821\cdot415368206653591.
\end{aligned}
$$

If each occurrence contributes one order along theta, the individual
AA, AC and CC scales away from 2 and 3 should be $q_A^4$,
$(q_Aq_C)^2$ and $q_C^4$. The first agrees with D188. The predicted
AC scale is about **15.27 times** the AA scale, despite the smaller
product for C on the base alone. This is a warning against relying
on the base-curve comparison when choosing points for Y.

The prediction depends on multiplicities, especially at 7. It makes
no allowance for cancellation, the behavior at 2 or 3 or the
archimedean size. Even these proposed scales can be checked against
the [separation criterion](mixed673.md#which-combinations-separate-the-lines).
They reduce to 546, 483 and 39 respectively. The difference of the
first two scaled sums gives $569\cdot546-309\cdot483=580\bmod 673$.
A final choice of scales would require rechecking this condition.

## Replay on Châtelet

From `dembele/pivot` the [short check](cover_summary.py) uses
Python 3 and the stored transcripts. It verifies the ratios,
the primality of the new factor, the table of rank defects and
the comparison of scales.

```sh
out=results/height/cover
sha256sum -c "$out/inputs.sha256"
python3 -B height/cover_summary.py
```

To repeat the direct rank tests with Magma V2.30-1 run

```sh
out=results/height/cover
log=$(mktemp)
python3 -B height/cover_screen.py --jobs 8 > "$log"
cmp "$log" "$out/ranks.txt"
python3 -B height/cover_screen.py 415368206653591 > "$log"
cmp "$log" "$out/large.txt"
```

The [rank test](cover_screen.py) uses a temporary directory. To test a
particular prime, append it to the command. A failure of a model,
dimension or unit check leaves the test inconclusive there.
The two lists in `g.m` are `st_exps2` and `cc_G` from the archived
D178 files `state_in.m` and `cc_in.m`.

For the index calculation, build the degree-four ring once with
the same Magma version. The following commands start in
`dembele/pivot`. The dummy cubic is unused through degree four.

```sh
src=$PWD
work=$(mktemp -d)
cp results/C_model_good_at_odd_primes.m "$work/exact_lists.m"
echo 'cx_A:=[]; cx_P:=[]; cx_exps4:=[]; cx_exps7:=[]; cx_j:=0;' > "$work/cx_in.m"
(cd "$work" && DMAX=4 OUT=ring4.m magma -b "$src/37_integral_ring.m" > build.log)
python3 -B height/cover_index.py "$work/ring4.m" "$work/samples" --jobs 12
```

The driver verifies the ring file hash. A previous run of
[the degree-17 replay](replay_functions17.sh) leaves a compatible
`probe_model/ring4.m`. The sample files use about 40 MiB and are
reusable across restarts. The final comparison checks the digest
of all 324 samples and all three integers.
