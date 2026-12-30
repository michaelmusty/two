# A bound for the absolute reduced polynomial

For the degree-514 root field $M$ of [Theorem B](../../../writeup/explicit-field/opening.md),
[D220](canonical220.md) gives **at most 752 bits** in absolute value
for every coefficient of the absolute `polredabs` polynomial.
It uses the projection and coefficient argument here, replacing
the elementary bound of 3,190 below by 2,920. We retain the
777-bit calculation to document the earlier experiments. Finding
the polynomial and certifying that it is canonical remain open.

[PARI's definition](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html#polredabs)
first minimizes

$$
T_2(\alpha)=\sum_{\sigma:M\hookrightarrow\mathbf C}|\sigma(\alpha)|^2
$$

over algebraic integers generating $M$ over $\mathbf Q$. Both members
of a complex pair count. Ties are settled by the absolute polynomial
discriminant and then PARI's coefficient ordering. The bound below
holds for every minimizer before breaking ties. In this field
[only sign remains](canonical220.md#what-remains-of-the-tie-breaking).

## Which elements generate the field?

Put $\rho=\sqrt{2}$ and $K=\mathbf Q(\rho)$. The
[Frobenius calculation at 31](../../../writeup/explicit-field/opening.md#22-what-the-prime-31-tells-us)
gives a 257-cycle on each of the two sets of roots above the embeddings
of $K$, fixing the other set pointwise. A block for the Galois action
that meets both sets is fixed by each cycle, since each fixes a point
of the block. It must therefore be the entire set of roots. Inside
either set a block has size 1 or 257, since 257 is prime.

Intermediate fields correspond to blocks containing a chosen root.
Thus $K$ is the only proper intermediate field other than $\mathbf Q$.
Every $\alpha\in\mathcal O_M$ outside $K$ is a primitive generator.

## A bound for the minimum

Apply the [relative Hunter bound of Godwin and Martinet](https://research.vu.nl/ws/portalfiles/portal/367784086/Thesis_CasperPutz.pdf#page=121)
(Theorem 3.42). [Martinet's preface](https://jamartin.perso.math.cnrs.fr/AlgNT/dpp8384.pdf#page=1)
credits Godwin for the relative argument. Here are the details for $M/K$.

In the Euclidean metric given by $T_2$, the covolume of $\mathcal O_M$
is $\sqrt{2^{2913}}$. The plane of $K$ meets this lattice in
$\mathcal O_K$, with orthogonal basis $1,\rho$ of squared lengths
514 and 1028. Orthogonal projection away from this plane gives a
rank-512 lattice of covolume

$$
V=\frac{\sqrt{2^{2913}}}{514\sqrt{2}}=\frac{2^{1455}}{257}.
$$

By [Blichfeldt's upper bound for the Hermite constant, equation (2)](https://www.cs.mcgill.ca/~chang/pub/WenCW19.pdf#page=2),
some nonzero projection has squared length at most

$$
\gamma_{512} V^{1/256}
\le \frac{2}{\pi}(257!\,V)^{1/256}
=\frac{2}{\pi}(256!\,2^{1455})^{1/256}.
$$

Any integral lift $\alpha$ has component in the plane equal to
$\mathrm{Tr}_{M/K}(\alpha)/257=(u+v\rho)/257$. Subtracting an element
of $\mathcal O_K$ centers both integers $u,v$ in $[-128,128]$.
This is the unique closest lift because 257 is odd. Its component
in the plane contributes $2(u^2+2v^2)/257$ to $T_2$.
The lift generates $M$ since its projection is nonzero. Hence

$$
\min T_2\le
\frac{2}{\pi}(256!\,2^{1455})^{1/256}+\frac{6\cdot128^2}{257}<3509.
$$

## A sharper bound by changing the metric on the subfield

Keep the metric on the orthogonal complement of the plane of $K$.
In that plane keep $1,\rho$ orthogonal and increase both squared
lengths to $D=3190$. This only increases lengths. The new covolume
of $\mathcal O_M$ is $VD$ since the area in the plane is now $D$.
Every nonzero element of $\mathcal O_K$ has new squared length at
least $D$. Apply the same Blichfeldt bound in dimension 514. Some
nonzero algebraic integer has new squared length at most

$$
\frac{2}{\pi}(258!\,VD)^{1/257}<D.
$$

It must lie outside $K$, hence generate $M$, and its original
$T_2$ is at most its new squared length. Thus **the minimum is below
3190**. This argument requires no computation of a basis of $M$.

## From the minimum to the coefficients

Every minimizer is already centered, since translating by an element
of $\mathcal O_K$ preserves primitivity. In particular its absolute
trace $t=2u$ satisfies $|t|\le256$. Write $P$ for its minimal polynomial.
For $|z|=1$, apply the arithmetic-geometric mean inequality to the
514 numbers $|z-\sigma(\alpha)|^2$. This gives

$$
|P(z)|\le
\left(\frac{514+T_2(\alpha)-t(z+z^{-1})}{514}\right)^{257}.
$$

By Cauchy's integral formula each coefficient is bounded in absolute
value by the mean of $|P|$ on the unit circle. The mean of the right
side is its constant Laurent coefficient. Odd powers of $z+z^{-1}$
contribute zero. The resulting bound is

$$
\frac{1}{514^{257}}\sum_{j=0}^{128}
\binom{257}{2j}3704^{257-2j}256^{2j}\binom{2j}{j}<2^{777}.
$$

These strict numerical inequalities follow by integer arithmetic and
$\pi>3.14159$.

```python
from math import comb, factorial

A = factorial(256) * 2**1455
B = 3509 * 257 - 6 * 128**2
assert A * (200000 * 257)**256 < (314159 * B)**256
assert 258 * A * 200000**257 < 314159**257 * 3190**256
total = sum(comb(257, 2*j) * 3704**(257-2*j) * 256**(2*j) * comb(2*j, j)
            for j in range(129))
assert total < 514**257 * 2**777
```

## Comparison with the first BKZ-60 equation

The [BKZ-60 generator](../reduce/results/bkz60/reduced_map.json)
has relative trace $969-734\rho$. Subtracting $4-3\rho$ centers it
at $-59+37\rho$ and lowers $T_2$ by exactly

$$
\frac{2}{257}\left(969^2+2\cdot734^2-59^2-2\cdot37^2\right)=15644.
$$

Yet replacing $g(X)$ by $g(X+4-3\rho)$ and taking its norm increases
the maximum coefficient length from 3,439 to 3,440 bits. This illustrates
why a search ranked by coefficient size can miss an improvement in $T_2$.
Even the original BKZ-60 constant term alone has 3,439 bits, so the
geometric mean of the conjugate magnitudes exceeds 103. For a minimizer
the root mean square is below $\sqrt{3190/514}<2.492$.
