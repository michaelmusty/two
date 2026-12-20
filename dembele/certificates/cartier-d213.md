# Cartier on the explicit cubic at 31 and 97

20 December 2026. D213. Proof draft. Use the smooth curves of
[D181](good-reduction-proof-d181.md), the cubic $\pi:Y\to C$ and
$B=J_Y/\pi^*J_C$. We compute from their equations, without a
modular interpretation or an endomorphism hypothesis.

**Result.** At both primes $B$ is ordinary. For the characteristic
polynomial $P_p$ of arithmetic Frobenius on a rational Tate module
at a different prime, we get
$$
             P_p(X)\equiv X^{48}h_p(X)\pmod p .
$$
The monic polynomial $h_p$ is squarefree and coprime to $X$.

| $p$ | Irreducible degrees of $h_p$ | $h_p(0)$ | $[X^{47}]h_p$ | Record |
|---:|:---|---:|---:|:---|
| 31 | 16, 32 | 3 | 18 | [31](../pivot/results/theta_d213/cartier31.json) |
| 97 | eight copies of 6 | 66 | 50 | [97](../pivot/results/theta_d213/cartier97.json) |

All 49 coefficients of $h_{31}$ agree with the reduction of the
[degree-48 new Hecke polynomial](../data/computed/levelraise_p2k_charpolys.m)
at 31. This last comparison is separate from the calculation. It
does not determine $P_{31}$ over the integers.
[D214](endomorphisms-d214.md) uses just the geometry and the
two modular reductions of $P_p$.

## 1. Trace coordinates for differentials

Work over $k=\mathbf F_p$. We use D181 for smooth good reduction
and the degree-three normalization, as in [D209](prym-d209.md)
and [D210](geometric-d210.md). The determinant of the coordinate
change in D181 is a unit at both primes. The hyperplane bundle of
$C$ specializes to the canonical bundle. Indeed the generic
identification with the relative dualizing sheaf can differ only by
a vertical divisor on the smooth model over the DVR, and the special
fibre is integral and principal. Let $\omega_i$ denote the forms
corresponding to $X_i$, up to common scalar. Write $z$ for the
weight-two variable in a local frame of $\mathcal O(1)$. Then
$$
       f(z)=2z^3+3az+b=0,\qquad a=F_4,\quad b=F_7/\ell .
$$
All expressions use the corresponding local trivialization.
The generic cubic on the special fibre is separable, witnessed by
the nonvanishing checks below.

On $Y$ the trace-free meromorphic differentials are precisely
$$
 \eta=\frac{u+vz}{f'(z)},\qquad
 v=2\operatorname{Tr}(z\eta),\quad u=2\operatorname{Tr}(z^2\eta),
$$
with $u,v$ meromorphic differentials on $C$ in this frame. Indeed
the traces of $z^i/f'(z)$ for $i=0,1,2,3$ are $0,0,1/2,0$ by
interpolation. The twists of $v,u$ have weights two and four.

Let $D_\ell$ be the zero divisor of $\ell$. At a point of $C$
of multiplicity $l$ in $D_\ell$ and a point of $Y$ above it of
ramification index $e$, we have $\operatorname{ord}(z)\ge -el/3$
by the cubic. Thus if $\eta$ is regular, multiplying $z\eta$
or $z^2\eta$ by the pullback of a uniformizer to power $l$ gives
a regular differential. Trace preserves regularity by the local
different formula. In the chart $X_{16}=1$ we may therefore write
$$
                v=V\omega_{16}/\ell,\quad
                u=U\omega_{16}/\ell,\quad
                V\in H^0(C,\mathcal O(4)),\quad
                U\in H^0(C,\mathcal O(6)).
$$
Allowing every such pair gives an ambient space $W$ of dimension
$105+165=270$ by Riemann–Roch. It contains the entire regular
trace-free space $W_0$, of dimension $64-16=48$ since the composite
of pullback and trace is multiplication by three. This is the space
of invariant differentials of $B$. Indeed pullback by the map
$\pi^*:J_C\to J_Y$ on invariant differentials is trace on curve
differentials, by duality with the map on $H^1(\mathcal O)$.
The norm splits off this part up to isogeny of degree prime to $p$
since $p\ne3$. These identifications apply also to reduction by
extension of the Jacobian maps over the good DVR and the same
splitting there.

## 2. Removing poles without computing a normalization basis

Cartier $\mathcal C$ commutes with trace. Use a separating variable
on the base, which remains separating upstairs, and sum over the
embeddings in a common separable closure. In that variable the
Cartier formula commutes with separable extension and with the
embeddings. In particular $\mathcal C(t^p\eta)=t\mathcal C(\eta)$.
Reduce $z^p,z^{2p}$ modulo $f$ and write $c_{ij}$ for the
coefficient of $z^j$ in $z^{ip}$ for $i,j=1,2$. The two coordinates
of the new differential are
$$
           \mathcal C_C(c_{i1}v+c_{i2}u),\qquad i=1,2 .
$$
The constant terms drop out by trace zero. In reducing $z^n$ to a
term in $z^j$, each use of $b$ costs three degrees. Thus the pole
order of its coefficient is at most $\lfloor(n-j)/3\rfloor l$.
Adding $l$ for the input gives at most $pl$ for these four terms.
Cartier sends a pole bounded by $pl$ to one bounded by $l$ by
pulling out the $p$-th power of a uniformizer. This proves stability
of $W$. Regular forms are stable too.

Any poles in $W$ lie over the union of the zeros of $\ell$ and
$\Delta=2F_4^3\ell^2+F_7^2$. Away from these loci $z$ is integral
and $f'(z)$ is a unit. Consequently the number of possible
geometric poles is at most
$$
                     3(30+14\cdot30)=1350 .
$$
On $W/W_0$ the kernel of the residue map is nilpotent under
Cartier, since iteration reduces every higher pole to at most a
simple pole. On residues at a closed point of degree $d$, Cartier
acts by inverse Frobenius on $\mathbf F_{p^d}$, of order dividing
$d$. Hence every nonzero eigenvalue on the quotient has order
at most 1350. No assertion on the order of the operator on the
whole direct sum is needed.

Factor the characteristic polynomial of Cartier on $W$. Retain
each irreducible factor $g$ with multiplicity for which $g(0)\ne0$
and $X^j\not\equiv1\bmod g$ for every $1\le j\le1350$.
At **both** primes the product has degree 48 and is squarefree.
Its primary subspace lies in $W_0$ by the quotient bound, so fills
it. This proves the calculation on regular forms without guessing
which local poles cancel.

By [Achter and Howe, sections 2.2–2.4](https://www.math.colostate.edu/~achter/math/hwcm0618.pdf#page=6)
the Jacobian Frobenius polynomial reduces to $X^g$ times the
Cartier polynomial on regular differentials over the prime field.
Divide the formula for $Y$ by that for $C$ using the trace
splitting. This gives the claimed congruence. There are 48
simple unit roots by Hensel's lemma. Their reciprocals multiplied
by $p$ account for all 48 other roots by the Weil pairing.

## 3. Reproducing the matrices

The [Sage calculation](../pivot/theta/cartier213.py) uses only
the geometry from the D209 reader, namely the
[quadrics and linear form](../pivot/exact_lists.m), the
[cubic coefficients](../pivot/results/canonical_cubic_exact.m)
and [their scales](../pivot/results/cubic_contents.m). The shared
reader also opens the D209 point and level files. Neither is
used for the operator. Points are listed in the script.

* Check the pencil $(X_{15}:X_{16})$ has empty base locus on
  the quadrics and the chosen fibre has length 30 by Gröbner
  reduction. It contains the length-30 section of the smooth
  canonical curve, hence equals it. Check the chosen point on
  this section, $\ell\Delta\ne0$ and an invertible minor for the
  first fourteen coordinates with $X_{16}=1$ and
  $s=X_{15}-X_{15}(P)$. This makes $s$ a uniformizer. The
  invertible minor ensures a unique series through the point.
* Compute all coordinates through degree $pm-1$ with $m=193$.
  In each degree solve the same linear system against the quadratic
  products of the lower positive degrees. The integer sums proposed
  by NumPy are bounded by $136pm(p-1)^3<2^{53}$. Verify all 91
  equations again over $k[s]/s^{pm}$ by exact polynomial arithmetic.
* In degrees $d=2,\ldots,6$ select monomials of rank $30d-15$
  by their first 193 coefficients. By Riemann–Roch this suffices
  for a basis. To find $w=ds/\omega_{16}$, use the fact that
  $w$ and $w\,dX_i/ds$ in the chart are cubics. Indeed the
  global sections $\omega_{16}^2\,d(\omega_i/\omega_{16})$
  of the third canonical power give exactly these dehomogenized
  expressions, including $w$ for $i=15$. Requiring the latter
  products to be in the cubic span on the first 193 coefficients
  leaves just one line of possible cubics $w$. The genuine $w$
  belongs to it. Normalize $w(0)=1$, harmless over the prime
  field. Evaluate that cubic on the full series.
* For each input monomial multiply by $c_{ij}/(\ell w)$, take
  coefficients in degrees $p-1,2p-1,\ldots,mp-1$, then multiply
  the resulting series by $\ell w$ modulo $s^m$. Solve in the
  output basis. The answer is unique since $m>180$, the larger
  degree of the two line bundles. Check all these equations and
  calculate the old $16\times16$ operator as well.

The records use ascending polynomial coefficients, zero-based
indices for monomials, first $V$ then $U$, and **rows** for images.
The ambient matrix $T$ is hashed as one byte per entry in row
order. The rows of `regular` give the echelon basis $M$ of the
left kernel of $h_p(T)$ and `cartier` gives $H$ with $HM=MT$.
The [tests](../pivot/theta/test_213.py) recover the complete
records using different points and $m=207$. At these latter
points they also lift actual roots $29,78$ of the two chart
cubics by Newton iteration. Directly extracting the Cartier
coefficients from $(U+Vz)/(\ell w f'(z))$ there agrees on all
270 inputs through degree 63, bypassing the trace formula.
The old and new traces independently agree modulo $p$ with
D209 and D210.
