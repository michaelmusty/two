# A possible route from 2-torsion to a line field

Exploratory note, 2026-12-14. Two small checks are included. Subsequent work recovered the [degree-17 control](normalized-weil-d186.md) and tested the construction on [the genus-64 cover](weil-y-d186.md). Scripts are in [pivot/theta](../pivot/theta). The route to a degree-257 candidate uses the project's working assumptions on the Galois action.

## 1. Normalize before summing

Let $J$ be the Jacobian of a smooth projective curve $X$ of genus $g$ and let $\Theta$ be the effective locus in $\operatorname{Pic}^{g-1}X$. Write $t_T$ for translation by $T\in J[2]$. Choose any rational function $f_T$ over an algebraic closure with
$$
  \operatorname{div} f_T=2(t_T^*\Theta-\Theta).
$$
It exists by the theorem of the square. Define
$$
  U_T(D)=f_T(D)/f_T(D+T).
$$
Work as rational functions, extending through removable singularities. In particular $U_T$ vanishes on the translated theta divisor away from $\Theta$. Put $U_0=1$. The scalar ambiguity cancels. Consequently $\sigma U_T(D)=U_{\sigma T}(\sigma D)$,
$\operatorname{div} U_T=4(t_T^*\Theta-\Theta)$, and $t_T^*U_T=1/U_T$.

Here is the important local argument. Work over a DVR of good reduction, after extending the field to define $T$. On the smooth proper relative Picard torsor the special fibre is geometrically integral. The difference between the divisor of $U_T$ on this model and $4(t_T^*\overline\Theta-\overline\Theta)$ is a multiple of that fibre. Translation fixes the fibre and negates the difference, so the multiple is zero. Hence, for fixed $D$ off $\Theta$,
$$
 v(U_T(D))\ \ge\ -4\,i_v(D,\overline\Theta).
$$
Intersection numbers here use the same valuation normalization on both sides. This bound is uniform in $T$. If $D$ specializes off $\Theta$ then every value is integral. A sum over 255 or 65,535 points obeys the same bound. This directly addresses D176's independent denominators. It does not bound the dyadic denominator on the project curve.

At a complex place use the translation-invariant curvature metric on the theta bundle. The quotient of the absolute value of $U_T$ by $(\|\theta(D+T)\|/\|\theta(D)\|)^4$ has zero log curvature and extends without zeros or poles, hence is constant. Translation by $T$ inverts it, so the constant is 1. The sup norm gives a uniform bound. Its size relative to $\|\theta(D)\|$ still matters. Evaluating too near $\Theta$ can make this construction impractical.

## 2. Compute just the functions needed

Use the determinant formula for eta functions in [Couveignes–Ezome, §§2.5–2.6, equation (5)](https://arxiv.org/pdf/1409.0481). Only the general eta evaluation is needed. The odd-prime isogeny algorithm in that paper is separate.

For example choose $H$ of degree $g$, write $T=[A]$, and take $\operatorname{div}h=2A$. For $E$ effective of degree $g$, write $M_i(E)$ for the evaluation matrix on $E$ of a fixed basis of $H^0(D+H+iA)$, $i=0,1$. Each space has dimension $g$. Put
$$
  R(E)=h(E)\left(\det M_1(E)/\det M_0(E)\right)^2,\qquad
  h(E)=\prod_{P\in E} h(P).
$$
The two theta loci arise from $H^0(D+H+iA-E)$. The $h(E)$ term cancels the evaluation-divisor contribution. Thus $R(E)$ represents $f_T(D+H-E)$ up to a common scalar. Take the ratio at $E_0\sim H$ and $E_1\sim H+A$. Choose auxiliary divisors avoiding coincidences and poles, or use limits. With nonsplit $E$ use evaluation in its finite algebra and a norm. This is a mathematical recipe. Efficient genus-64 implementation and treatment of exceptional points are outstanding.

## 3. Recognize small moments and do the determinant exactly

Assume we have the right set of $n$ lines and a base field $k$ permuting them. For rational $D_i$ define $b_i(L)=\sum_{0\ne T\in L}U_T(D_i)$. Other options include low Taylor coefficients at one fixed $D$ away from $\Theta$, which should be tested for height separately. Use enough functions so that $E_{Li}=b_i(L)$ is square and invertible, allowing the constant function 1. Choose a function $a$ separating the lines. Form
$$
  B_{ij}=\sum_L b_i(L)b_j(L),\qquad
  C_{ij}=\sum_L a(L)b_i(L)b_j(L).
$$
Both matrices are defined over $k$. From $B=E^t E$ and $C=E^t\operatorname{diag}(a)E$,
$$
  \det(zB-C)/\det B=\prod_L(z-a(L)).
$$
Reconstruct $B,C$ first. The large coefficients arise only in exact arithmetic. The matrices can even be rescaled independently by nonzero $k$-scalars, at the expense of rescaling the generator. For $n=257$ there are 66,306 upper-triangular entries in total. Alternatively 22 line functions generate up to 276 monomials through degree two including 1. If their evaluations have rank 257, select an invertible minor. The moments then have degree at most five for linear $a$. Check rank and separation at low precision first.

Unresolved issues include height at 2, the archimedean size, speed of determinant evaluation, finding sufficiently many independent functions, and recovering the correct scalar action at 673. For the last issue, try a few second moments for each candidate grouping in §2 of the project's step4_design_notes.md. A first moment over all lines is independent of the grouping. Successful recognition is a filter, never a proof of Galois stability. Use $F$ unless a smaller field of definition is justified.

## 4. Reproducible small test

Run `sage -python theta_pilot.py`. The curve is $y^2=f(x)=x^6-2x^5-5x^2-2x-1$. The six roots label the Weierstrass points. Pairs label the 15 nonzero 2-torsion points, partitions into three pairs give isotropic planes, and there are six ways of partitioning the 15 pairs into five such planes. The test uses all six possibilities. It uses a hyperelliptic formula, so it does not benchmark the general determinant code.

For clarity, here is the formula. Let $P,Q$ be the two infinities with signs $+,-$, $D=2P-Q$, $T=[W_a+W_b-P-Q]$ and $h=(x-a)(x-b)$. Write $\sqrt f=x^3+s x^2+k x+\cdots$ at $P$, $u=a+b$, $v=ab$, and $c=k+su+u^2-v$. Then
$$
 U_T(D)=\frac{c^4}{\prod_{d\ne a,b}(a-d)(b-d)}
$$
where $d$ ranges over the remaining roots. Indeed represent a degree-one class by $E-Q$ with $E$ an effective pair. By duality use the two spaces for $K+Q$ and $K+Q+W_a+W_b-P-Q$ with bases $(1,x)$ and $(1,y/h-x-s-u)$. The squared determinant ratio times $h(E)$ at $E=2P$ is $c^2$ by the expansion at infinity. For the translated class the residual pair consists of the two zeros of $y/h+x+s+u$ besides $Q$. Their abscissae solve $M=f/h-(x+s+u)^2h=0$, of leading coefficient $2c$. The determinant ratio there is $-2$ before squaring, so the value is $M(a)M(b)/c^2$. Taking the quotient gives the formula. Identities extend by continuity where appropriate.

Vary the infinities by $z=x/(1-tx)$, making the transformed sextic monic, and use coefficients through $t^3$ and 1. Reconstruct from $887^7$ and check against $887^{24}$. Only one grouping passes this test. The matrix entries have numerator and denominator sizes at most 27 and 31 bits respectively, versus 32 bits for the raw quintic. PARI reduces it to $x^5+20x-16$ up to sign of the generator and checks that its sextic resolvent gives the starting field. This example checks the mechanism, with no substantial height advantage at degree five.

## 5. First project test

Run `sage -python dembele/pivot/theta/check_base.py` from the repository root. On the project genus-16 curve take $D=D_{17}-2P_{32}$ of degree 15. At 31 and 673, choose two quadrics $q,r$ through $D_{17}$. A section $w$ of $D$ gives quadrics $u=wq,v=wr$ modulo the canonical ideal, satisfying $ru=qv$ and a double zero of $u$ at $P_{32}$. Using the project's stated canonical ring and marked divisor inputs, this injects into a kernel on 90 variables. The rank is 88 before the jet conditions and 90 after, at both primes. Hence $D$ is off theta there, and also in characteristic zero.

First evaluate one $U_T(D)$ per Frobenius orbit for the two D174 sets at 31. Test a trace over their 510 nonzero points **before attempting a partition**. Use several coefficients or moments and held-out precision. The six old Laurent coefficients alone are insufficient for this recipe. The lifted divisor classes or an amended lifting routine are needed. If recognition succeeds, test the 17-line problem on this control, then measure a few genus-64 moments before committing to full precision. A successful candidate still needs independent checks of its field, ramification and identification with the target.
