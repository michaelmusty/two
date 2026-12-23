# Three functions on the 257 lines at 673

The [calculation at 3](local.md) tests the possible denominators
of these functions and applies the separation criterion below.

21 December 2026. The mixed product AC [defined on Y](functions17.md#a-mixed-evaluation-on-the-genus-64-curve)
separates **all 257 lines** for the [D188 slopes](../../certificates/grouping-d188.md)
132 and 203. So does CC. The test works over the residue field at
$\sqrt 2=283\bmod 673$. The [cubic-cover test](cover.md) gives
candidate denominator factors. The later [112-digit comparison](mixed112.md#completed-comparison)
gives exact denominators and bounds on the lengths of the recovered
elements. Their global geometric identification remains open.

## Which combinations separate the lines?

A and C are the two base points $K_C+2P-Z$ and $2K_C-Z-3B_3-P$ on
the [genus-16 curve](functions17.md#screening-base-points-with-jets).
On Y use their pullbacks plus twice the totally ramified divisor.
For each nonzero torsion label use the same pencil at A and C.
The three values in order are $s x_A^2,s x_C^2,s x_A x_C$ in the
notation of the mixed formula. Here $s$ depends on the pencil.
Sum each column over the 255 nonzero labels on a line.

| Unscaled column | Distinct point values | Distinct line sums | First fixed sum | Second fixed sum | Sum over all lines |
|---|---:|---:|---:|---:|---:|
| AA | 65,535 | 257 | 434 | 538 | 401 |
| CC | 65,535 | 257 | 244 | 230 | 543 |
| AC | 65,535 | 257 | 413 | 104 | 566 |

Write $x,y,z$ for the three **line sums**, in this order.
For $a,b,c$ in the prime field, $ax+by+cz$ separates all 257 lines
if and only if

$$
569a+14b+309c\ne 0 \pmod {673}.
$$

Indeed, the two Frobenius-fixed lines give exactly this condition.
For any other pair, one of the two lines lies in an orbit of size
17. Simultaneous Frobenius preserves the rank over the prime field
of the three differences. Move one line to its orbit representative
and compare with each of the other 256 lines. All $15\cdot256$
matrices of size $3\times17$ have rank three. Thus among nonzero
coefficient triples up to scaling, $673^2$ work and the remaining
674 identify just the two fixed lines.

For example, the unscaled difference $x-z$ passes since
$569-309=260$. A scaled difference must use its own coefficients.
The [degree-17 improvement](functions17.md#minimum-for-all-six-products-together)
used different integral scales on the two columns.

## Comparison with the original equation

The [replay](mixed_lines.py) works over

$$
k=\mathbf F_{673},\qquad F=k[t]/(t^{17}+t+131).
$$

It compares all 3,855 AA representatives with the
[D187 archive](../../certificates/trace-d187.md) reduced modulo 673,
checks $(AC)^2=AA\cdot CC$ at each point, and compares the first triple
with the [one-orbit test](../results/height/functions17/mixed_y.log).
It expands the orbits, checks the partition of the 65,535 labels and
recomputes sums on all the translates. The square identity by itself
cannot verify the signs. They come from the common-pencil determinant
formula in [the batch calculation](mixed_batch.py).

Identify the algebra of Frobenius-compatible functions on the lines
with $k^2\times F^{15}$, using the two fixed lines and one member of
each longer orbit. For $545x,y,z$ separately the powers from 0
through 256 have rank 257. Express the next power in this basis.
Each [resulting polynomial](../results/height/mixed673/lines.json)
is squarefree with two linear factors and fifteen of degree 17.
The scale of [D193](../../certificates/field-d193.md#result) reduces
to 545. The polynomial of $545x$ agrees coefficient by coefficient
with its relative polynomial $f$ at the chosen prime.

For either new sum with polynomial $h$, the JSON records maps
`from_scaled_AA` and `to_scaled_AA` as coefficient lists in ascending
order. Calling these polynomials $u,v$ respectively, the replay checks

$$
h(u)=0,\quad v(u)=X\bmod f,\qquad
f(v)=0,\quad u(v)=X\bmod h,
$$

where each pair of identities is in the indicated quotient.
These are inverse changes of generator in the residue algebra.
They alone give no identification over a number field.

The ranks of the monomials of total degree at most $d$ in $x,y,z$
for $d=0,\ldots,10$ are

$$
1,\ 4,\ 10,\ 20,\ 35,\ 56,\ 84,\ 120,\ 165,\ 220,\ 257.
$$

Thus the pointwise quadratic relation disappears on summation.
There is no nonzero relation of total degree at most nine over $k$.
At degree ten these functions already span the residue algebra.

## Replay on Châtelet

Run from `dembele/pivot` with SageMath 10.3. This reuses the
[compressed archive](../results/height/mixed673/values.jsonl.gz).
The first line gives the Magma source digest and 19 model and input
digests. Each subsequent row gives the batch, index, binary label
pair and three vectors of length 17, with low powers first.

```sh
out=results/height/mixed673
sha256sum -c "$out/inputs.sha256"
sage -python -B height/mixed_lines.py
```

The script checks the stored JSON for exact equality and prints the
[verification log](../results/height/mixed673/verify.log).
To rebuild the values from the original model with Magma V2.30-1,
use a persistent working directory on Châtelet.

```sh
export YMODEL="$HOME/two_remote_magma/pivot_lift/prec_5"
work="$HOME/mixed673-batches"
python3 -B height/mixed_batch.py "$YMODEL" "$work" --jobs 16
sage -python -B height/mixed_lines.py --collect "$work"
```

The runner verifies the input hashes, locks the directory and
atomically saves 241 batches of at most 16 representatives. Repeating
the command reuses completed batches after checking their labels
and formats. Collection compares the entire decompressed archive
with the rebuilt one.
