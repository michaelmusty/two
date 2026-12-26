# Rigidity of the curve under a fixed endomorphism

26 December 2026. D219. Proof draft for [issue 2](https://github.com/michaelmusty/two/issues/2).

At 31 there is **at most one** marked lift of the genus-64 curve
to $\mathbf Z/961$ on whose Jacobian the endomorphism $T$ below
lifts. The marking identifies the special fibre with the given
curve. We count lifts up to isomorphism respecting that marking.
The calculation leaves open whether the equations we have give
such a lift, or whether any such lift exists.

## The special endomorphism

Work with the smooth cubic cover $\pi:Y\to C$ of
[D181](good-reduction-proof-d181.md) over $k=\mathbf F_p$, for
$p=31$ or $97$. Write $J=J_Y$, $q:J\to B=J/\pi^*J_C$ and
$W=q^*H^0(B,\Omega^1_B)$. These 48 trace-free differentials are
given explicitly in [D213](cartier-d213.md). On $J$ put

$$
P=[3]-\pi^*\mathrm{Nm}_\pi,\qquad T=P(\Phi+V),
$$

where $\Phi$ and $V$ are Frobenius and Verschiebung. Pullback
and norm are adjoint for the canonical polarizations, and
$\Phi$ and $V$ are adjoint to each other. The two factors commute
since $P$ is defined over $k$. Thus $T$ is Rosati self-adjoint.
On $W$, pullback by $T$ is $3H$, where $H$ is the Cartier matrix
in D213 by [D215, section 1](lift-d215.md#1-proof-of-the-criterion).

This choice lets us test the endomorphism of the quotient using
deformations of the **whole curve**. For a lifted cover with its
quotient, $P$ kills $\pi^*J_C$ and factors as $j q$ with
$j:B\to J$. If $\Phi_B+V_B$ lifts to $b$ on the quotient then
$j b q$ lifts $T$, by functoriality on the special fibre. The same
implication holds with denominators prime to $p$ after clearing
them by a unit.

## The tangent calculation

More generally fix a Rosati self-adjoint endomorphism of $J$
preserving $W$ on pullback, with action $cM$ there for $c\in k^\times$.
Consider a marked deformation of $Y$ over $k[\epsilon]/(\epsilon^2)$
carrying a lift of this endomorphism on its Jacobian. Its tangent
class is a functional $\mu$ on $H^0(Y,\omega_Y^{\otimes 2})$
by Serre duality. The corresponding bilinear form on differentials
of $J$ is $(x,y)\mapsto\mu(xy)$ by
[Landesman, Theorem 4.3](https://arxiv.org/pdf/1911.02187#page=5).

Indeed the Kodaira–Spencer map of the Jacobian goes from invariant
differentials to $H^1(J,\mathcal O_J)$. It commutes with pullback
by a lifted endomorphism by naturality of the connecting map for
the cotangent sequence restricted to the special fibre. Under
the principal polarization the action on the target is dual to
pullback by the Rosati adjoint. Self-adjointness and cancellation
of $c$ therefore give

$$
\mu\big(x(My)-y(Mx)\big)=0\qquad (x,y\in W).
$$

For every row of the table below these products span the whole
space of bicanonical sections. Hence $\mu=0$. The calculation uses
only the indicated action on $W$.

| $p$ | $M$ on $W$ | Rank | Nonzero minor of size 189 |
|---:|:---|---:|---:|
| 31 | [Cartier](../pivot/results/theta_d213/cartier31.json) | 189 | [22](../pivot/results/theta_d219/rank31.json) |
| 31 | [Predicted sextic action](../pivot/results/theta_d215/target.json) | 189 | [2](../pivot/results/theta_d219/rank31.json) |
| 97 | [Cartier](../pivot/results/theta_d213/cartier97.json) | 189 | [80](../pivot/results/theta_d219/rank97.json) |

For the second row we verify the polynomial in $H$ specified by
[D215](lift-d215.md#2-the-rational-target). Applying any integral
lift of that polynomial to $\Phi+V$, then composing with $P$,
gives an example with $c=3$ **on the special fibre**. Agreement on
differentials alone does not identify two special endomorphisms.
The uniqueness statement applies separately to each fixed one.
The calculation at 97 makes no prediction about which endomorphisms
lift there.

## Comparing two lifts modulo the square of the prime

Let $R=\mathbf Z/p^2$. Given two compatible marked lifts of $Y$
with lifts of the **same** special endomorphism, glue them along
$Y$ over $D=R\times_k R$. On affine opens this takes fibre products
of flat algebras, with flatness and recovery of both restrictions by
[Stacks, Lemma 15.6.8](https://stacks.math.columbia.edu/tag/0D2G).
These glue since localization commutes with the construction.
The resulting proper curve is smooth by flatness and the smooth
special fibre. Its Jacobian restricts to both Jacobians by base
change. The two endomorphisms glue on it by the same fibre product
description of the structure sheaf. Base change along

$$
D\longrightarrow k[\epsilon]/(\epsilon^2),\qquad
(a,b)\longmapsto \bar a+\epsilon\,\overline{(b-a)/p}
$$

therefore gives a deformation to which the tangent calculation
applies. Its class is the difference of the two marked lifts.
To see this, choose local identifications of the two smooth lifts
reducing to the identity. On overlaps the discrepancy is the
identity plus $p$ times a derivation of the special fibre. The
displayed map takes these discrepancies to the identity plus
$\epsilon$ times the same derivations. Vanishing of the class
lets us correct the local identifications by derivations so that
they glue. This proves uniqueness of the marked curve lift.

## Checking the ranks

The [script](../pivot/theta/rigidity219.py) uses the second base
point in `POINTS[p]` of [D213](../pivot/theta/cartier213.py), with
$X_{16}=1$, parameter $s=X_{15}-X_{15}(P_0)$ and cubic coordinate
$z=29$ at 31 or $78$ at 97. It solves the cubic to order 253,
checking that $\ell f'(z)$ is a unit. The D213 basis has the form

$$
\frac{(U_i+V_i z)\omega_{16}}{\ell f'(z)} .
$$

The common factor is a local generator, so we use the numerators
in the products. With the D213 row convention the images under
$M$ are the rows of $M$ times the matrix of series. Each product
gives 253 coefficients starting in degree zero. A nonzero section
of $2K_Y$ has degree 252 and cannot vanish to order 253.
Riemann–Roch gives $3g-3=189$ independent sections in total.

The records give zero-based rows and columns of a minor of the
$1128\times253$ matrix, with pairs $i<j$ ordered first by $j$
then by $i$. The digest uses one byte per residue in row order.
The [second check](../pivot/theta/test_219.py) keeps $1,z,z^2$
formal over the **first** base point. Their coefficients have
weights 12, 10 and 8 on $C$, respectively. Since $\deg K_C=30$,
361 terms suffice even in weight 12. The same 189 products stay
independent. A scalar gives zero constraints and adding the
identity to $H$ preserves all entries. See the
[replay instructions](../pivot/theta/README.md#d219).

## What remains

For [D215](lift-d215.md) the next calculation is the obstruction
on the **given** lift modulo 961. The ranks determine the linear
part as we vary the curve. They supply no value of that obstruction
at the given model. Even vanishing modulo 961 would leave higher
lifts to check.

There is also a limit to the direct use of this idea for
[issue 3](https://github.com/michaelmusty/two/issues/3). Under the
hypothesis of [D212](tate-d212.md), the residual scalars preserve
each line. In the two axes of that calculation they act by
$(c,c^{16})$. In the description
$\{zv+s z^{16}w':z\in k'\}$ this replaces $z$ by $cz$, and the
line at infinity is preserved too. For $c\ne0$ this permutes the
255 nonzero terms of a complete line sum. It leaves the generator
unchanged. A new invariant would need additional information.
The [earlier quadratic tests](../pivot/height/line-pairs.md) bound
the specific recovered same-line products considered there.
