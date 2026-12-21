# Certifying the root labels and comparing all 44 traces

20 December 2026. D198. The statements about characteristic zero here
use the [D196 group proof](group-d196.md). The residue computations
can be checked separately.

## 1. Recovering the projective line from the ratios

Label the 257 roots at 673 as in [D194](cross-ratios-d194.md#2-a-prediction-from-the-labels-at-673).
Use the projective representatives $e_i$ and cubic character $\chi$
of [D195](character-d195.md). By the identity of D196, all nonzero
ratios of the form

$$
 \frac{P_{iu}P_{jv}}{P_{iv}P_{ju}},
 \qquad P_{ij}=P(\alpha_i,\alpha_j)
$$

for distinct indices are then cube roots of unity. Reduction at
$\sqrt2=283,\omega=255$ is injective on these three values.

The [label check](../pivot/theta/labels198.py) evaluates the normalized
pair polynomial $q$ from D195 at all pairs of labeled roots modulo 673.
For clarity, let $W=(\alpha_i^j)$, $V=WJ^{-1}$, $U=(BJ)^{-1}$ and
$R=B^{-1}$, with $J$ as in D195. The equality $B=V^t V$ holds in
this residue field as checked by the D191 Gram computation. More
generally the change of basis only needs $VFV^{-1}=\mathrm{diag}(\alpha_i)$,
$V e_0=\mathbf 1$ and $F^t B=BF$ for $F=4B^{-1}C$. These imply
$V^{-t}BV^{-1}$ is invertible diagonal, say $\mathrm{diag}(\lambda_i)$.
At a root

$$
 G(\alpha_i)=d f'(\alpha_i)V^{-1}e_i^{\mathrm{std}}
          =d f'(\alpha_i)\lambda_i R V_i^t ,
$$

where $V_i$ is the $`i`$th row. As $WU=VR$, evaluating $UTU^t$ instead
of $P$ changes the entries only by nonzero row and column factors,
harmless in every displayed ratio. This also applies at the other
good primes used below.

The [computation](../pivot/results/theta_d198/labels.json) checks all
32,896 unordered off-diagonal entries are nonzero. Set
$H_{ij}=q_{ij}/\chi(\det(e_i,e_j))$ there. For the 32,640 pairs avoiding
0 it verifies

$$
H_{i0}H_{j0}H_{12}=H_{10}H_{20}H_{ij}.
$$

This gives $H_{ij}=C b_i b_j$ everywhere off the diagonal, by taking
$C=H_{12}/(H_{10}H_{20})$, $b_i=H_{i0}$ for $i\ne0$ and $b_0=1/C$.
It follows that every ratio in characteristic zero equals

$$
 \chi\left(
 \frac{\det(e_i,e_u)\det(e_j,e_v)}{\det(e_i,e_v)\det(e_j,e_u)}
 \right).
$$

## 2. The full stabilizer of the colors

The permutations preserving these ordered four-point values contain
the standard $`S=\mathrm{PGL}_2(256)`$ and fourth powering. They cannot
contain $`A_{257}`$ by the nontrivial ratio. Apply
[Jones, Theorem 1.2(3)](https://arxiv.org/pdf/1209.5169#page=2)
to this stabilizer. It is primitive and contains a 255-cycle with
two fixed points. It lies in a conjugate of the semilinear group.
The image of $S$ in that group's cyclic quotient is trivial by
simplicity, and equality of orders identifies the two simple
subgroups. Thus the stabilizer normalizes the standard $S$.

For an elementary description of this normalizer first compose with
$S$ to fix $\infty,0,1$. A permutation normalizing $S$ and fixing
these three points normalizes the translations, the unique Sylow
2-subgroup of the affine stabilizer of infinity, and normalizes
multiplication by nonzero scalars, the stabilizer of zero and
infinity. Evaluating the conjugated maps at 0 and 1 respectively
proves additivity and multiplicativity. Thus this permutation is a
field automorphism. Exactly the even powers of squaring fix the
three colors because some ratio is primitive. The stabilizer is
$S\rtimes C_4$ in the **specified labeling**.

The group over $K$ acts through this stabilizer by disjointness from
$K(\omega)$ and equation (1) of D196. The group orders agree. In
particular the 15 quartic sums now descend to $K$. Their integral
coordinates follow from the uniqueness calculation of D194. The
4,112 sublines are also Galois stable as a family. These are
consequences of the cubic relation, independent of any proposed
geometric interpretation of the labels.

## 3. Extracting Frobenius traces from one orbit

Use the primes of the [order survey](field-d193.md#1-the-two-polynomials)
and the prescribed prime of $K$ from each generator as in
[D194](cross-ratios-d194.md#1-comparing-orders-at-22-rational-primes).
Let $d$ be the residue degree over that prime for the chosen prime
of the real cyclotomic field. The $`d`$th power of Frobenius is in $S$.
At 7 its two orders are 3 and 2, forcing traces 1 and 0, respectively.
In the other cases the order $n$ is 17, 51, 85, 255 or 257.
Choose a degree-$`n`$ irreducible factor of $f$ over the prime field.
All these $n$ are coprime to $d$. Let $x_j=x_0^{p^{dj}}$ be the
conjugates of its root. On this ordered cycle evaluate the colors

$$
 \frac{q(x_0,x_j)q(x_1,x_{j+1})}
      {q(x_0,x_{j+1})q(x_1,x_j)},\qquad 2\le j\le n-2 .
$$

The [trace calculation](../pivot/theta/traces198.py) uses
$\mathbf F_p[\omega]/(\omega^2+\omega+1)$ in the sense of a formal
quadratic algebra, retaining both coordinates also when it splits.
Frobenius on the roots acts on the variable in the degree-$`n`$ factor,
leaving the formal coefficient fixed. The denominator pair is checked
nonzero, and matching a power of $\omega$ by cross multiplication
determines the color uniquely. A nonzero denominator in one field
component suffices since every difference between distinct cube
roots is a unit. The colors are the same in either embedding by the
characteristic-zero identity.

For the split torus try steps prime to $n$ in the cyclic orbit of an
element of order $n$ in $\mathbf F_{256}^\times$. The square of its
determinant-one trace is the multiplier plus its inverse. For the
nonsplit torus try steps on a 257-cycle of $x\mapsto1/(x+t)$,
using the trace recurrence in D194. These cover all cases. In the
split case scaling moves the starting point to 1. In the nonsplit
case the norm-one torus is cyclic and regular on the 257 points.
Conjugating a torus preserves the colors. Stop as soon as all
remaining steps give the same minimal polynomial over $\mathbf F_2$.

### Two changes of basis

At $(47,\sqrt2-7)$ and $(223,\sqrt2-15)$ the matrix $B$ is singular
on reduction. In each case the kernel has dimension one. Choose its
recorded lift $v$ with unit entry at index 1, counting from 0.
Replace column 1 of the identity by $v/p$ to give a change of basis
$D$. This fixes $e_0$. For $A=B,C$ and the two coordinates of $T$
over $K$, the program checks $Av=0\bmod p$ and $v^t A v=0\bmod p^2$.
Thus $D^t A D$ is integral locally and reduction can be computed
with three digits. The new Gram matrix is invertible. Indeed
$J'=D^{-1}J$, $U'=UD^{-t}$, so $U'T'U'^t=UTU^t$ in the local
field. The substitution does not change any ratio.

## 4. Comparison

The [44 determinations](../pivot/results/theta_d198/traces.json)
at 22 rational primes agree with the predicted trace minimal
polynomials, with b at every chosen place and a at its conjugate.
The 28 comparisons of D194 are included and agree. The largest
number of colors needed was 13. The inputs for comparison are the
[original Hecke survey](../pivot/results/frobenius_order_scan_raw.txt)
and the two factors at 31. See [Dembélé's paper](https://arxiv.org/pdf/0811.4379#page=4)
and the [computed constituent table](../data/computed/constituents.json).

The comparison is up to coefficient-field automorphism at each
place. It is finite evidence for the identification. The [global
modularity requirement](cross-ratios-d194.md#5-what-would-identify-the-field)
remains separate.
