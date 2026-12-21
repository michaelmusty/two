## 6. Finding the polynomial

### 6.1. Which Jacobian?

The two Hecke systems in Dembélé's construction give a much more
specific search problem than Gross's question alone. We wanted to
see one system on a two-dimensional space over
$\kappa=\mathbf F_{256}$, realized inside the 2-torsion of an
explicit Jacobian. Then a scalar orbit would have 255 points and
the 65,535 nonzero points would give 257 possible roots.
We used the [Hilbert modular forms package](https://github.com/edgarcosta/hilbertmodularforms)
to reproduce the level-one Hecke data, including the orders at
31 and 97 in [Dembélé's Table 1](https://arxiv.org/pdf/0811.4379#page=3).
These calculations supplied tests for the choice of curve and
later for the choice of prime.

There is a tempting smaller Jacobian. In his [genus-16 paper](https://arxiv.org/pdf/1906.06772#page=14)
Dembélé describes a Shimura curve of genus 40 and a quotient of
genus 16. His Theorem 6.4 identifies the 2-torsion field of the
quotient's Jacobian with the **solvable** Harbater field.
[Harbater's uniqueness theorem](https://arxiv.org/pdf/1906.06772#page=2)
singles out the extension with group
$\mathbf F_{17}\rtimes\mathbf F_{17}^{\times}$ and this ramification.
We would eventually use it to test the computation. To look for
the nonsolvable systems we changed the level at the prime above 2.

[Qiu's description of the genus-16 quotient](https://arxiv.org/html/2509.06175v2#S8)
made the choice of level precise. It uses the full projective
division group at the prime above 2. We kept the level elsewhere
and looked for a subgroup at this prime. On the split side of the
[local Jacquet–Langlands correspondence](https://numdam.org/articles/10.5802/jtnb.728/)
as described by Weinstein, the sign of
$\mathrm{GL}_2(\mathbf F_2)\simeq S_3$ becomes trivial modulo 2.
On the division side the relevant finite quotient is
$\mathbf F_4^\times\rtimes C_2\simeq S_3$. Its standard
representation has a one-dimensional space fixed by a reflection.
The reflection subgroup has index three, suggesting a cubic cover.
[Carayol's realization of Hilbert modular representations](https://numdam.org/articles/10.24033/asens.1512/)
explains why to look in the cohomology of the Shimura curve
at this level. The resulting
[level calculation](../../dembele/certificates/target-realization.md)
suggested looking for our two systems on the Jacobian of a
genus-64 curve above the genus-16 quotient.

We used [Rickards's algorithm and implementation](https://arxiv.org/abs/2110.11503)
for the fundamental domain and [Voight and Willis's method](https://arxiv.org/abs/1205.0045)
for numerical expansions of differentials. The recovery of a
canonical model from these expansions drew on the computations
of [Klug, Musty, Schiavone and Voight](https://arxiv.org/abs/1311.2081).
The [Belyi map database of Musty, Schiavone, Sijsling and Voight](https://arxiv.org/abs/1805.07751)
and [Sijsling and Voight's work on marked descent](https://jvoight.github.io/articles/birch-descent-021420.pdf)
suggested exploiting the markings to fix coordinates.

Dembélé's Theorem 5.1
gave a useful constraint on coordinates. There are seventeen
elliptic points of order two, just enough to form a projective
frame in the canonical $\mathbf P^{15}$. The recovery theorem of
[van Bommel, Costa, Poonen and Srinivasan](https://arxiv.org/abs/2506.14026)
starts with expansions of a basis defined over the ground field.
Our numerical expansions left the choice of such a basis open.
The seventeen points suggested how to make it.

Let $D_{17}$ denote the proposed orbit of seventeen points and
$A$ its predicted residue field, given by [Elkies's polynomial](https://mathoverflow.net/questions/172148/degree-17-number-fields-ramified-only-at-2).
If $H^0(C,K_C-D_{17})=0$, Riemann–Roch gives a pencil with
polar divisor $D_{17}$. For a nonconstant member $h$, the residues
of $h\omega$ identify the space of regular differentials $\omega$
with the trace-zero subspace of $A$. Indeed their sum is zero,
and vanishing of all residues forces $\omega$ to vanish along
$D_{17}$. Thus one can [match the two frames](../../dembele/certificates/curve-construction-sources-2026-09-18.md)
without first computing $h$. In these coordinates we recognized
91 quadrics defining a [smooth genus-16 curve](../../dembele/certificates/cm-frame-verification.md)
$C$ over $\mathbf Q$. The check on the quadrics leaves the
identification with the Shimura quotient open.

The marked curve led to a [double cover](../../dembele/certificates/cm-frame-rational-double-cover.md)
branched at $D_{17}+P_{32}$ and a
[cubic cover](../../dembele/certificates/good-reduction-proof-d181.md)
$\varpi:Y\to C$. The cubic has equation
$2Z^3+3F_4Z+F_7/\ell=0$ over the canonical model, with subscripts
giving degrees, $\ell$ linear and $Z$ of weight two. Good reduction
at odd primes would make the 2-torsion unramified there. For the
search we needed the equations at just one prime.

### 6.2. Why work at 673?

Why proceed before proving the modular interpretation?
[Huang, Jackson, Lee, Poonen, Pries and Zhang](https://arxiv.org/pdf/2608.08538#page=7)
used a numerical curve model in their realization of $M_{23}$,
then verified the output exactly. [Zhang's account of the search](https://math.mit.edu/~drew/vantage/ZhangSlides.pdf)
prompted us to change where we required a proof. A wrong choice
of curve, torsion space or line partition could cost us the
calculation, but the final test in Section 2 would still apply to
any polynomial we found.

[Mascot's method](https://arxiv.org/abs/1808.03939) suggests computing
torsion over a finite field, lifting it and evaluating functions
before reconstructing coefficients. The order of Frobenius determines
the extension degree one must accommodate. At the primes in
Dembélé's table we faced orders 255 or 257 above 31 and 51 or 257
above 97. A [Hecke survey](../../dembele/pivot/results/frobenius_order_scan.md)
found order 17 for both systems at a prime above 17. But the
degree-17 marking used to choose our coordinates degenerated there.
At a prime of norm 673 one system had order 17 and the markings
were usable. We counted 670 and 692 points on the reductions of
$C$ and $Y$, respectively, in agreement with the Hecke predictions.

For the Jacobian calculations we used [Khuri-Makdisi's representation
by evaluations](https://arxiv.org/abs/math/0409209). Divisors are
handled through spaces of sections, with multiplication and division
of spaces implemented by linear algebra. Early tests used Mascot's
[LiftTors](https://github.com/nmascot/LiftTors). On the genus-64
model we implemented the lifting separately by Newton iteration on
relations among products of sections. For example the products
$g=A^2$, $h=AB$, $g'=B^2$ of a pair of sections satisfy
$gg'=h^2$. Normalizing the sections makes it possible to lift the
products without tracking the individual points of a divisor.
We lifted one representative per Frobenius orbit.

### 6.3. A common denominator and a test in genus 16

The choice of function proved decisive. Our first experiments with
ratios of coordinates of sections, in the spirit of
[Mascot's evaluation maps](https://arxiv.org/abs/1211.1635), gave
sums we could not recognize even with 852 digits at 673. A pole at
a different set of primes for each point can make a sum expensive
to recover. We wanted a bound controlled instead by one fixed divisor.

On $\operatorname{Pic}^{63}Y$ let $\Theta$ be the divisor of effective
classes. For a point $T$ of order two on the Jacobian, let $t_T$
be translation by $T$. The theorem of the square gives a rational
function $f_T$ with divisor $2(t_T^*\Theta-\Theta)$. Set
$$
 U_T(D)=\frac{f_T(D)}{f_T(D+T)},\qquad
 \operatorname{div} U_T=4(t_T^*\Theta-\Theta).
$$
The ratio removes the arbitrary constant in $f_T$. It follows that
$\sigma U_T(D)=U_{\sigma T}(\sigma D)$ and $t_T^*U_T=1/U_T$.

There is a useful uniform bound on denominators. At a place of good
reduction extend the field to define $T$. On the smooth proper
relative Picard scheme the special fibre is geometrically integral.
The difference between the divisor of $U_T$ and the indicated
difference of horizontal divisors is a multiple of this fibre.
Translation fixes the fibre and negates the difference, so the
multiple is zero. For fixed $D$ off $\Theta$ we obtain
$v(U_T(D))\ge-4i_v(D,\overline\Theta)$, where the intersection
multiplicity uses the same normalization as $v$.

We used the rational class
$$
        D_*=\varpi^*(K_C+2P_{32}-D_{17})+2R .
$$
Here $K_C$ is canonical, $P_{32}$ is rational, $D_{17}$ has degree
17 and $R$ is the reduced divisor of degree nine above a point
$B_3$ with $\varpi^* B_3=3R$. Thus $\deg D_*=3(30+2-17)+18=63$.
We evaluated $u_T=U_T(D_*)$ by [determinants of multiplication maps](../../dembele/certificates/weil-y-d186.md)
on spaces of sections. This adapts the determinant evaluation of
eta functions in [Couveignes and Ezome, Sections 2.5–2.6](https://arxiv.org/pdf/1409.0481#page=7).
The quotient at $D$ and $D+T$ is what gives us a normalization
compatible with both Galois action and the denominator estimate.

Before committing to all the orbits on $Y$, we returned to $C$.
We tested the quotient and the trace matrices of Section 6.5
on a [degree-17 calculation at 31](../../dembele/certificates/normalized-weil-d186.md).
We recovered 306 entries of two symmetric matrices from 220 digits
and checked them at 256 digits. The largest matrix entry took 956
bits, while the largest coefficient of the resulting polynomial
took 2,294. An exact isomorphism identified its root field with
the one given by Elkies. This second use of Elkies's equation was
a test of the output. Its coefficients were withheld from the
matrix reconstruction. This solvable example and the $17T7$
example of Section 1 are different fields.

### 6.4. Choosing a scalar action

The local calculation supplied a 16-dimensional binary space on
which Frobenius at 673 acts with order 17. Its 65,535 nonzero
vectors form 3,855 orbits of size 17. All the $u_T$ were distinct
and nonzero in the residue field. In the original coordinates
Frobenius acts on both entries by multiplication by $t$ in
$$
       \kappa=\mathbf F_2[t]/(t^8+t^7+t^6+t^4+t^2+t+1).
$$
We label a field element $\sum_{i=0}^7 b_i t^i$ by the integer
$\sum_{i=0}^7 b_i2^i$.

In Mascot's degree-17 computation in [Remark 4.3.13](https://arxiv.org/pdf/2411.07857#page=25),
one could recover a generator of the scalars as a polynomial in
Frobenius. Here the scalar field generated by the displayed
Frobenius would fix **every** line. We expected two fixed lines
and reciprocal eigenvalues. This discrepancy led to a finite search.

We sought a new scalar action self-adjoint for the binary exponent
$\beta$ of the Weil pairing, with reciprocal Frobenius eigenvalues.
Each eigenline must then be totally isotropic. Indeed on such a
line the pairing exponent has the form $\lambda(xy)$ with $\lambda$
linear over $\mathbf F_2$. Alternation gives $\lambda(x^2)=0$ for
all $x$. Moreover each eigenline is stable under the original $t$,
hence is a line in the original coordinates. Exactly 17 of the 257
original lines were isotropic, leaving 136 unordered pairs of axes.

For each pair $e,e'$ use the map $(x,y)\mapsto xe+y^{16}e'$
from new to old coordinates. Frobenius in the new coordinates
acts by $(t,t^{-1})$ since $t^{16}=t^{-1}$. There are two fixed
lines and fifteen orbits of length 17. For each new line $l$ put
$$
                        a_l=\sum_{0\ne y\in l}u_y.
$$
To estimate a denominator we first ignored the lines. The sum of
all the $u_y$ suggested a denominator $d_1=s/2^{12}$, whereas the
sum of their squares suggested $(256d_1)^2$. The residues of these
two sums modulo 673 were 401 and 626. Using the larger scale per
factor, we tested at 213 digits whether $(256d_1)^2\sum_l a_l^2$
could have integral coordinates in $K$ of absolute value below
$2^{820}$ at the embedding $\pi\equiv283\bmod673$.
A [second test](../../dembele/certificates/grouping-d188.md)
used only pairs of points on a line whose ratio belongs to one
squaring orbit of order-17 scalars. Both tests singled out the
axes with slopes 132 and 203 within the chosen bounds. They use
overlapping data. We adopted these axes for the remaining search.
For this choice $\sum_l a_l^2\equiv631\bmod673$.

### 6.5. Why quadratic functions suffice

The high elementary symmetric functions of the $a_l$ are expensive
to recognize because their heights can grow with the degree. Instead
we sought a basis of functions on the lines in which to compute the
operator of multiplication by $a_l$. We already had two columns,
$1$ and $a_l$. For the other 255 we used pairs of points **outside**
the line. For $a\in\kappa^\times$, $b\in\kappa$ put
$$
 H_{a,b}(l)=\sum_{\substack{y\notin l\\z+ay\in l}}
                  (-1)^{\beta(bz,y)}u_y u_z,\qquad
 h_b(l)=\sum_{j=0}^7 H_{\gamma^{2^j},b^{2^j}}(l),
$$
where $\gamma$ is the generator labelled 156. Here $z$ is
automatically outside $l$. Under a semilinear transformation
preserving $\beta$, the scalar in the incidence condition and
the scalar in the sign undergo the same field automorphism.
Summing over all eight powers of squaring makes the construction
equivariant under the proposed action.

The sign also makes the sums efficient to evaluate. In the chosen
coordinates we found $\beta(x,y)=\lambda(\det(x,y))$ for a binary
linear form $\lambda$, by testing all pairs of basis vectors.
Choose $e$ on $l$ and $e'$ with $\det(e,e')=1$. Write
$y=(r/\delta)e+\delta e'$ and $z=(v/(a\delta))e+a\delta e'$ for
$\delta\ne0$. These are
exactly the admissible pairs. Since $b\det(z,y)=bv/a+abr$, put
$$
 W_l(\delta,c)=\sum_{r\in\kappa}(-1)^{\lambda(cr)}u_{(r/\delta)e+\delta e'},
 \qquad H_{a,b}(l)=\sum_{\delta\ne0} W_l(\delta,ab)W_l(a\delta,b/a).
$$
For each $\delta$ a single Walsh transform gives all 256 entries.

The [evaluation matrix](../../dembele/certificates/quadratic-d190.md)
with columns $1,a_l,h_0(l),\ldots,h_{254}(l)$ in label order had
rank 257 modulo 673. This is why the construction saves precision.
Pairwise products of columns have degree at most four in the $u_y$.
Multiplying once more by $a_l$ brings the maximum to five. Our
earlier basis used cubics and required products of degree seven.
With an estimated 405 bits per factor, fitting two integer
coordinates of a degree-five moment calls for roughly
$2\cdot5\cdot405/\log_2(673)\simeq431$ digits, compared with
604 for degree seven. This estimate motivated the choice of 512
digits and the separate congruence checks below.

Let $s$ be the integer of Section 2.1, put $\eta=s/4$ and multiply
each column of degree $j$ by $\eta^j$. Denote the resulting matrix
by $V$ and put $\alpha_l=s a_l$. The predicted relations are
$$
      B_0=V^t V,\qquad 4B_1=V^t\operatorname{diag}(\alpha_l)V.
$$
In particular the first two columns of $V$ are $1$ and $\alpha_l/4$.
The $B_i$ are the matrices used in Section 4.

For recognition we used the embedding $\pi\equiv283\bmod673$.
The kernel of evaluation on $\mathbf Z[\pi]$ modulo $673^m$ is
generated by $(-31+12\pi)^m$, since the norm of the base is 673.
Multiply the generator by a unit to balance its real absolute
values, obtaining $A+B\pi$. For a residue $z$ seek
$x+y\pi\equiv z$ with $|x|,|y|<H$. If
$2H(|A|+2|B|)<673^m$, the two coordinates of
$(x+y\pi)/(A+B\pi)$ have absolute value less than $1/2$.
Rounding both coordinates of $z/(A+B\pi)$ recovers the only
possible quotient $(z-x-y\pi)/(A+B\pi)$.

The [reconstruction](../../dembele/certificates/production-d191.md#recognition-and-scaling)
allowed extra powers of two in the denominators before fixing
$\eta=4\cdot256d_1$. The two upper triangles gave 66,306 entries.
Fits using 480 and 496 digits agreed through digit 512. For the resulting
integer matrices we computed
$$
                  f(X)=\frac{\det(XB_0-4B_1)}{\det B_0}
$$
by Chinese remaindering at 8,937 split primes. After undoing the
scaling, all 258 coefficients of $P$ agreed with those of
$\prod_l(X-a_l)$ modulo $673^{512}$. Agreement at this precision
made the equation worth testing. Its proof begins in Section 2.

### 6.6. Finding the certificate as well as the equation

Choose a representative $e_i$ of each line and a cubic character
$\chi:\kappa^\times\to\langle\omega\rangle$ with $\chi(\gamma)=\omega$.
Form
$$
 \begin{aligned}
       w_i&=s\sum_{\lambda\in\kappa^\times}
                    \chi(\lambda)u_{\lambda e_i},&
       \xi_i&=w_i^3,\\
       q_{ij}&=\chi(\det(e_i,e_j))w_iw_j\quad(i\ne j),&
       q_{ii}&=0.
 \end{aligned}
$$
Replacing $e_i$ by $\lambda e_i$ multiplies $w_i$ by
$\chi(\lambda)^{-1}$. Thus $\xi_i$ and $q_{ij}$ are independent
of the choices. The determinant factor makes $q$ invariant under
linear changes of coordinates of cube determinant. Fourth powering
also preserves $\chi$. Most importantly,
$q_{ij}^3=\xi_i\xi_j$ for $i\ne j$.

This suggested [recognizing](../../dembele/certificates/character-d195.md)
$c=V^t\xi$ and $T=V^t q V$ over $\mathbf Z[\pi,\omega]$. For $c$
the original 512 digits sufficed. For $T$ we needed products of
degree six. We could obtain the extra precision from the equation
already in hand.

Indeed, let $R=4B_0^{-1}B_1$ as in Section 4.4 and form
$$
 J=(e_0,Re_0,\ldots,R^{256}e_0),\qquad
 W=(\alpha_i^j)_{i,\,0\le j\le256}.
$$
Under the predicted relations $VR=\operatorname{diag}(\alpha_i)V$
and $Ve_0$ is the column of ones. Thus $VJ=W$. The line sums are
distinct modulo 673 and $V$ is invertible there, so $J$ is invertible
there too. After lifting the roots of the candidate $f$ by Newton
iteration we recovered $V=WJ^{-1}$ and $\xi=VB_0^{-1}c$. The
$w_i$ were units at 673, so each chosen cube root lifted uniquely.
This gave 576 digits for fitting the 33,153 entries of the upper
triangle of $T$ without further torsion calculations. We used
both images of $\omega$, congruent to 255 and 417 modulo 673, to
separate the two coordinates over $K$.

To see the connection with (2), suppose the predicted relations hold.
Evaluating the adjugate in this
eigenbasis gives $\mathbf g(\alpha_i)=d f'(\alpha_i)V^{-1}\varepsilon_i$,
where $\varepsilon_i$ is the coordinate column for line $i$.
Consequently
$$
 \begin{aligned}
 Q(\alpha_i,\alpha_j)&=d^2 f'(\alpha_i) f'(\alpha_j)q_{ij},\\
 b(\alpha_i)&=d^3 f'(\alpha_i)^3 \xi_i .
 \end{aligned}
$$
The factors cancel on cubing the first equality and comparing with
the product of two instances of the second. This explains the shape
of (1). The verification in Section 4 takes the four arrays of
integers as input and proves (1) directly.
