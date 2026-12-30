# D220. The shortest generator is unique up to sign

30 December 2026 · [Issue 3](https://github.com/michaelmusty/two/issues/3) · [Search results](README.md)

Let $M$ be the [degree-514 root field](../../certificates/field-d193.md),
$K=\mathbf Q(\rho)$ with $\rho=\sqrt2$, and $m$ the minimum of
$T_2(x)=\sum_\sigma|\sigma(x)|^2$ for $x\in\mathcal O_M$ generating
$M$ over $\mathbf Q$. We have

$$
514\le m<2920.
$$

There is just **one pair of minimizers** $\{x,-x\}$.
The canonical polynomial has coefficients of at most **752 bits**
in absolute value. Finding $x$ and proving there is no shorter
generator are open. These assertions about $M$ are independent
of the proposed identification with Dembélé's field.

## Distinguishing lengths by the group action

Write $L\subset\mathbf C$ for the normal closure of $M$ and
$F=\mathbf Q(\zeta_{32})^+$. For **any** $x,y\in M$ we claim

$$
T_2(x)-T_2(y)\in F
\quad\Longleftrightarrow\quad
y=\epsilon x+b,\qquad \epsilon\in\{1,-1\},\quad b\in K.
$$

Indeed if $y=\epsilon x+b$, the change in squared length is
$2\epsilon\,\mathrm{Tr}_{M/\mathbf Q}(bx)+\mathrm{Tr}_{M/\mathbf Q}(b^2)$,
which is rational since $K$ is totally real.

For the other direction, [the group calculation](../../../writeup/explicit-field/group.md#45-the-group-over-the-rationals)
gives $\mathrm{Gal}(L/F)=S\times S$ acting independently on
the two blocks of 257 embeddings over the two places of $K$.
Each action is the projective line action of
$S=\mathrm{PGL}_2(\mathbf F_{256})=\mathrm{SL}_2(\mathbf F_{256})$.
By [the real-place calculation](../../../writeup/explicit-field/local.md#51-the-real-places),
complex conjugation $c$ belongs to this product and is a nonidentity
involution on each block.

Put $x_i=\sigma_i(x)$ for all 514 embeddings into $L$. In $L$,

$$
T_2(x)=\sum_i x_i x_{c(i)}
=\mathrm{Tr}_{M/\mathbf Q}(x^2)-
\sum_{\{i,j\}\text{ swapped by }c}(x_i-x_j)^2 .
$$

The squares in the last sum are ordinary algebraic squares.
Applying $g\in\mathrm{Gal}(L/F)$ replaces $c$ by $gcg^{-1}$.
If the difference of lengths lies in $F$, it is fixed by each $g$.
Vary the first component of $g$ alone. All nonidentity involutions
of $S$ are conjugate. Moving the unique fixed point to infinity
makes such an involution a nonzero translation, and scalings
conjugate all these translations. Thus the sum of the weights

$$
w_{ij}=(x_i-x_j)^2-(y_i-y_j)^2
$$

over the 128 transpositions of any such involution on the first
block is constant.

**All the weights on this block are equal.** Subtract the common
sum divided by 128 from each weight, obtaining weights $v_{ij}$
whose sum for each involution is zero. Fix a pair and move it to
$\{0,\infty\}$. The involutions interchanging this pair are exactly
$z\mapsto a/z$ for the 255 nonzero $a\in\mathbf F_{256}$.
Each disjoint pair $\{u,v\}$ occurs with the fixed pair just once,
when $a=uv$. No two intersecting pairs can occur together.

Summing all the zero sums counts each pair 255 times, so the total
weight is zero. Put $r_i=\sum_{j\ne i}v_{ij}$, so $\sum_i r_i=0$.
Summing just the equations for involutions swapping $i,j$ gives

$$
0=255v_{ij}+\sum_{\{k,l\}\text{ disjoint from }\{i,j\}} v_{kl}
=256v_{ij}-r_i-r_j.
$$

Summing over $j\ne i$ gives $256r_i=255r_i$. Hence all $r_i$ and
all $v_{ij}$ vanish, as claimed.

**The common weight is zero.** Denote it by $d$. Fix a point
labelled 0 and form columns $a=(x_i-x_0)_{i\ne0}$ and
$b'=(y_i-y_0)_{i\ne0}$ in the first block. Polarizing gives

$$
aa^t-b'(b')^t=\frac d2(I+\mathbf 1\mathbf 1^t).
$$

The left side has rank at most two. If $d\ne0$, the right side
has rank 256. Hence $d=0$ and $b'=\pm a$ by equality of the
outer products, also when $a=0$. Thus $y-\epsilon x$ takes a
single value at all embeddings above one place of $K$. Separability
over $K$ puts it in $K$. This proves the claim.

## What remains of the tie breaking

The [subfield argument](polredabs-bound.md#which-elements-generate-the-field)
shows that the generators are precisely the elements outside $K$.
For integral $x$, subtract an element of $\mathbf Z[\rho]=\mathcal O_K$
to put $\mathrm{Tr}_{M/K}(x)=u+v\rho$ in the range
$|u|,|v|\le128$. This is the unique shortest lift of its class
modulo $\mathcal O_K$. Indeed the plane of $K$ contributes
$2(u^2+2v^2)/257$ and the two trace coordinates change by multiples
of 257. Every minimizer is therefore centered.

Two centered integral elements of equal length differ by at most
sign, since the translation in the claim must be integral and
centering is unique. The same conclusion holds for equality after
orthogonal projection off $K$, since the removed contributions are
rational. This gives no quantitative separation between distinct
lengths. If intervals overlap, refine them or check the classes
algebraically.

For a shortest generator with minimal polynomial $P(X)$ the two
possibilities $P(X),P(-X)$ have the same discriminant. The polynomial
cannot be even. Otherwise $x^2$ would have degree at most 257,
forcing $x^2\in K$ and $[K(x):K]\le2$. By
[PARI's coefficient order](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html#polredabs),
choose the sign making the coefficient of the highest odd power
with nonzero coefficient negative. A certificate of **no strictly
shorter generator** thus suffices for a verified centered candidate.

## A smaller bound for the minimum

The lower bound $T_2(x)\ge514$ for nonzero algebraic integers
follows by AM–GM from the absolute norm. For the upper bound use
the [same projection and covolume](polredabs-bound.md#a-bound-for-the-minimum)
as in the earlier argument. The projection of $\mathcal O_M$
away from $K$ has rank 512 and covolume

$$
V=\frac{\sqrt{2^{2913}}}{514\sqrt2}=\frac{2^{1455}}{257}.
$$

Put $D=2920$. Keep the orthogonal complement of $K$ unchanged
and replace the Gram matrix on $1,\rho$ by

$$
D\begin{pmatrix}1&1/2\\1/2&1\end{pmatrix}.
$$

Its smaller eigenvalue $D/2$ exceeds 1028, the larger diagonal
entry of the original matrix $\mathrm{diag}(514,1028)$. No lengths
decrease. Each nonzero $a+b\rho\in\mathcal O_K$ has new squared
length $D(a^2+ab+b^2)\ge D$. The new covolume of $\mathcal O_M$
is $VD\sqrt3/2$. If $m\ge D$, balls of radius $\sqrt D/2$ at
the points of this lattice give a packing of density

$$
\delta=\frac{\pi^{257}(D/4)^{257}}{257!\,VD\sqrt3/2}.
$$

**An incompatible upper bound.** Use
[Cohn and Zhao, Theorem 3.1 and Corollary 3.2](https://arxiv.org/pdf/1212.5966#page=7).
For dimension 514 write $P_j(t)=C_j^{256}(t)/C_j^{256}(1)$ for
the normalized Gegenbauer polynomials. Take $s=41/100$, so
$\arccos s>\pi/3$. For a polynomial $g=\sum c_j P_j$ with
$c_j\ge0$, $c_0>0$ and $g(t)\le0$ on $[-1,s]$, the bound on
packing density is

$$
U=\left(\frac{1-s}{2}\right)^{257}\frac{g(1)}{c_0}.
$$

Here nonnegative coefficients give positive definiteness on the
unit sphere by Schoenberg's criterion, and the spherical average
is $c_0$. We use

$$
h_j=\binom{513+j}{j}-\binom{511+j}{j-2},\qquad
g(t)=(t-s)\left(\sum_{j=0}^{31}h_j P_j(s)P_j(t)\right)^2,
$$

with the second binomial taken as zero for $j<2$. This proves
the required sign on the interval. The following recurrence uses
[NIST DLMF Table 18.9.1](https://dlmf.nist.gov/18.9#T1)
and [the values at one](https://dlmf.nist.gov/18.6#T1).

$$
P_0=1,\qquad P_1=t,\qquad
(j+512)P_{j+1}=(2j+512)tP_j-jP_{j-1}.
$$

The [exact check](canonical220.py) expands the degree-63 polynomial
by descending degree. All 64 coefficients $c_j$ are strictly positive.
The program also checks the normalized polynomials against the
generating series and $c_0$ against the average from the even
moments of one coordinate of a uniform point on the sphere.

Replace $\pi$ by $3.14159$ in $\delta$ to obtain $\delta_0<\delta$.
Squaring removes the square root. The [integer result](../results/height/canonical220/proof.log)
is

$$
\left\lfloor 10^6(\delta_0/U)^2\right\rfloor=1013536>10^6.
$$

This contradicts $\delta\le U$. Therefore $m<2920$.
The choice of parameters only needs to establish this inequality.

## Coefficients and saved embeddings

The [unit-circle argument](polredabs-bound.md#from-the-minimum-to-the-coefficients)
uses $|\mathrm{Tr}_{M/\mathbf Q}(x)|\le256$ from centering.
Replacing $514+3190$ by $514+2920=3434$ bounds every coefficient
of a minimal polynomial attaining $m$ in absolute value by

$$
\frac{\sum_{j=0}^{128}\binom{257}{2j}3434^{257-2j}256^{2j}
\binom{2j}{j}}{514^{257}}<2^{752}.
$$

On either [certified dyadic embedding matrix](pari_long/conditioning.md#a-safe-cutoff-for-the-saved-embeddings)
the squared length of a minimizer is below

$$
2920\left(1+\frac{23}{2^{22}-1}\right)^2<2920.04.
$$

This is a necessary test for canonicality. An element above this
cutoff could still improve the [pass-twelve record](followup.md#projected-passes-ten-through-twelve).
The earlier exclusions proved at 3,190 and the experiments run at
3,190.04 remain valid at their stated cutoffs.

## How much do two relative traces tell us?

For a centered generator $x$ with $T_2(x)<2920$ put

$$
s=\mathrm{Tr}_{M/K}(x)=a+b\rho,\quad
t=\mathrm{Tr}_{M/K}(x^2)=h+k\rho,\quad
Q+R\rho=257t-s^2 .
$$

The [portable basis](portable.md#the-certificate) gives the
absolute trace pairing $H$, multiplication by $\rho$ as $J$,
and the two rows $u,v$ for the relative trace. In these coordinates
$Q,R$ are quadratic forms with matrices

$$
257H/2-u^tu-2v^tv,\qquad 257HJ/4-u^tv-v^tu .
$$

For any symmetric integral matrix the gcd of the values of its
form is the gcd of the diagonal entries and twice the off-diagonal
entries, by testing basis vectors and their pairwise sums.
[Computing these two gcds](trace220.gp) gives 32 and 16 respectively.
As $257\equiv1\bmod32$ we get

$$
h\equiv a^2+2b^2\pmod {32},\qquad k\equiv2ab\pmod {16}.
$$

For $w=x-s/257$, summing the triangle inequality over the two
blocks gives

$$
257 T_2(w)\ge |Q+\sqrt2 R|+|Q-\sqrt2 R|
=2\max(|Q|,\sqrt2|R|).
$$

Indeed $257\,\mathrm{Tr}_{M/K}(w^2)=257t-s^2$. Adding the trace
contribution back gives a necessary condition

$$
\max(|Q|,\sqrt2|R|)<257\cdot1460-a^2-2b^2.
$$

For each of the 33,025 centered $s$ up to sign, count $h,k$
independently using the two congruences and this strict bound.
If the right side is $c$, the integer bounds are $|Q|\le c-1$
and $|R|\le\lfloor\sqrt{(c^2-1)/2}\rfloor$. Replacing $x$ by $-x$
negates $s$ and preserves $t$. The [count](../results/height/canonical220/trace.log)
is **355,950,899 pairs** $(s,t)$ up to this sign, with at least
8,848 possibilities for $t$ at each $s$. These are pairs passing
the stated tests. Realizability by field elements is a further
condition. In particular these tests retain every centered first
trace and do not yet give a manageable list of generators.

## Replay on Châtelet

From `dembele/pivot/height` use standard Python 3.8 or later,
with assertions enabled.

```bash
python3 -B canonical220.py >proof.log
diff -u ../results/height/canonical220/proof.log proof.log
```

The last line of the output checks the disjoint-pair count for
one fixed pair using exponents in the cyclic group of order 255.
For the trace test, run the `order` step of the [portable replay](portable.md#replay-from-a-checkout)
and keep `work`. Use the same GP as for that step.

```bash
src=$PWD
(
  cd "$work/order" || exit 1
  "${GP:-gp}" -fq -s 512M -D recover=0 -D nbthreads=1 -D parisizemax=4G \
      "$src/trace220.gp" </dev/null >trace.log 2>&1
  diff -u "$src/../results/height/canonical220/trace.log" trace.log
)
```

See the [separate order tests](pari_long/enumeration.md#the-columns-before-pari)
for what a search using only partial lengths would face.
