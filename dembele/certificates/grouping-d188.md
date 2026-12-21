# A candidate partition and its local polynomial (D188)

15 December 2026. Among the 136 possible scalar actions from the
[Weil pairing](weil-y-d186.md), **only the two slopes 132 and 203**
pass the bounded quadratic reconstruction below. A second statistic
computed from scalar multiplication selects the same pair. Both tests
reuse the [D187 data](trace-d187.md) at the single prime 673.
The [degree-257 polynomial](../pivot/results/theta_d188/local257.json)
is computed modulo $673^{213}$. Only its first two coefficients after
the leading 1 have candidates over $\mathbf Q(\sqrt 2)$.
The global Hecke action, the polynomial over a number field and the
identification with Dembélé's field remain open.

## A scale from point sums

Keep $S_k,L_k$ as in D187 and fix the root $\rho$ of $x^2-2$ with
$\rho\equiv283\bmod 673$. Write $d$ for the primitive rational
denominator of the first-trace candidate. Its factorization is

$$
d=2^{19}3^{24}(7\cdot701\cdot2459\cdot14423\cdot1783867\cdot5620469)^4.
$$

The [D187 search](../pivot/results/theta_d187/recognition.json)
had no success for the higher moments, including with scale $d^2$ for
squares. A trace can cancel powers of two. To measure the effect,
first use the sum of squares $S_2$ of all **individual** values,
which is independent of the partition.

For training modulus $m=673^n$, [the Sage search](../pivot/theta/recognition188.py)
uses LLL on the rows

$$
(m,0,0),\qquad(-\rho,1,0),\qquad (d^2 S_2\bmod m,0,d^2).
$$

The last coordinate allows an unknown multiple of $d^2$. After removing
the common gcd, the denominator found is $2^{16}d^2$. Write $D=256d$
for the resulting scale, distinct from the base divisor in D186.
Freeze $D^2$ and try the 136 line-square sums $L_2$. The free-multiple
and fixed-scale searches agree. Each search trains on 180, 197 and 205
digits in turn and checks all 213. These runs share their input.
The scale and the choice of subfield were informed by the same data.

| Sum | Residue at 673 | Primitive denominator | Largest numerator coordinate in bits |
| --- | ---: | ---: | ---: |
| $S_1$ | 401 | $d$ | 395 |
| $S_2$ | 626 | $D^2$ | 802 |
| $L_2$ for $(132,203)$ | 631 | $D^2$ | 802 |
| Order-17 sum below for $(132,203)$ | 430 | $D^2/16$ | 791 |

The [Sage output](../pivot/results/theta_d188/lattice.json) and
[integer reconstruction](../pivot/results/theta_d188/recognition.json)
give exact integer pairs in the basis $(1,\sqrt 2)$ with positive
denominator. Both $S_3$ and all 136 values of $L_3$ missed in the
nearest-plane search at scale $D^3$. At this precision that search
has no useful exclusion bound for the expected cubic sizes.

## What the uniqueness test proves

[verify188.py](../pivot/theta/verify188.py) exhausts the following
specific search without lattice software. Given $z$ and a prescribed
positive denominator $q$, require

$$
r+s\rho\equiv qz\pmod {673^{213}},\qquad |r|,|s|<H=2^{820}.
$$

The bound applies **before** removal of common factors. It is a
working range chosen after measuring the square sums. No global
height theorem for these values is assumed.

In $\mathbf Z[\sqrt 2]$, $-31+12\sqrt 2$ has norm 673 and reduces to
zero at the chosen root. Multiply its $`n`$th power by units to balance
the two real sizes. For the result $\beta=a+b\sqrt 2$, the code checks
$|a^2-2b^2|=m$, $b$ invertible modulo $m$ and $-a/b\equiv\rho\bmod m$.
The principal ideal $(\beta)$ lies in the kernel of evaluation modulo
$m$ and has the same index $m$, hence equals the kernel.

Put $w=qz\bmod m$. Any solution forces $(w-r-s\sqrt 2)/\beta$ to have
integral coordinates. These must be the nearest integers to the two
coordinates of $w/\beta$, because the code checks

$$
2H(|a|+2|b|)<m.
$$

Indeed the errors have numerators $ar-2bs$ and $as-br$ over the signed
norm. Rounding determines the only possible pair. Check the box and
the full congruence afterwards. This also shows that $2^{16}d^2$ is
the first scale $2^j d^2$, $j\ge0$, that passes for $S_2$ in this box.

For $q=D^2$ the sole solution among the 136 line sums belongs to
$(132,203)$. The conclusion is conditional on this field, scale, size
and candidate set. It does not prove that a Galois-stable partition
exists or that its moments would satisfy these conditions.

## Cross-check using scalar multiplication

Let $e=(1,132)$ and $f=(1,203)$ in the script-12 coordinates, and
$\gamma$ the generator with mask 156. For each pair, using its own
$e,f$, define

$$
 A_j(xe+yf)=\gamma^j x e+\gamma^{16j}y f,\qquad
 C_j=\sum_{T\ne0} U_T U_{A_jT}.
$$

Changing variables gives $C_j=C_{-j}$, while $C_0=S_2$ and
$\sum_{j\bmod255} C_j=L_2$. The last identity enumerates the
ordered pairs of nonzero points on a common line.

[correlations188.py](../pivot/theta/correlations188.py) works directly
with these maps in the original two coordinates. They commute with
673-Frobenius. Use the 3,855 representatives, substitute the image
of each representative and take the trace of the product. In the
basis of powers of $x$ with $x^{17}+x+131=0$, the nonzero power sums
in degrees 0 through 32 occur at $0,16,17,32$ and are
$17,-16,-2227,16$. This gives the bilinear form used in the code.

For **every** pair compute $\sum_{i=0}^7 C_{15\cdot2^i}$, one
doubling orbit of scalars of order 17. Inversion halves the work.
Applying the same bounded test to [all 136 sums](../pivot/results/theta_d188/order17.json)
again gives only $(132,203)$. This is a different statistic from the
full line square. It is a summand of that square and uses the same
data, so its agreement is a cross-check.

For the selected pair the [255 correlations](../pivot/results/theta_d188/offsets.json)
recover both square sums at all 213 digits. Sum them over orbits of
multiplication by $h$ on the offsets. The counts include inverse
orbits, which give the same sum.

| $h$ | Orbits passing at $D^2$ | Distinct reconstructed values |
| ---: | ---: | ---: |
| 2 | 35 / 35 | 20 |
| 4 | 69 / 69 | 38 |
| 16 | 7 / 135 | 4 |
| 1 | 7 / 255 | 4 |

For $h=16$ and $h=1$ the passing offsets are exactly
$0,51,85,102,153,170,204$. These have scalar orders 1, 3 or 5.
For these orders multiplication by 4 acts by identity or inversion.
The pattern is consistent with the order-four action anticipated in
[the step 4 notes, §3](../pivot/step4_design_notes.md). The table
counts successful reconstructions and does not determine a Galois group.

## Local polynomial

[polynomial188.py](../pivot/theta/polynomial188.py) constructs

$$
 P(Z)=\prod_{\ell}\left(Z-\sum_{0\ne T\in\ell}U_T\right)
 \quad\bmod 673^{213}.
$$

For each representative with both coordinates nonzero in the eigenbasis,
put $s=\log_\gamma y-16\log_\gamma x\bmod255$. Frobenius changes
$s$ by $-15\log_\gamma t$. Rotate to the unique exponent $s\bmod15$
between 0 and 14. Sum the vectors needing the same rotation before
applying Frobenius. Each of the 15 free representatives contains every
nonzero first coordinate once. Each axis uses traces of 15 point orbits.

Newton identities give the degree-17 norm factor of each free line.
Direct substitution checks the 15 roots, and multiplying the 17 factors
gives all 258 coefficients in ascending order in
[local257.json](../pivot/results/theta_d188/local257.json).
Modulo 673 the fixed roots are 434 and 538. The other 15 factors are
distinct irreducibles of degree 17. The code verifies irreducibility
of the ambient degree-17 polynomial and checks that the other roots
lie outside the prime field. Since 17 is prime, each has degree 17.
The polynomial begins $Z^{257}+272Z^{256}+671Z^{255}+595Z^{254}$
modulo 673. Its first three Newton sums agree with D187 at full
precision, including $L_3\equiv346\bmod673$.

The candidates for the next two coefficients after 1 are $-S_1$ and
$(S_1^2-L_2)/2$. The latter has a primitive denominator of **$2D^2$**
and a largest numerator coordinate of 805 bits. If these candidates
are correct, $D$ cannot make every line sum an algebraic integer.
Otherwise the second elementary symmetric function of the scaled
roots would lie in $\mathbf Z[\sqrt 2]$, contrary to that denominator.
Do not assume $D^k$ clears the moments of higher degree.

## Next precision decision

The [trace matrix method](theta-proposal-d186.md) has rank 257 at 673
for this pair. The available columns need moments through degree seven.
As a planning estimate only, 405 bits per degree and two coordinates
would need about $2\cdot7\cdot405/\log_2(673)\simeq604$ training
digits with a fixed denominator, before guard digits and validation.
The actual size and dyadic scale of higher moments remain unknown.
First benchmark a few higher-precision records against their 213-digit
reductions, using the archived 852-digit model if compatible. Keep
any full production decision separate. The previous Laurent values
cannot replace these normalized evaluations.

[Offline commands and tests](../pivot/theta/README.md) include
a separate evaluation of all offsets and order-17 sums from D186
residues, and direct multiplication of 257 linear factors modulo 673.
