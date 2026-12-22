# The 512-digit run and exact reconstruction (D191)

## Result on 20 December 2026

The [saved polynomial](../pivot/results/theta_d191/polynomial257.json)
is monic and irreducible of degree 257 over $K=\mathbf Q(\sqrt2)$.
Its Galois group over $K$ is nonsolvable, as proved below from the
polynomial alone. Its identification with Dembélé's field remains open.

The [final state](../pivot/results/theta_d192/complete.json) shows
3,855 records at 07:43:46 UTC. The [batch manifest](../pivot/results/theta_d191/batches.json)
contains 241 batches with exit status zero and eight inherited batches
checked by their completion markers, full rows and hashes. The two
pilots complete the count. Restoring from the Mac reproduced the
uncompressed archive digest.

The [timing record](../../writeup/timings.md) covers both full runs.
The 512-digit workers ran for 102 h 56 min in parallel and used
1,486.40 CPU-hours on their Magma clocks, including the eight
batches that changed controllers. The [reconstruction timer](../pivot/results/timings/milestones.txt)
reported 1,798.7 seconds through the irreducibility check.

[Both cubes](../pivot/results/theta_d191/cubes.json) and
[all 66,306 entries](../pivot/results/theta_d191/recognition.json)
passed the 480, 496 and 512 digit checks. The common scale was $S=4D$.
The determinant calculation used 8,937 split primes, with a 518,347-bit
modulus and a 518,333-bit coefficient bound. All 258 coefficients
agree with the [direct product](../pivot/results/theta_d191/local257.json)
modulo $673^{512}$ and the [earlier product](../pivot/results/theta_d188/local257.json)
modulo $673^{213}$. This agreement supports the recognition step.
It does not prove that the recovered entries equal the geometric
quantities in characteristic zero.

## Launch

15 December 2026, New York. The [launch log](../pivot/results/theta_d191/launch.json)
records the start of the 512-digit calculation on Chatelet at 00:47 UTC
on 16 December. The [controller](../pivot/theta/campaign191.py) uses
the [D190 quadratic basis](quadratic-d190.md) precision target. See
[the run instructions](../pivot/theta/README.md#d191) for reproduction
and recovery.

## What the run counts

A record consists of 17 coefficients of one normalized Weil value
in the unramified degree-17 algebra. The 3,855 records account for
all 65,535 nonzero points. The [two initial records](../pivot/results/theta_d191/seeds.json)
come from a512 at label (1,0) and b672 at (0,244), with the second
reduced modulo $673^{512}$. The higher precision runs on (1,0) check
the first value. They contribute no additional labels.

Each new batch runs the byte-identical D190 Magma script in the
852-digit model directory with precision 512 and Newton block size 64.
The [input manifest](../pivot/results/theta_d191/inputs.json) binds
all 16 torsion files, the Magma code and model, the D187 archive, the
two pilots and the Python sources used on Chatelet. Each complete
Magma output line must have the right index, masks, coordinate range
and reduction through all 213 digits in D187. A closed batch also
needs a successful exit and the Magma completion marker. On restart
the controller checks closed-file hashes and reads the complete
lines of interrupted runs. Any conflicting duplicate stops the run.

Eight batches of four new points each use files 0 through 7. All 32
records must pass before the remaining 3,821 are scheduled in batches
of up to 16. New starts are staggered by at least eight seconds. For
admission, budget at least 4 GiB per worker including potential growth
of live processes, plus 6 GiB of free memory. Increase the budget if
the observed peak plus 0.25 GiB is larger. Reduce the concurrency cap
to four if the first phase peaks above 5 GiB per worker or available
memory falls below 4 GiB in that phase. These are scheduling estimates,
not hard process memory limits.

## Off-host recovery

At 01:12 UTC on 16 December, the first new point from each worker
and both pilot values were [mirrored on the Mac](../pivot/results/theta_d191/mirror-001.json).
The first eight lifts averaged 1,156.33 CPU seconds after setup.
Batch completion times and peak memory across four lifts were still
pending. A [clean restore](../pivot/results/theta_d191/storage-001.json)
with the remote calls disabled rebuilt the 852-digit model, all 16
torsion files, the D187 reference archive, the D191 release and the
ten available records. The controller's restart plan excluded all
ten. The restored tree used 219 MiB.

The eight new lines occupied 197,596 bytes. At that rate, 3,853
lines take about 91 MiB. A sample of all ten records in the final
format projects to a 44 MiB compressed archive. The fixed-width
512-digit matrix pair uses 39,916,212 bytes. The working estimate
of 1,500 MiB includes scratch space, polynomial output and a second
full restore. The Mac reported 60.27 GiB available. The estimate
assumes one incremental mirror and excludes unrelated disk use.

## Two paths from the full archive

The [direct calculation](../pivot/theta/archive191.py) orders the
records by their original masks and checks both pilot values, the old
coordinates and the archive hashes. It computes the first three
point moments and forms the norm factors for the lines of slopes
132 and 203 as in [D188](grouping-d188.md). The first three line
moments follow from Newton identities. Each line representative,
each moment and all 258 coefficients must reduce to the D187 or D188
result at 213 digits.

Independently, [the matrix calculation](../pivot/theta/matrix191.py)
uses the D190 Walsh transforms. It checks rank, the two old matrix
digests after reduction, and the three line moments. The cyclic-vector
calculation with $B^{-1}C$ must reproduce the direct polynomial at
the full working precision. Each matrix is symmetric. The cache
stores its upper triangle in row order with fixed-width little-endian
residues, first $B$ then $C$.

The [213-digit replay](../pivot/results/theta_d191/replay213.json)
passed both paths. With 180 training digits and a repeat at 197 it
recovers exactly the 260 entries of degrees zero through two. Neither
cubic sum passes there. The remaining 66,046 entries are the reason
for this run.

## Recognition and scaling

Use the embedding of $\sqrt2$ congruent to 283 modulo 673 and the
scale $D$ derived in D188. For each degree-$`k`$ entry $v$, seek
$x,y\in\mathbf Z$ with $D^k v=x+y\sqrt2$ locally. For $k\ge3$ also
try $(2^{24}D)^k$ when the first attempt fails. Cancel redundant
factors of two in the second test. The [recognition code](../pivot/theta/recognize191.py)
uses the D190 uniqueness box, first with 480 digits (2,252 bits per
coordinate), then with 496 (2,328 bits). Both must return the same
pair and agree through digit 512. The checks overlap. Only the first
fit reserves 32 digits. Denominators and heights could exceed this
search.

If every entry passes, let $e$ be the least common per-factor dyadic
exponent that clears the recovered extra denominators, and put
$S=2^eD$. Column degrees are $d_i=0,1,2,\ldots,2$. For
$A=\mathrm{diag}(S^{d_i})$ the recovered pair is
$B'=ABA$, $C'=SACA$. Then

$$
 H(X)=\det(XB'-C'),\qquad
 P(X)=\frac{H(SX)}{S^{257}\det B'}.
$$

A miss saves counts and example indices by degree and blocks extraction.

## Computing the determinant exactly

For $u=a+b\sqrt2$ put $w(u)=|a|+2|b|$. This is subadditive and
submultiplicative by expansion. Every coordinate of every coefficient
of $H$ is bounded in absolute value by

$$
M=\prod_i\sum_j \left(w(B'_{ij})+w(C'_{ij})\right).
$$

Indeed expanding the product of row sums includes all terms of the
determinant expansion with positive weights.

For each split prime $q\gt2^{58}$, evaluate both roots $r,-r$ of 2
modulo $q$. Skip a prime when either specialized $B'$ is singular.
The [FLINT worker](../pivot/theta/pencil191.c) computes
$\det(B')\mathrm{charpoly}((B')^{-1}C')$ at each root and
recovers the two coordinates by a sum and difference. Substitution
at both roots checks the conversion. [The Python driver](../pivot/theta/pencil191.py)
combines distinct proved primes until their product exceeds $2M$.
Centering then gives the exact coefficients for the reconstructed
matrices. It also compares direct determinants at three integers
in both embeddings at 673 and 1009. Division by the leading term
and rescaling give the monic polynomial in the original line sums.
The output uses signed hexadecimal integers to accommodate large
coefficients.

The [two controls](../pivot/results/theta_d191/controls.json) use the
real D186 Harbater matrices and a constructed degree-257 example. In
the latter $E=I+J$ with $J$ the all-ones matrix, $B=E^tE$ and
$C=E^t\mathrm{diag}(3u_i)E$. The $u_i$ are explicit elements
of $\mathbf Z[\sqrt2]$. After undoing the factor 3 all 258 coefficients
agree with direct multiplication in the quadratic field. Neither
control supplies a high-precision moment of the project curve.

## Nonsolvability of the saved polynomial

The [reduction check](../pivot/theta/verify191.py) finds that the
D188 polynomial modulo 673 divides $X^{673^{17}}-X$ and has exactly
two roots in the prime field. It is squarefree with two linear and
15 degree-17 factors. For an exact monic candidate, the verifier
also checks its coefficients at 512 digits and tests a proposed
irreducible reduction at a split prime. For the latter it checks
divisibility by $X^{q^{257}}-X$ and absence of linear factors.
Primality of 257 makes this sufficient.

The [two reductions](../pivot/results/theta_d191/reductions.json)
are squarefree. At $(31,\sqrt2-23)$ there is one factor of degree
257. This proves irreducibility over $K$ since the polynomial is
monic and every coefficient is integral at this prime. At
$(673,\sqrt2-283)$ the degrees are $1,1$ and fifteen copies of 17.
Thus the Galois group over $K$ is transitive of prime degree, and
Frobenius at the chosen prime above 673 has order 17.

A solvable transitive group
of degree 257 would have a minimal nontrivial normal subgroup that
is abelian. Its orbits have equal size, so faithfulness and primality
force transitivity. An abelian transitive subgroup acts regularly,
hence is cyclic of order 257. Its normalizer consists of affine
permutations and has order $257\cdot256$, prime to 17. This gives
a contradiction. The full group, ramification away from these
primes and the link to the torsion field still require verification.

The following independent check factors the saved coefficients with
PARI. Run it from `dembele/pivot/theta` using only the polynomial file
and SageMath. The triples give $(a+b\sqrt2)/d$ in ascending degree.

```sh
sage -python -B - <<'PY'
import json
from pathlib import Path
from sage.all import pari

path = Path("../results/theta_d191/polynomial257.json")
rows = json.loads(path.read_bytes())["coefficients"]
coeff = [tuple(int(x, 16) for x in row) for row in rows]
assert len(coeff) == 258 and coeff[-1] == (1, 0, 1)
for p, r, expected in [(31, 23, [257]), (673, 283, [1, 1] + [17]*15)]:
    assert r*r % p == 2
    values = [(a+b*r)*pow(d, -1, p) % p for a, b, d in coeff]
    factors = pari.Polrev(values).factormod(p)
    degrees = sorted(int(f.poldegree()) for f in factors[0])
    assert degrees == expected and set(map(int, factors[1])) == {1}
    print(p, r, degrees)
PY
```
