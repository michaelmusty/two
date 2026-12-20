# Higher-precision pilot and local trace matrices (D189)

15 December 2026. Follow-up to [the D188 candidate](grouping-d188.md).
This pilot measures the cost of lifting individual normalized values.
It also tests the matrix calculation on the full set of 3,855 older
values. The higher-precision tests sample two orbits. Recovering new
global moments requires a complete set at the chosen precision.

## Inputs and resilience

[The launcher](../pivot/theta/pilot189.py) verifies the SHA-256 digest
of the original script 55, then adds seven timestamp writes. It
stages a separate directory on Chatelet. The [worker](../pivot/theta/probe189.py)
runs each test in a new process with model inputs in the existing
directory for 852 digits. Each process reads the model, constructs the
untwisted spaces and evaluates exactly one normalized value. Timings
below therefore separate setup and per-point costs. Production can
share the setup among several records.

The [input manifest](../pivot/results/theta_d189/inputs.json) covers
the Magma code, worker, expected reductions, libraries, model and two
torsion input files. In particular the archived 852-digit model has
SHA-256
`d10dffb9f25636fd4f32fd4cc8bd71339cf48f5b013d6331c713dd46f020f6b3`.
[model189.py](../pivot/theta/model189.py) compared both copies of
the model with the D187 input at precision 213. All $69\cdot678$
entries of the evaluation matrix, $29\cdot116$ fibre entries and
$29\cdot45$ Laurent entries agree modulo $673^{213}$. The other
arrays and their shapes agree exactly. See [the comparison](../pivot/results/theta_d189/reduction.json).

The [additional backup](../pivot/results/theta_d189/backup.sha256)
occupies about 50 MiB on the Mac and is excluded from Git. A test of
[backup189.py](../pivot/theta/backup189.py) rebuilt both pilot packages
in a clean directory, reused the [D187 backup](../pivot/results/theta_d187/backup.sha256)
for the common inputs, verified the 16 torsion files, compared the two
model precisions again and checked all launch manifests.

## Choice of precision and controls

The cubic basis below uses matrix entries of degree up to seven.
At 405 bits per degree the precision estimate for two integral
coordinates is $2\cdot7\cdot405/\log_2 673\simeq604$ digits before
validation. Start with 672 digits to allow margin. Use 852 digits on
the same control to get a separate full-precision cost measurement
and a reduction check across different pencils. [D190](quadratic-d190.md)
adds a 512-digit check after reducing the degree of the required moments.

For the 672-digit pilots, use Newton blocks of 64 digits. For 852,
use 128 as in D170. The control in file 0, record 1 has label $(1,0)$.
The other point, file 15 record 15, has label $(0,244)$. The first two
pilots use the default twisted pencil. For the 852-digit control the
search starts with $(A+B,B+2A)$. The D187 control changed the pencil
as well. Retain all 17 power-basis coefficients, with a full check
modulo $673^{213}$ against [the D187 archive](../pivot/results/theta_d187/values.jsonl.gz).

## Results on Chatelet

All four runs closed successfully on 15 December 2026. The last
completed at 22:40:07 UTC. The table gives CPU seconds for each
stage and for the point after setup, elapsed seconds for the whole
process and peak resident memory. Each linked file contains the
original value, launch data, timings and verification digest.

| Digits and label | Setup | Newton | Kernel and coordinates | Projection and determinants | Point | Elapsed | Peak GiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [512, (1,0)](../pivot/results/theta_d190/a512.json) | 89.38 | 135.56 | 497.41 | 366.17 | 999.14 | 1,088.78 | 3.52 |
| [672, (1,0)](../pivot/results/theta_d189/a672.json) | 397.57 | 279.43 | 870.40 | 618.66 | 1,768.49 | 2,166.70 | 4.47 |
| [672, (0,244)](../pivot/results/theta_d189/b672.json) | 396.70 | 278.81 | 866.97 | 619.34 | 1,765.12 | 2,162.38 | 4.43 |
| [852, (1,0)](../pivot/results/theta_d189/a852.json) | 605.40 | 400.77 | 1,292.62 | 864.63 | 2,558.02 | 3,163.83 | 5.59 |

All 68 coordinates match D187 at 213 digits. The 852-digit lift
used the changed pencil and agreed with the 672-digit lift of the
same point in all 17 coordinates modulo $673^{672}$. Both reduced
to the [modified 512-digit calculation](quadratic-d190.md) in every
coordinate. The 180 highest digits of the 852-digit value have only
the internal checks. The second point has a direct comparison only
through 213 digits. The two 672-digit measurements differ by less
than 0.2% after setup. These timings do not measure sustained
throughput or the heights of global moments.

## Local reconstruction from the matrices

Use the [D186 columns](weil-y-d186.md) for the slopes 132 and 203.
Over the residue field the first 257 pivots give 1, the line sum $a$,
20 quadratic functions and 235 cubics. These pivots remain a basis
at every precision. Choose the same 17 representative lines as in
D188. For each line let $w_j$ be its 255 evaluations and $h_g(j)$ the
sum over shifts in the doubling orbit $g$. The desired quadratic and
cubic columns are sums of $w_jh_g(j)$ and $w_jh_g(j)h_{g'}(j)$.
To compute the latter only eight first factors $g$ are needed for
these pivots. Evaluate degree-16 representatives at the 49 integers
from $-24$ to 24, multiply and interpolate. The differences of the
nodes are units. Reduce the Lagrange basis modulo $x^{17}+x+131$.
The triple products have degree at most 48, so the calculation is exact.

[trace_basis189.py](../pivot/theta/trace_basis189.py) stores one row
for each fixed line and 17 power-basis rows for each free orbit.
Write $E$ for this $257\times257$ matrix. In the block corresponding
to $a$ on a free orbit use
$$
 T_{rs}=\operatorname{Tr}(x^{r+s}),\qquad
 T(a)_{rs}=\operatorname{Tr}(a x^{r+s}),\qquad 0\le r,s<17.
$$
A fixed line gives the one-dimensional blocks $1,a$. Thus $B=E^t T E$
and $C=E^t T(a) E$ are precisely the sums of products over all 257
lines. The calculation checks symmetry, rank, $C_{0j}=B_{1j}$,
the three line power sums and the 20 quadratic traces from D188.

Recover the polynomial from $B,C$ alone. Over $\mathbf Z/673^n$ lift
the inverse of $B$ by precision doubling. With $F=B^{-1}C$, verify
$BF=C$. Build $K$ with columns $e_0,Fe_0,\ldots,F^{256}e_0$.
Here $e_0$ represents the constant 1. Since the line sums separate
modulo 673, the power basis has invertible evaluation matrix there.
The check of invertibility of $K$ is also a direct test. Solve
$Kc=-F^{257}e_0$ and check the equation. This gives the coefficients
in ascending order with the leading 1 omitted. No extension-field
matrix inverse and no characteristic polynomial over the rationals
are needed in this **local** calculation.

All 258 coefficients agree with the [independent product of norm
factors](../pivot/results/theta_d188/local257.json), both at
[2 digits](../pivot/results/theta_d189/matrices_2.json) and
[213 digits](../pivot/results/theta_d189/matrices_213.json).
The latter computation used about 58 seconds to form the matrices,
80 seconds through the comparison and 663 MiB peak resident memory
on the Mac. The saved digests cover each upper triangle in row order,
little-endian residues with fixed width $\lceil\log_{256}(673^n)\rceil$,
and a compact JSON coefficient list. These are modular identities.
A global reconstruction still needs the entries over the proposed
coefficient field and an exact determinant or equivalent computation.
