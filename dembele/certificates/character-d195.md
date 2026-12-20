# How to find a cubic identity on the 257 roots

20 December 2026. D195. The [bounded group test](group-d196.md) uses
the output of this computation as explicit integers. Its proof can
be checked independently of the search in this note.

## 1. Why use pairs?

Write $k=\mathbf F_{256}$, $K=\mathbf Q(\sqrt 2)$, and let $\omega$
be a primitive cube root of unity. In the [proposed coordinates](quadratic-d190.md)
let $e_i=(1,i)$ for $i\in k$ and $e_\infty=(0,1)$. Pick
$\chi:k^\times\to\langle\omega\rangle$ sending the generator with
mask 156 to $\omega$. This character is unchanged by fourth powering.
With $s$ from [D193](field-d193.md), define

$$
 w_i=s\sum_{\lambda\in k^\times}\chi(\lambda)u_{\lambda e_i},
 \qquad a_i=w_i^3,\qquad
 q_{ij}=\chi(\det(e_i,e_j))w_iw_j\quad(i\ne j),\qquad q_{ii}=0.
$$

Here $u$ denotes the normalized Weil value. Changing the representative
of a line multiplies $w_i$ by an inverse cubic character. The two
factors in $q_{ij}$ cancel this change. The proposed semilinear
action, with determinant in the cube subgroup and field automorphism
a power of fourth powering, predicts equivariance over $K(\omega)$.
We use this prediction only to search for coefficients.

The off-diagonal identity $q_{ij}^3=a_i a_j$ is automatic for these
local values. The key is that
$$
 \frac{q_{\infty,1}q_{0,156}}{q_{\infty,156}q_{0,1}}=\omega .
$$
A global equivariant pair of functions satisfying both properties
excludes the alternating group by [D196, section 1](group-d196.md#1-the-group-test).
This only requires functions on pairs of roots. The previous
[cross-ratio sums](cross-ratios-d194.md) used four at once.

## 2. A first test at 512 digits

The [character computation](../pivot/theta/cubic195.py) splits each
of the 17 representative lines into three classes of 85 nonzero
vectors. Frobenius has order 17 and its scalar factors are cubes.
The class sums recover the direct D191 line sums. The two images of
$\omega$ at 673 are 255 and 417. For both images all 257 character
sums are units modulo 673. Compute the following nine quantities for
the scaled roots $\alpha_i$ of $f$.

* $\sum_i a_i\alpha_i^j$ for $0\le j\le2$.
* $\sum_{i,l}q_{il}\alpha_i^j\alpha_l^h$ for $0\le j\le h$ and $j+h\le3$.

Separating the two images of $\omega$ gives two residues for each
sum. For each residue recover a candidate in $\mathbf Z[\sqrt2]$
at 480 digits and again at 496 digits, checking both against all 512
digits. The [nine fits](../pivot/results/theta_d195/moments.json)
have at most 2,025 bits per coordinate.

## 3. Expressing the pair matrix in the quadratic basis

Use the integral symmetric matrices $B,C$ of [D191](production-d191.md)
with its own scaling $s/4$. Let $V$ have one row per root and columns
the scaled quadratic functions, starting with 1 and $\alpha/4$.
The proposed values give
$$
 B=V^t V,\qquad 4C=V^t\operatorname{diag}(\alpha_i)V.
$$
Let $F=4B^{-1}C$, $J=(e_0,Fe_0,\ldots,F^{256}e_0)$ with $e_0$ the
first basis vector, and $W=(\alpha_i^j)_{i,j}$. Then $V=WJ^{-1}$.
The [basis computation](../pivot/theta/basis195.py) recovers the exact
D191 matrices, checks the hash bound to the polynomial, and uses
Newton iteration on $f$ to lift the roots to 576 digits. All 17
representative equations are checked. The program checks the matrix
changes at this precision. Nothing here requires new geometric lifts.

Form $c=V^t a$ first, at the original 512 digits. All [257 entries](../pivot/results/theta_d195/cubics.json)
fit with at most 2,021 bits per coordinate. Evaluate $a=VB^{-1}c$
at 576 digits, lift the unit cube roots $w_i$ in the branches already
chosen, and check the cubes again. This provides the extra precision
needed for the six factors in $T=V^t q V$. Store Frobenius-equivariant
vectors using two fixed components and fifteen components in the
degree-17 algebra. The [pair calculation](../pivot/theta/pairs195.py)
implements the determinant character on these coordinates by summing
Frobenius matrices with weights $1,\omega,\omega^2$. The trace form
converts the operator into a symmetric matrix. Multiply on both sides
by the scaled functions $w_i V_{ij}$.

All [33,153 upper triangular entries](../pivot/results/theta_d195/pairs.json)
of $T$ fit at 544 and 560 digits with agreement through 576 digits.
The maximum coordinate length was 2,423 bits. The [binary data](../pivot/results/theta_d195/pairs.bin)
are ordered by row, four signed little-endian 303-byte integers per
entry in the basis $1,\sqrt2,\omega,\sqrt2\omega$. The overlapping
checks at one prime provide candidates.

## 4. A separate test

At the five primes 31, 97, 193, 313 and 673, use both roots of 2 and
both primitive cube roots of unity. Work in the polynomial basis with
$U=(BJ)^{-1}$, so $Uc$ is the coefficient vector of the candidate for
$a$ and $UTU^t$ is the coefficient matrix of the candidate for $q$.
The [check](../pivot/theta/check195.py) cubes the latter by univariate
encoding with stride 770. It checks the diagonal and reduces
$(X-Y)(q^3-a(X)a(Y))$ modulo $f(X),f(Y)$. Matrix products use integer
entries below $2^{53}$ between reductions, with exact finite field
inversion and polynomial arithmetic. All [20 tests](../pivot/results/theta_d195/checks.json)
passed. A perturbation of the constant coefficient fails. The four
roots recorded at 673 exhibit a nontrivial ratio in both embeddings
of $\omega$. These checks motivate the bounded calculation of D196.
