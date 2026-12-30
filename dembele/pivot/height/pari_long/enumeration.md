# What happens after PARI reduces the portable basis?

26 December 2026 · [Issue 3](https://github.com/michaelmusty/two/issues/3)

**In the recorded order for pass eight, an exhaustive search by
partial squared length has at least $2^{635}$ admissible tails of
128 coordinates.** This remains true if the best possible integral
generator is already known and we are looking for a shorter one.
The count concerns partial choices in this particular order.
There is no assertion that they extend to integral vectors below
the cutoff, or that every algorithm must visit them.

## What ran on Châtelet

We used the [pass-eight coordinates](conditioning.md#what-the-two-reductions-tried)
of the full ring of integers, the saved integer LLL change and the
[certified dyadic cutoff](conditioning.md#a-safe-cutoff-for-the-saved-embeddings)
of 3,190.04. The [source](probe/README.md#reading-the-source)
is the PARI Group's 2.17.4 distribution. The table refers to files in `src/basemath`.

| Location | Role in the search |
|---|---|
| `base1.c`, `polredabs_i`, lines 2872–2900 | Compute a triangular factor with `R_from_QR` and call `fincke_pohst`. |
| `bibli1.c`, lines 2172–2239 | Reduce the inverse transpose, reorder by length, call the initialization callback and prepare the triangular form for the search. |
| `base1.c`, `chk_gen_init`, from line 2748 | Move subfield columns first and set a starting bound. |
| `bibli1.c`, `smallvectors`, lines 1950–2059 | Choose coordinates from the end, using partial squared lengths. |

The [C diagnostic](enum514.c) calls stock `fincke_pohst` with a
[576-bit input](enum514.gp). It supplies our own initial bound
and tests for membership in $K=\mathbf Q(\sqrt2)$ by checking
whether coordinates 3 through 514 in the portable basis vanish.
This works because $K$ is the
[only nontrivial proper subfield](../polredabs-bound.md#which-elements-generate-the-field).
The callback saves the total change of basis **after** reordering,
including the two subfield columns moved to the front. We did
not run the polynomial discriminant or tie comparisons here.

A first trial with a six-minute limit and a
[repeat with a three-minute limit](../../results/height/pari8/enum514/repeat.log)
saved identical orders. Both timed out without returning a
primitive candidate. The [repeat log](../../results/height/pari8/enum514/run.log)
shows entry into `smallvectors`. The timeouts motivate the
following independent check. They play no part in its proof.

## Counting partial choices

Let $Y/2^{320}$ be the dyadic embedding matrix in the
[portable pass-eight basis](../../results/height/pari8/conditioning/eight/basis-cost.log).
Its inverse check gives full rank. Let $T$ be the
[recorded integer order](../../results/height/pari8/enum514/order.gp.gz),
with determinant $\pm1$ and first two columns $e_1,e_2$.
Put $A=YT$ and let $d_i$ be the squared distance of column $i$
of $A/2^{320}$ to the real span of all earlier columns.

[The verifier](suffix514.gp) exhibits an upper bound on the last
128 distances. A numerical QR decomposition of $A$ supplies guesses
for the last 128 columns of $2^{128}R^{-1}\mathrm{diag}(R_{ii})$,
rounded to integers. Call the resulting matrix $D$. For the
column corresponding to $i$ we check that the entry at $i$ is
$2^{128}$ and all entries below it vanish. Dividing the corresponding
column of $AD$ by $2^{448}$ therefore gives column $i$ of the
dyadic basis plus a linear combination of earlier columns.
Using only integers for the inequalities, the
[check](../../results/height/pari8/enum514/suffix.log) gives

$$
\sum_{i=387}^{514} d_i
\ \le\ \frac{\sum_{j=1}^{128}\|(AD)_j\|^2}{2^{896}}
\ \le\ \frac{889203}{1000000}<1.
$$

For fixed integers $x_{387},\ldots,x_{514}$ the least squared
length allowing the earlier coordinates to be real is

$$
\sum_{i=387}^{514} d_i (x_i+c_i)^2 ,
$$

where $c_i$ depends only on $x_{i+1},\ldots,x_{514}$, by exact
orthogonalization. Fix $x_{514}=1$, so $c_{514}=0$ and sign is
already fixed. At each preceding index down to 387 there are at
least 32 integers with $|x_i+c_i|\le16$. Every such tail costs
less than $16^2=256$. All its shorter suffixes cost at most as
much. This gives at least $32^{127}=2^{635}$ tails. Omitting the
first two subfield coordinates cannot remove any of them.

Even a perfect incumbent cannot reduce the bound to 256.
For a nonzero algebraic integer $a$, AM–GM and its nonzero
integral norm imply $T_2(a)\ge514$. By the
[uniform embedding estimate](conditioning.md#a-safe-cutoff-for-the-saved-embeddings)
its squared length in the saved dyadic coordinates is at least

$$
514\left(1-\frac{23}{2^{22}-1}\right)^2>513 .
$$

Thus partial length alone leaves all these choices alive in an
exact exhaustive search in this order. The count makes no claim
about the numerical path of floating-point PARI, another order,
or other ways of proving minimality. The separate monitored
`polredbest` trial does not require this exhaustive stage.

## The columns before PARI

On 30 December we tested two more orders. Begin with the original
[portable basis](conditioning.md#a-safe-cutoff-for-the-saved-embeddings).
Keep $1,\rho$ first, apply the saved cumulative change on the other
512 columns, then center each column using its relative trace.
Use this order directly, before PARI's reduction and reordering.
The same proof, now with $|x_i+c_i|\le10$, gives the following
bounds in the dyadic metric.

| Ordered columns | Upper bound for the sum of the last 128 squared distances | Partial choices of cost below 256 |
|---|---:|---:|
| [Pass eight](../../results/height/canonical220/raw8.log) | 2.117410 | at least $20^{127}$ |
| [Pass twelve](../../results/height/canonical220/raw12.log) | 2.188099 | at least $20^{127}$ |

Indeed $100\cdot2.188099<256$ and $20^{127}>2^{548}$.
These are lower bounds on counts of partial assignments. Their
sizes do not rank the actual running times of the three orders.
The [new upper bound](../canonical220.md) on the minimum leaves
the obstruction unchanged since 256 is below even the lower
bound for a nonzero integral element.

To replay these two checks use `out` from the stock basis replay
below and `work` from the [portable replay](../portable.md#replay-from-a-checkout)
including `pairs` with pass 12. Run from `dembele/pivot/height`.

```bash
src=$PWD/pari_long
data=$PWD/../results/height/canonical220
mkdir "$out/centered"
(
  set -e
  cd "$out/centered"
  ln -s "$out/replay/original/field-input.bin" .
  ln -s "$work/twelve"/{initial.gp,pass8.gp,pass12.gp} .
  for n in 8 12; do
    SUFFIX_PROJECTED_PASS=$n "${GP:-gp}" -fq -s 512M -D parisizemax=4G \
        -D recover=0 -D nbthreads=1 "$src/suffix514.gp" </dev/null >"raw$n.log" 2>&1
    diff -u "$data/raw$n.log" "raw$n.log"
  done
)
```

## Replay on Châtelet

First follow [the stock basis replay](conditioning.md#replay-on-châtelet)
from `dembele/pivot/height`, keeping `out`. The bound needs only
the resulting trusted `field-input.bin`, the archived order and GP.

```bash
src=$PWD/pari_long
data=$PWD/../results/height/pari8/enum514
mkdir "$out/bound"
(
  cd "$out/bound"
  ln -s "$out/replay/eight/field-input.bin" .
  gzip -dc "$data/order.gp.gz" >order.gp
  sha256sum order.gp
  "${GP:-gp}" -fq -s 512M -D parisizemax=4G -D recover=0 -D nbthreads=1 \
      "$src/suffix514.gp" </dev/null >suffix.log 2>&1
  diff -u "$data/suffix.log" suffix.log
)
```

The uncompressed digest is in [repeat.log](../../results/height/pari8/enum514/repeat.log).
The replay reproduced the bound in a fresh directory. As a control,
negating the first column of $T$ failed the subfield-column check.

To repeat the timed diagnostic, use stock 64-bit GP 2.17.4 with its
matching development headers and a C compiler on Linux.

```bash
bash pari_long/enum514.sh "$out/replay/eight" "$out/timed-search"
```

The [driver](enum514.sh) limits address space to 10 GiB and allows
180 seconds for the numerical call. It checks for entry into the
search and stops for review if a candidate or return value appears.
Timing can vary. The exact bound above can be replayed separately.
