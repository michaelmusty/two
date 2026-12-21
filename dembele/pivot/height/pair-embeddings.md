# Verifying the 514 embeddings of the D193 field

The [pair calculation](pairs.md) needs rigorous values of the
1,474 centered columns at the embeddings above each real place of
$K=\mathbf Q(\rho)$, $\rho=\sqrt2$. We reconstruct them from the
[exact input archive](relative514.md#reproduction-on-châtelet).
The final checks use only rational numbers. In particular we need
no accuracy assumption on PARI's numerical roots or on the embeddings
that led to the original choice of columns.

## Recovering multiplication by the D193 generator

Keep the notation of the [integral basis proof](relative-order.md).
Write $n=257$, $N=514$, and $T$ for the matrix of the tenth-pass basis
in H07 coordinates. Let $Y$ be the H06 matrix and $J_0$ the exchange
of its two row blocks. By duality the columns of
$R/4=T^{-1}Y^t J_0/4$ give the coordinates of
$l_1,\ldots,l_n,\rho l_1,\ldots,\rho l_n$ in the tenth-pass basis.
Use columns 1 and $n+1$ of $R/4$ to form $E=[c_1,c_\rho]$ for $1,\rho$.
The [list reconstruction](pair_inputs.gp) gives the centered columns
$Z$ in H07 coordinates. Put $P=T^{-1}Z$.

The relative trace forms $B,C$ have entries
$\mathrm{Tr}_{M/K}(l_i l_j)$ and $\mathrm{Tr}_{M/K}(\theta l_i l_j/4)$,
where $\theta$ is the original D193 generator. For a matrix
$S=S_0+\rho S_1$ form the absolute pairing

```math
\mathcal B(S)=
\begin{pmatrix}
2 S_0 & 4 S_1\\
4 S_1 & 4 S_0
\end{pmatrix}.
```

In the tenth-pass basis write $H,A$ for the absolute trace forms
of $xy$ and $\theta xy$. [pair_action.gp](pair_action.gp) uses
eight modular images to propose $H,A$ and verifies over the integers

$$
R^t H R=16\mathcal B(B),\qquad
R^t A R=64\mathcal B(C),\qquad |\det H|=2^{2913}.
$$

These identities determine both forms since $R$ is invertible.
Writing $G=H^{-1}$, we verify $GH=I$, $M_\theta=GA$ integral and
$HM_\theta=A$. By nondegeneracy this is multiplication by $\theta$.
The denominator of $G$ is 64.

## Proposing the values

Use the scale

$$
s=2^{31}3^{24}(7\cdot701\cdot2459\cdot14423\cdot1783867\cdot5620469)^4
$$

and put $u=\theta/s$ and $g(X)=s^{-n}f(sX)$ for the degree-257
factor $f$ over $K$. Fix a real place $e$ of $K$, applying it to
coefficients. At a root $\lambda$ of $g$ the polynomial in $X$

$$
\frac{g(X)-g(\lambda)}{(X-\lambda)g'(\lambda)}
$$

takes the value 1 at $\lambda$ and 0 at the other roots. Taking the
relative trace of $x$ times this polynomial evaluated at $u$ therefore
returns the embedding of $x$ with $u\mapsto\lambda$. Here we extend
the trace linearly over $\mathbf C$ and evaluate the polynomial
after division, so there is no division by a zero divisor.

For the whole basis at once let $t$ be the relative trace row
computed from the two rows of $FT$ at $e$, where $F$ is the
[verified trace map](relative514.md). Before division by $g'(\lambda)$,
the rows of coefficients of $\lambda^j$ are given by

$$
c_{n-1}'=t,\qquad c_{j-1}'=c_j'M_\theta/s+g_j t
\quad (j=n-1,\ldots,1).
$$

This follows by expanding the divided difference of each monomial.
[pair_places.gp](pair_places.gp) computes both components over $K$
together, rounds intermediate rows, and evaluates at approximate
roots. It outputs dyadic proposals with 320 fractional bits.

## Certifying all values at once

In [pair_bounds.gp](pair_bounds.gp) let $X$ denote the proposed real
matrix after dividing the stored integers by $2^{320}$. Each of two
blocks has a real row followed by 128 pairs of real and imaginary rows.
Let $U$ leave real rows unchanged and act on each pair by

```math
\begin{pmatrix}1&i\\1&-i\end{pmatrix}.
```

Then $V=UX$ contains the proposed complex rows including their
conjugates. For matrices write $|A|_{\max}$ for the largest absolute
entry and $\|A\|_\infty$ for the largest absolute row sum. We have
$\|U\|_\infty\le2$ and $\|U^{-1}\|_\infty=1$. The trace pairing is
bilinear, so $J=U^t U$ has diagonal 1 on real rows and $2,-2$ on
each pair.

**Invertibility.** The [replay](../results/height/relative514/pairs/replay.log)
verifies

$$
\|G X^t J X-I\|_\infty
\le N^2 |G|_{\max}|X^t J X-H|_{\max}<2^{-217}.
$$

Thus $GX^t JX$ is invertible and its inverse has norm less than 2
by the geometric series. Multiplication by $GX^t J$ gives
$\|X^{-1}\|_\infty\le L=4N^2 |G|_{\max}|X|_{\max}$.

**Matching rows to embeddings.** Let $D$ be the diagonal matrix of
the proposed values $d_i$ of $u$, including the conjugates. The
real matrix $D_{\mathbf R}=U^{-1}D U$ has blocks for complex
multiplication. The program checks $|d_i-d_j|>1$ for $i\ne j$ and

$$
\delta=2NL\,|X M_\theta/s-D_{\mathbf R}X|_{\max}<2^{-150}.
$$

Consequently $V M_\theta V^{-1}/s=D+Q$ with
$\|Q\|_\infty\le\delta$. The Gershgorin discs are contained in
disjoint closed discs of radius $\delta$ about the $d_i$. By
[Gershgorin's theorem on separated discs, Theorem 2](https://nhigham.com/2022/11/22/what-is-gershgorins-theorem/),
each contains one eigenvalue. Since $\theta$ generates the absolute
field, these eigenvalues correspond bijectively to the 514 embeddings.

For the exact embedding row $\sigma$ belonging to the eigenvalue
$\lambda$ near $d_i$, put $w=\sigma V^{-1}$. From
$w(D+Q)=\lambda w$ and $|\lambda-d_j|\ge1-\delta$ for $j\ne i$,

$$
\sum_{j\ne i}|w_j|\le\frac{\delta}{1-\delta}\|w\|_1 .
$$

**Normalization.** Let $\epsilon$ bound $\max_j|(Vc_1)_j-1|$.
The program uses twice the largest error in the real and imaginary
components. Since $1=\sigma c_1=wVc_1$, it follows that
$|1-\sum_j w_j|\le\epsilon\|w\|_1$. Thus, writing $e_i^t$ for
the $i$th standard row,

$$
\|w-e_i^t\|_1\le r\|w\|_1,\qquad
r=\epsilon+\frac{2\delta}{1-\delta}<\frac12.
$$

In particular $\|w\|_1\le1/(1-r)$, so the row error satisfies

$$
\|\sigma-V_{i,*}\|_1\le\eta=\frac{r}{1-r}\,2N|X|_{\max}.
$$

**Consequences.** We check $\eta|E|_{\max}<1/4$ and verify that all
proposed images of $\rho$ have real part greater than 1 in the first
block and less than $-1$ in the second. This certifies the assignment
to real places of $K$. For all columns the absolute error in each
complex value is at most $\eta|P|_{\max}<2^{-87}$. The proposed real
and imaginary parts have absolute value below 2,048. For $x_2$ the
error in the sum of squared absolute values is bounded by
$514(2\cdot4096\,z+z^2)$ for $z=\eta|P|_{\max}$. We recover

$$
\mathrm{Tr}_{M/K}(x_2)=-74-79\rho,\qquad
10175660.1245<T_2(x_2)<10175660.1246 .
$$

As [negative controls](../results/height/relative514/pairs/negative.log)
we ran the checker on two separate copies of `places.bin`.
Adding 1 to the first entry of the matrix $X$ failed the
inverse test. Negating its first row preserved the trace and eigenvector
tests but failed normalization at 1. The [replay instructions](pairs.md#replaying-the-checks)
use the original inputs.
