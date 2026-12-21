# How much can an affine change save?

Let $\pi=\sqrt2$, $K=\mathbf Q(\pi)$ and $n=257$. Use the
[polynomial and scaling of D193](../../certificates/field-d193.md),
with $f(\theta)=0$, $M=K(\theta)$ and $H=f f^\iota$. In particular

$$
s=2^{31}3^{24}(7\cdot701\cdot2459\cdot14423\cdot1783867\cdot5620469)^4,
\qquad P(X)=s^{-n} f(sX).
$$

**Claim.** If $\alpha=a\theta+b$ with $a,b\in K$ is integral and
$\mathbf Q(\alpha)=M$, then the largest coefficient in absolute value
of its monic minimal polynomial has at least **204,748 bits**.
The [explicit example](../results/height/affine.json) attains 204,753.
This bound concerns just the indicated family of generators.

## Slopes and translations

All conjugates $a\theta_i+b$ over $K$ are integral. At any prime of
$K$ with $v(a)<0$, the differences force all the $\theta_i$ to
have the same residue at a fixed extension of that prime. Thus, writing
$p_j=\operatorname{Tr}_{M/K}(\theta^j)$, the prime divides
$n p_{j+1}-p_1p_j$ for every $j\ge1$. Newton sums for $1\le j\le7$
give a gcd of the absolute norms of these expressions equal to $2^{16}$
([computation](affine.py), [output](../results/height/proof-final.log)).
At the remaining prime, the [D193 Newton polygon](../../certificates/field-d193.md)
gives roots of valuations $44$ and $5/16$ for $v(\pi)=1$.
Their difference has valuation $5/16$, so $v(a)$, an integer, must be
nonnegative. Hence $a,b\in\mathbf Z[\pi]$ and $|N_{K/\mathbf Q} a|\ge1$.

## Certified disks

For each embedding $e$ of $K$, write the roots of $P_e$ as
$r,z_1,\overline{z_1},\ldots,z_{128},\overline{z_{128}}$ with $r$
real and $\Im z_j>0$. The two lists of centers
([positive](../results/height/centers1.txt),
[negative](../results/height/centers2.txt)) give integer pairs divided
by $2^{120}$. [bounds.py](bounds.py) checks with 2048-bit Sage intervals
at every listed center $c$ that

$$ n2^{100}|P_e(c)|<|P'_e(c)|. $$

If $P_e(c)\ne0$, the logarithmic derivative is a sum of $n$ reciprocal
differences. Some root therefore lies within $2^{-100}$ of $c$.
Including the conjugate disks gives $n$ pairwise disjoint disks, so each
contains exactly one root. In particular the disk centered on the real
axis contains a real root. All real parts have absolute value below
$2^{14}$. After truncating to the grid with denominator $D=2^{40}$,
each component has error below $2/D$.

## Mahler measure

In one block put $A=s|a_e|$, $t=-b_e/(s a_e)$,
$Q=\prod_j|z_j-t|^2$ and $m=\min_j|z_j-t|$. The contribution of
this block to the Mahler measure is $A^{256} F$, with

$$
F=\max(1,A|r-t|)\prod_j\max(A^{-2},|z_j-t|^2).
$$

For every $A>0$, $F\ge Q\max(1,|r-t|/m)$. Indeed the factor
of $F/Q$ from the closest nonreal pair is at least $1/(Am)$,
and the real factor is at least $A|r-t|$. If $A\ge s$, we also have
$F\ge Q\max(1,s|r-t|)$.

| Embedding | Scale | Certified lower bound on $F$ | Intervals |
|---|---|---:|---:|
| $+$ | Any | $(9/5)2^{2201}$ | 142 |
| $+$ | $A\ge s$ | $2^{2500}$ | 15 |
| $-$ | Any | $2^{2123}$ | 85 |
| $-$ | $A\ge s$ | $(8/5)2^{2277}$ | 21 |

For $|t|>2^{15}$ we have $Q\ge 2^{14\cdot256}$. Inside this
range the code bisects closed intervals until each bound holds.
It works in grid units. For each real coordinate take its distance
to the interval, subtract 2 and truncate at zero. For the imaginary
coordinate use its distance to zero with the same adjustment. This
bounds the squared distances from below. For an upper bound on
$m$, take the larger horizontal distance to the two endpoints, add
2 to both absolute coordinates, then take the minimum of these upper
bounds on the distances over the pairs. The code rounds square roots
up and lower bounds down in integer arithmetic.

Since $A_+A_-=s^2|N a|\ge s^2$, at least one scale is at least $s$.
For the degree-514 minimal polynomial $h=\sum c_i X^i$ all these
factors occur once. Jensen's inequality for the logarithm of the
modulus on the unit circle and Parseval's identity give

$$
\sqrt{515}\max_i|c_i|\ \ge\ \mathcal M(h)\
\ge\ s^{512}\min\left(2^{2500+2123},\frac{72}{25}2^{2201+2277}\right).
$$

The [integer check](../results/height/proof-final.log) takes the floor of
the square root after squaring and dividing by 515. The resulting lower
bound already has 204,748 bits.

## The affine minimum for $T_2$

Here $T_2(\alpha)=\sum_\sigma |\sigma(\alpha)|^2$. For the normalized
roots in one block let $V_e$ be the sum of squared distances to their
mean. Summing squared pairwise distances and dividing by $n$, the
same disks give

$$
719106233\le V_+\le719106234,\qquad
244221048\le V_-\le244221049.
$$

The centered part of $T_2$ alone contributes
$s^2\sum_e|a_e|^2V_e$. If $a=x+y\pi\ne0,\pm1$ then
$\sum_e|a_e|^2=2x^2+4y^2\ge4$. The bounds give
$4\min V_e>V_++V_-+1$. For slope 1 subtract the coefficientwise
nearest element of $\mathbf Z[\pi]$ to $\operatorname{Tr}_{M/K}(\theta)/n$.
This minimizes the sum of squared means, as the two coordinate axes
are orthogonal under the sum over both embeddings. Its extra contribution
is at most $3n/2<s^2$. The odd denominator precludes ties. Thus the
affine minimizer is unique up to sign. Its
[relative trace](../results/height/balanced01.log) is $-17+127\pi$
for the positive slope. Its largest coefficient has 205,490 bits.

## Checking the changes of generator

Each saved change has $\alpha=u\theta-c-d\pi$, where
$u=(\pi-1)^k$ is a unit. [affine.py](affine.py) computes
$g(X)=u^n f((X+c+d\pi)/u)$, checks the reverse substitution exactly,
and checks $g\ne g^\iota$. The first check gives $K(\alpha)=M$.
The monic irreducible factors $g,g^\iota$ are distinct and exchanged
by conjugation, so their product is irreducible over $\mathbf Q$.
The output digest is for signed hexadecimal integers, constant term
first, one per line with a final newline. See the [replay commands](README.md#replay-on-chatelet).
