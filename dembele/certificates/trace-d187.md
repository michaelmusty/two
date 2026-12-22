# First trace of the normalized Weil values on Y (D187)

This experiment continues [the D186 genus-64 test](weil-y-d186.md).
For the same rational base class $D$ take

```math
S_k=\sum_{T\in V_b\setminus\{0\}}U_T(D)^k,\qquad
L_k=\sum_{\ell}\left(\sum_{T\in\ell\setminus\{0\}}U_T(D)\right)^k.
```

The line partition enters $L_2,L_3$. All partitions have the same $L_1=S_1$.
The first question is whether the 213-digit computation makes $S_1$ recognizable over a small number field. The second is whether the line power sums single out a partition. Each is a numerical test. The assumed Hecke action and the Galois identification still require independent justification.

## Result on 15 December 2026

The Chatelet controller reached `DONE|D187` at about 20:42 UTC. All
[243 batches](../pivot/results/theta_d187/batches.json) succeeded,
including two pilot batches. The run took about 26 h 57 min from the
production launch to completion. Including the pilots, the workers
used 522.10 CPU-hours, with a mean of 482.19 CPU seconds per value
after setup and a largest peak RSS of 2,033,520 KiB. The
[audit history](../pivot/results/theta_d187/checkpoints.csv) ends with
3,855 distinct records in closed batches and zero failed attempts.

The [timing comparison](../../writeup/timings.md) includes the
pilot batches in the elapsed time and uses Magma's internal CPU
clock for both precisions. On that basis D187 took 27 h 06 min
40 s and used 522.09 CPU-hours.

The [complete local archive](../pivot/results/theta_d187/values.jsonl.gz)
has SHA-256 `597c6e92a63b67b5d571659868601fbab5f621f8372b1f20f13ebd5cc1513ca8`.
The [offline check](../pivot/theta/verify187.py) passed after the client
restart. It checked the release, archive and input hashes, every label
and residue, the pilot comparisons, [point sums](../pivot/results/theta_d187/points.json)
and [all 136 pairs of line moments](../pivot/results/theta_d187/moments.json)
at full precision. Sage reproduced the recognition files locally.

Twelve of the 60 [first-trace trials](../pivot/results/theta_d187/first_trace.json)
give the same candidate in $\mathbf Q(\sqrt 2)$ after transport to
$\sqrt 2\equiv283\pmod{673}$. Eight are quadratic trials and four use
the quartic subfield. The largest numerator coordinate has 395 bits.
The primitive rational denominator has 380 bits and equals

$$
d=2^{19}3^{24}(7\cdot701\cdot2459\cdot14423\cdot1783867\cdot5620469)^4.
$$

The [original higher-moment search](../pivot/results/theta_d187/recognition.json)
returned no matches. The [D188 follow-up](grouping-d188.md) allows
an extra factor in the denominator of $S_2$ before testing any partition.
The D187 release and its original outputs are preserved.

## What was computed

The 3,855 stored records are representatives of length-17 Frobenius orbits.
Every new value is retained as 17 integers in the power basis of

$$
(\mathbf Z/673^{213})[x]/(x^{17}+x+131).
$$

The trace of $\sum_{i=0}^{16}a_ix^i$ is $17a_0-16a_{16}$ by Newton sums.
Thus a sum over all 65,535 points needs just the 3,855 representatives.
The three $S_k$ reduce to 401, 626 and 554 respectively according to the
independent residue-field run in D186.

## Pilot and production run

Two batches of two records ran on Chatelet. The
[two-digit check](../pivot/results/theta_d187/test_2.txt) agrees with the
[213-digit pilots](../pivot/results/theta_d187/pilots.json) on both records
of file 0. Moving the pencil on the first record reproduced the D186
result at full precision. Each of the four outputs reduces to the stored
finite-field value. Times below are CPU seconds after setup.

| Masks | Newton | Kernel and coordinates | Projection and determinants | Total |
| --- | ---: | ---: | ---: | ---: |
| 1, 0 | 53.42 | 118.08 | 95.90 | 267.40 |
| 1, 1 | 53.42 | 112.41 | 94.18 | 260.01 |
| 0, 14 | 53.60 | 122.47 | 95.68 | 271.75 |
| 0, 244 | 53.32 | 113.01 | 94.39 | 260.72 |

The two setup times were 51.61 and 49.26 seconds. Peak resident sizes
were 1,999,084 and 1,997,708 KiB. The new mean of 264.97 seconds per
point is about 27% below D186's single 363-second measurement. Machine
load differed between experiments.

The controller launched at 17:45:08 UTC on 14 December 2026 with the
four validated records already accounted for. It schedules the remaining
3,851 records as 241 batches, up to 20 workers at once, allowing room
for other jobs on the 24-core host. The pilot rate suggested about
287 further CPU-hours including setup. This estimate assumes the small
sample transfers to sustained parallel execution.

That assumption already looked optimistic under load. At 17:55 UTC
all 20 workers were active. The first production records took roughly
500 CPU seconds apiece, suggesting about 28 hours or more of elapsed
time with setup, scheduling and contention.

At 20:40 UTC on 14 December the first 20 production batches had
finished. The sum of their elapsed times divided by the 318 records
was 511.8 seconds per record per worker, including setup. Peak RSS
was 2,000,904 KiB. A live audit read 406 distinct records (322 in
completed batches and 84 additional values in active batches), all
consistent with the original labels and residues. These checks say
nothing yet about recognition of the full trace.

[Script 55](../pivot/theta/55_Y_batch.m) is assembled from the setup in
scripts 17 and 54 and the D187 routines by [build_batch.py](../pivot/theta/build_batch.py).
Compute the pivot rows and columns of the rank-66 relation matrix in the
residue field. Form just those 66 columns of the 132-row matrix at high
precision. The result must satisfy both relations and the coordinates of
$JS$ at all 348 evaluation points. A further saving comes from evaluating
each column multiplier once on the 33 interpolation points of the Witt
arithmetic in script 17. Subtract products before interpolating. Process
22 rows at a time to keep temporary memory down.

If the projection or evaluation minor fails over the residue field, try
$(A+lB,B+mA)$ with $l=1,\ldots,6$ and $m=l+1$. The determinant routine
can swap rows to find a unit, with a test that forces this branch. The
pilot deliberately changes the first pencil to $(A+B,B+2A)$ and compares
all 213 digits against D186. Its ordinary comparison for every record
uses both original masks and all 17 residue coordinates. The Newton solve
starts from the original torsion data. The old Laurent outputs alone
cannot give these normalized values.

## Checks on the moments

[trace187.py](../pivot/theta/trace187.py) expands each representative by
lifting the root $x^{673}\bmod 673$ of the defining polynomial, using the
result as a substitution. For every orbit the seventeenth iterate must
return the input and the coordinate sum must equal its trace. Every
nonzero binary mask must occur exactly once. For fast sums of 255 points,
the nonnegative coefficients below $673^{213}$ are packed in disjoint
integer blocks with at least eight guard bits each. Addition cannot carry
into the next block. Reduce the coordinates after unpacking.

For the pair of eigenvectors $u,v$, the two fixed lines are the axes and
the other representatives consist of the points
$\gamma^j u+\gamma^{16j+s}v$, $0\leq j\lt255$, $0\leq s\lt15$. Here $\gamma$
is the mask 156 of script 12 in the auxiliary degree-eight binary field.
On each of the fifteen free orbits take the trace of the appropriate
power of the line sum. Count each of the two fixed lines only once.
For every pair require $L_1=S_1$ at full precision and check $L_2,L_3$
modulo 673 against the [D186 table](../pivot/results/weil_y_lines_d186.json).

## Recognition protocol

Use [recognition187.py](../pivot/theta/recognition187.py) with 180 training
digits and 33 held out. A second search uses 197 training digits and 16
held out. The searches share data, so agreement between them is not
independent evidence. Test degrees 1, 2, 4 and 8 in the real cyclotomic
tower of conductor 32. In degrees 2, 4 and 8 the integral generators used
are roots of $x^2-2$ and its second and third compositional iterates.
The first trace is tested at every 673-adic embedding of each field.

For training modulus $M$, generator $b$ and observed residue $s$, use
LLL on the lattice of $(a_0,\ldots,a_{d-1},c)$ satisfying

$$
\sum_i a_i b^i\equiv cs\pmod M.
$$

Try arbitrary $c$ and, separately, $c$ divisible by the D186 control
denominator $(7\cdot701\cdot1783867)^4$. This latter restriction is a
heuristic suggested by the pullback in $D$. Primitive reduction and
checking against all 213 digits apply to both. The unweighted random
scale at 180 digits is about 846, 564, 338 and 188 bits per coefficient,
respectively, from $\log_2(M)/(d+1)$.

For a first-trace denominator $c$, try $c^k$ as the common scale for
degree $k$. Use exact Gram–Schmidt and nearest-plane reduction to look
for small integral coordinates, then check all extra digits. Also test
direct rational reconstruction when no scaled match has been found.
For these higher moments use one embedding per degree because the other
roots are conjugates. Coordinate lengths can depend on the embedding.
Cancellation in the trace, growth at 2 and at archimedean places, and
the limitations of lattice reduction can all affect this search. A
failed search would not rule out membership in a field.

## Reproduction

See [the run instructions](../pivot/theta/README.md) for the input hashes,
controller, checks and local replay. The production directory is separate
from the archived model and the D186 logs. The controller excludes the
pilot records from the remaining work. On interruption it checks each
complete line before reusing it, discards incomplete lines from the
coverage count and splits any missing ranges for a retry. It checks
the full label set and refuses to assemble contradictory duplicates.
