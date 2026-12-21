# Shorter equations for the degree-514 root field

This is the parallel search on Chatelet, 20 December 2026. The
[original equation](../../certificates/field-d193.md) remains in the
paper. All measurements below are for the monic degree-514 polynomial
over $\mathbf Q$. A coefficient contributes its absolute value's bit
length, with zero contributing zero. The sum excludes formatting.

| Generator | Largest coefficient in bits | Total coefficient bits |
|---|---:|---:|
| Original $\theta$ | 205,394 | 53,010,829 |
| [Small translation](../results/height/simple.json) $\theta-s(7+31\pi)/4$ | 205,393 | 53,010,681 |
| [Unit and translation](../results/height/affine.json) with $k=308$ | 204,753 | 78,680,501 |
| [Minimum affine $T_2$](../results/height/t2.json) | 205,490 | 53,064,222 |

The [affine bound](affine.md) shows that every integral primitive
$a\theta+b$ with $a,b\in\mathbf Q(\sqrt2)$ needs at least **204,748
bits** for its largest coefficient. A substantial improvement needs
a generator outside that family. The unit change is within five bits
of the bound and makes the entire equation larger. The small
translation saves 148 bits in total. Neither merits changing the draft.

[shifts.gp](shifts.gp) ranks a sample of translations on a quarter grid,
[affine.py](affine.py) explores powers of $\pi-1$ and shifts near the
real root at the expanded place, and [balanced.py](balanced.py)
centers the trace and explores shifts for total size. These are search
heuristics. For each reported change the exact computation recovers
the D193 digest, distinguishes the two relative factors modulo 31,
computes the new norm and reverses the substitution. See the
[small shift](../results/height/simple01.log),
[unit change](../results/height/affine_recheck.log),
[centering results](../results/height/balanced01.log) and
[byte-for-byte replay](../results/height/replay01.log).

## PARI and the wider search

The direct [relative trial](relative.gp) with PARI 2.17.4 on the
degree-257 equation [hit the 4 GB stack ceiling](../results/height/relative01.log).
No canonical equation for our field has been obtained here.
[PARI's polredabs](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html#polredabs)
minimizes $T_2$ among primitive integral generators and applies tie
breaks. [rnfpolredabs](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html#rnfpolredabs)
also has a relative version of the output, canonical for a fixed base presentation.
Flag 1 asks for a map in both calls.

Two detached searches use the other reduction session's
[staged lattice work](../reduce/README.md) as read-only input. Their
remote directory is `two_remote_magma/paper_reduce`. Check progress
from the repository root with

```sh
python3 -B remote_magma/cocalc.py exec 'cd two_remote_magma/paper_reduce && bash status.sh'
```

[run.sh](run.sh) takes a private snapshot once its file is stable.
It uses separate locks for the two searches' main work and their PARI
follow-ups. Rerun a stopped search with `bash run.sh dual` or
`bash run.sh primal` in `paper_reduce`. Each uses a new work directory.
Do not start a second copy while a search is alive.

* **Dual** takes H06's `dual_basis.bin`. The relative trace dual of
  the maximal order is the inverse different. By D193 the different
  exponent at the degree-256 completion is 2142 and $v_T(\pi)=256$.
  At the linear completion and the odd primes the exponent is zero.
  Thus $\pi^9\mathfrak D^{-1}_{M/K}\subseteq\mathcal O_M$.
  H06's columns have denominator four, so [dual.gp](dual.gp)
  scales their images by $\pm4\sqrt2$. The inverse transpose used by
  the shared geometry gives the Euclidean dual. We negate imaginary
  rows to obtain the trace dual. [orientation.gp](orientation.gp)
  [checks both signs](../results/height/orientation01.log) using
  the second row of the trace matrix, which represents $\theta/4$.
* **Primal** takes H07's `primal.bin` and uses the maximal order
  embeddings directly. In both searches a basis supplies proposed
  elements. The proof below is independent of the basis.

[rank.py](rank.py) screens single columns outside $K$ and pairwise
sums and differences, retaining promising directions by centered
$T_2$ and Mahler measure. It tries units $(1+\pi)^k$ for $-3\le k\le3$
and shifts near the means and real roots. A Fourier transform estimates
coefficient height for a shortlist, including all unmodified columns
outside $K$. The estimate is used only for ranking.

[recover.gp](recover.gp) combines linear factors by a product tree to
form $g=\prod(X-\alpha_i)$ and $\Psi=\sum_i\theta_i\prod_{j\ne i}(X-\alpha_j)$
over $K$. When the top candidate cannot be rounded reliably,
[lift.gp](lift.gp) uses the two reductions of $K$ at split primes,
the trace matrices and [H08 arithmetic](../reduce/x01_modp.gp)
to reconstruct its coefficients. It stops after three unchanged
additional primes or 128 successful primes. Stability alone cannot
certify a map.

## Exact acceptance test

[verify.py](verify.py) builds the integer norm of each proposal and
tries them in increasing order of maximum absolute coefficient.
[check.gp](check.gp) proves

$$
\sum_{i=0}^n f_i \Psi^i(g')^{n-i}=0\bmod g.
$$

Use the submultiplicative weight $w(a+b\pi)=|a|+2|b|$ and
$\|h\|_\rho=\sum_i w(h_i)\rho^i$. Double $\rho$ from 1 until
$\|g-X^n\|_\rho<\rho^n$. Monic reduction modulo $g$ cannot
increase this norm. The sum of $w(f_i)\|\Psi\|_\rho^i\|g'\|_\rho^{n-i}$
bounds each integer component of the remainder. The code uses bit lengths
to bound this sum by a power of two. At each accepted prime above
$2^{61}$ it checks both square roots of 2, including invertibility
of $g'$ modulo $g$. The prime product exceeds the bound. Both
components of every coefficient are therefore zero over the integers.

Consequently $T\mapsto\Psi/g'$ defines a unital map from the field
$K[T]/(f)$ into $K[X]/(g)$. Equal dimensions give an isomorphism.
The nonzero $\pi$ part of $g$ then gives irreducibility of its norm
over $\mathbf Q$. A successful search writes `verified-map.json`,
`verified-equation.json` and `outputs.sha256`. Replay the map inside
the work directory with a fresh output directory or a copy of the inputs.

[try_abs.gp](try_abs.gp) gets a 30-minute trial with one PARI thread,
a 4 GB stack limit and an 8 GiB address space limit. A successful
worker exit by itself says nothing about canonical reduction. Look
for `POLREDABS VERIFIED` in `try_abs.log` and `canonical.gp`, written
only after checking the returned root against the input equation.

## Replay on Chatelet

Run the following in `two_remote_magma/paper_reduce`. The files in
[results/height](../results/height/) include the root hints and compact
changes. The D191 [polynomial257.json](../results/theta_d191/polynomial257.json)
can also be used for `f` in the Sage commands. Keep assertions enabled.

```sh
set -e
f=../reduce_poly/fAB.gp
d=$(mktemp -d replay.XXXXXX)
sage -python -B bounds.py "$f"
sage -python -B balanced.py "$f" --using t2.json
for c in simple affine t2; do
    sage -python -B affine.py "$f" --using "$c.json" --out "$d/$c.json"
done
sage -python -B affine.py "$f" --quarters 7 31 --out "$d/quarters.json"
cmp "$d/quarters.json" simple.json
bash tests.sh
```

The [test suite](../results/height/suite01.log) runs a small field
through `polredabs`, rejects a corrupted map, tests
[both reconstruction modes](../results/height/testcrt01.log) and
[checks a known transformation](../results/height/calibration01.log)
on the actual D193 input at two primes. The [degree-514 test](../results/height/check514.log)
uses the synthetic field $z^{257}=1+\pi$ with $\theta=sz$.
Its 2,765-prime check exercises the full dimension on a different
polynomial. The production searches require their own exact checks.
