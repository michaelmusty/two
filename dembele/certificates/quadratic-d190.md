# Quadratic functions from the Weil pairing (D190)

15 December 2026. **The maximum degree of the required moments drops
from seven to five.** The new columns give rank 257 modulo 673 for
the [D188 partition](grouping-d188.md). They use only the original
normalized values, the measured Weil pairing and the proposed scalar
action. The two methods will therefore share the same expensive
torsion lifts. The assumption that the Galois action respects this
structure remains unproved.

## Use pairs outside the line

Let $k$ be the binary field of 256 elements and $V=k^2$ with the
candidate scalar action. Write $\beta(x,y)$ for the binary exponent
of the Weil pairing. Let $u_y$ be the normalized Weil value of a
nonzero vector $y$, and $a_L=\sum_{y\in L,\ y\ne0}u_y$. For $a\ne0$,
$b\in k$ define

```math
 H_{a,b}(L)=
 \sum_{\substack{y\notin L\\ z+a y\in L}}
       (-1)^{\beta(b z,y)} u_y u_z.
```

Here $z$ is automatically nonzero and outside $L$. There are 256
choices for $z$ given $y$. These include $z=ay$. Use $\gamma$ of
mask 156 and form

$$
h_b(L)=\sum_{j=0}^7 H_{\gamma^{2^j},b^{2^j}}(L).
$$

When both points lie on $L$, doubling and inversion leave only 20
distinct quadratic correlations. The new sums provide enough columns
to complete $1,a_L$ to a basis using just quadratics.

Assume a Galois element permutes $V$ semilinearly over $k$ and
preserves $\beta$. Its field automorphism is a power of squaring.
The incidence condition, the scalar $b$ in the sign and the factor
$a$ all transform by that same automorphism. Equivariance of the
normalized values and summation over the eight powers give
$\sigma h_b(L)=h_b(\sigma L)$. This argument needs no choice of a
Galois-stable generator of a particular line. The field over which
the sum of the products is expected to descend is $\mathbf Q(\sqrt2)$,
as in D188.

## Coordinates and fast sums

Use the script-12 field of masks to present $k$. The map back to
the original labels is

$$
(x,y)\longmapsto x(1,132)+y^{16}(1,203).
$$

All arithmetic in this formula is in the binary field. In the
new coordinates the proposed scalar multiplication acts in the
ordinary way on both entries. Frobenius acts by $(t,t^{-1})$.
[quadratic190.py](../pivot/theta/quadratic190.py) constructs
$\ell(c)=\beta((1,0),(0,c))$ and verifies on every pair of vectors
of the 16-element binary basis that

$$
\beta((x,y),(z,w))=\ell(xw+yz).
$$

It checks that $c\mapsto\chi_c$, with
$\chi_c(r)=(-1)^{\ell(cr)}$, enumerates all 256 additive characters.

Choose $e$ on $L$ and $f$ with $\det(e,f)=1$. For nonzero $s$,
write $y=(r/s)e+sf$. The admissible $z$ have the form
$(v/(as))e+as f$. The sign is $\chi_{ab}(r)\chi_{b/a}(v)$.
Thus, with

$$
 W_L(s,c)=\sum_{r\in k}\chi_c(r)u_{(r/s)e+sf},
 \qquad
 H_{a,b}(L)=\sum_{s\ne0}W_L(s,ab)W_L(as,b/a),
$$

one Walsh transform of each of 255 rows supplies every needed
character at once. There is no division by 256 in this convention.
The grid of 65,280 points is checked to complement the D186 line.
[The tests](../pivot/theta/test_190.py) also enumerate signed pairs
directly on sparse inputs using the old scalar maps and the original
binary pairing, and check the exchange symmetry
$H_{a^{-1},b}=H_{a,b}$.

The [residue calculation](../pivot/results/theta_d190/rank.json)
gives **rank 257** with $1,a_L,h_0,\ldots,h_{254}$ in mask order.
The final column $h_{255}$ is spare. The matrix $B$ of sums of
pairwise products has degree at most four in the $u_y$, and the
matrix $C$ with the extra factor $a_L$ has degree at most five.
The trace pairing is nondegenerate, so $B$ is invertible modulo 673.

## A second calculation of every quadratic trace

For a scalar $b$, define

$$
 F_b=\sum_{y,z\ne0}(-1)^{\beta(bz,y)}u_yu_z,\quad
 C(a)=\sum_{y\ne0}u_yu_{ay},\quad
 L_2=\sum_L a_L^2.
$$

A pair of independent vectors contributes for exactly one line,
the span of $z+ay$. For dependent vectors $z=cy$ with $c\ne a$
that line contains $y$, so there is no contribution. For $z=ay$
all 256 lines other than $ky$ contribute. The sign for a dependent
pair is positive. It follows that

$$
\sum_L H_{a,b}(L)=F_b-L_2+256 C(a).
$$

The $C(a)$ in this expression are [D188 offsets](../pivot/results/theta_d188/offsets.json).
Compute $F_b$ without constructing lines. Extend the input array by
zero at the zero vector solely for this Fourier transform. On the
whole binary group of 65,536 vectors take

$$
\widehat u(x)=\sum_z(-1)^{\beta(z,x)}u_z.
$$

The identity for $\ell$ gives
$F_b=\sum_{y\ne0}u_y\widehat u(by)$. The computation in
[fourier190.py](../pivot/theta/fourier190.py) uses one coordinate at a
time and the trace of a product on the 3,855 Frobenius representatives.
The control $F_0=S_1^2$ passes. Adding the eight conjugate scalar
terms reproduces every quadratic trace modulo 673.

At 213 digits the 256 traces give **36 distinct values**. All 36
pass the [D188 bounded test](grouping-d188.md)
over $\mathbf Q(\sqrt 2)$ with the same scale $D^2$, where $D$ is 256
times the first-trace denominator. The [trace file](../pivot/results/theta_d190/traces.json)
stores the Fourier sums, the traces in mask order and the reconstructed
pairs. The largest primitive numerator coordinate has 805 bits.
At the common scale the largest has 808 bits. Primitive denominators
are $D^2/8$ for 34 values and $D^2/24$ for two. This measures the
quadratic traces only. The higher products may have extra denominators
and their sizes remain unknown.

## Matrix calculation and precision

[moments190.py](../pivot/theta/moments190.py) evaluates degree-16
polynomials at the 33 integers from $-16$ to 16. Each node requires
only one coordinate per point. Use the 17 Frobenius matrices followed
by evaluation at that node. Apply the line Walsh sums, interpolate
and reduce the degree-32 products. This gives representatives in the
same basis as D189. The code checks the residue of every entry, all
256 traces and the two fixed lines before forming $B,C$. It then
uses the [D189 recovery from the matrix pair](precision-d189.md).

The [two-digit run](../pivot/results/theta_d190/matrices_2.json) and
[213-digit run](../pivot/results/theta_d190/matrices_213.json) recover
all 258 coefficients of [the D188 polynomial](../pivot/results/theta_d188/local257.json)
from the new matrices. Both coefficient digests match D189, while the
matrix digests differ as expected for a change of basis. At 213 digits
the Mac used about 353 seconds for assembly and 374 seconds through
the polynomial check, with peak resident memory about 945 MiB. These
comparisons start with identical lifted values. They test the conversion
to a local polynomial and do not certify global recognition.

At 405 bits per degree, the previous estimate for seven factors
falls to $2\cdot5\cdot405/\log_2 673\simeq431$ training digits.
This assumes known scales and roughly linear growth of bit lengths.
The choice of 512 digits would allow, for example, 480 training
digits plus 32 for checking. No conclusion about the true heights
of the degree-three through degree-five entries follows from this
estimate.

The [entry inventory](../pivot/results/theta_d190/bounds.json) counts
the two upper triangles by total degree. Only the 260 entries of
degree at most two have been recognized. The counts include the
overlap between the first row of $C$ and the second row of $B$.

| Degree | Entries | Largest measured coordinate after scaling by $D^k$ |
| ---: | ---: | ---: |
| 0 | 1 | 9 bits |
| 1 | 2 | 403 bits |
| 2 | 257 | 808 bits |
| 3 | 511 | unknown |
| 4 | 32,895 | unknown |
| 5 | 32,640 | unknown |

For the [D188 ideal generator](grouping-d188.md) $a+b\sqrt 2$ at
training precision $n$, a coordinate bound $H$ is exhaustive if
$2H(|a|+2|b|)\lt673^n$. [bounds190.py](../pivot/theta/bounds190.py)
checks this inequality for $H=2^{2252}$ at 480 digits and
$H=2^{2328}$ at 496 digits. It tests the boundary and rejection of
changed held-out digits on constructed examples at precision 512.
For example, allowing 24 extra powers of two in the common scale
per factor gives a projected $5(405+24)=2145$ bits. This leaves a
margin of 107 bits in the first box. These exact arithmetic tests
give no guarantee that the intended moments fit either box or that
the chosen scale absorbs every denominator.

## The 512-digit pilot

[Script 56](../pivot/theta/56_Y_precision.m) and its
[builder](../pivot/theta/pilot190.py) test one control at 512 digits
using a 64-digit Newton block. The base-ring inverse doubles the
working precision at each step, with a final multiplication check.
In the linear phase, with $e$ correct digits, compute the residual
modulo $673^{\min(e+64,512)}$. After division by $673^e$ the correction
uses at most 64 more digits. A zero residual at intermediate precision
advances the exponent. The full-precision residual check is retained,
as are the kernel and coordinate checks at all 348 points. These edits
affect copies in a separate directory. The [input hashes](../pivot/results/theta_d190/inputs.json)
include the two modified library files.

The [512-digit result](../pivot/results/theta_d190/a512.json) for
$(1,0)$ passed the full comparison with the 213-digit archive and
both the 672- and 852-digit lifts. Setup took 89.38 CPU seconds. The
Newton lift took 135.56 seconds, kernel and coordinate checks
497.41 seconds and projection and determinants 366.17 seconds.
The total after setup was **999.14 CPU seconds**. Wall time including
startup was 1,088.78 seconds and peak RSS was 3,687,728 KiB.
The 672-digit lift of the same point took 1,768.49 CPU seconds after
setup. Both the precision and the implementation changed, so these
measurements cannot isolate the saving from either change.

## Cost of the remaining lifts

At 512 digits reuse both distinct labels from [the pilots](precision-d189.md).
The 672-digit record for $(0,244)$ provides the second value by
reduction. The 16 input files leave 3,853 records in 241 batches of
up to 16. With one setup per batch the measured rate gives
$(3853\cdot999.14+241\cdot89.38)/3600\simeq1075.34$ CPU-hours.
This projects a single 512-digit timing. Contention, memory growth
over a batch and retries are unmeasured at this precision.

[The cost calculation](../pivot/theta/cost190.py) includes a second
scenario based on the D187 ratio of mean CPU seconds per point
during the full campaign to the mean of the four early pilots,
$482.19/264.97\simeq1.82$. D187 used up to 20 workers. Applying
that ratio to the whole estimate illustrates the effect of a slowdown.
These scenarios are estimates for the lifts alone, with continuous
worker utilization. The [calculation output](../pivot/results/theta_d190/cost.json)
also records the inputs and the two reusable labels.

| Workers | Sum of single-run peaks | Days at pilot rate | Days with D187 slowdown |
| ---: | ---: | ---: | ---: |
| 8 | 28.14 GiB | 5.60 | 10.19 |
| 10 | 35.17 GiB | 4.48 | 8.15 |
| 12 | 42.20 GiB | 3.73 | 6.79 |

About 49 GiB was available on Chatelet before these pilots. I would
start the next run with eight concurrent short batches, checking
every value against D187 and measuring memory and throughput before
choosing a sustained worker count. Preserve each completed point.
The high-precision model can be reused for further digits if the
512-digit reconstruction fails. Each new precision still requires
new point evaluations.
