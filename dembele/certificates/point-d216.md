# One value of a differential detects maximal degree

20 December 2026. D216. Proof draft. Use the explicit $Y,C,\pi$,
$B=J_Y/\pi^*J_C$, $R=\operatorname{End}^0_{\overline{\mathbf Q}} B$
and $F=\mathbf Q(\zeta_{32})^+$ of [D214](endomorphisms-d214.md).
Fix a place over 31. We give a test on **one differential at one
point** of the reduced curve. The object tested must come from
characteristic zero.

Let $P$ be the point with $z=18$ above
$$
  (17,1,12,19,30,24,9,5,0,16,18,1,30,12,26,1)
$$
in the chart $X_{16}=1$ at 31. Let $\omega$ have the row `omega`
of [this record](../pivot/results/theta_d216/point.json) in the
[D213 basis](../pivot/results/theta_d213/cartier31.json) of regular
trace-free forms. For an endomorphism $T$ of $J_Y$ in characteristic
zero define
$$
             l(T)=\frac{(\overline T^{\,*}\omega)(P)}{dt},
                   \qquad t=z-18 ,
$$
with the normalization of section 1. The bar denotes specialization
on the Jacobian. As usual invariant differentials on the Jacobian
are identified with regular differentials on $Y$.

**Criterion.** Under the inputs of D209 and D213–215 the following
are equivalent.

1. $[R:\mathbf Q]=48$.
2. Some geometric endomorphism $T$ of $J_Y$ has $l(T)\ne0$.
3. Some effective divisor on $Y\times Y$ over an extension of
   degree at most three over $F$, of bidegree $(182,182)$, induces
   such a $T$.
4. Some effective divisor on $Y\times Y$ over $F$ of bidegree
   $(420,420)$ induces such a $T$.

Bidegrees refer to intersection with the two fibres. Divisors
need not be irreducible. A correspondence acts on divisor classes
by pulling back from the first factor and pushing to the second.
Checking **any** bidegree suffices for $2\Rightarrow1$, which
uses D214 but no modularity argument. The bounds in the converse
give finite degrees for an existence problem. They do not supply
the correspondence or make a direct search cheap.

## 1. Constructing the test

The point downstairs is index 43 of [D209](prym-d209.md). The
pencil check and invertible minor from D213 work here with
$s=X_{15}-26$. In $f=2z^3+3a(s)z+b(s)$ we have
$$
 (\ell,a,b)(0)=(5,3,16),\quad (a',b')(0)=(14,13),\qquad
 f(P)=f_z(P)=0,\quad f_s(P)=25,\quad f_{zz}(P)\ne0 .
$$
Thus $P$ is smooth and simply ramified and $t$ is a uniformizer.
Normalize $w=ds/\omega_{16}$ by $w(0)=1$ as in D213. In the
local series at $P$, each row $(V,U)$ of the regular basis gives
$$
        \frac{U+Vz}{\ell w f_z}\,ds
          =-\frac{U+Vz}{\ell w f_s}\,dt .
$$
Let $D$ be the $48\times31$ matrix of these coefficients from
$t^0$ to $t^{30}$. Set $v=D_0$ for the first column. If $H$ is
the row matrix of Cartier then $Hv=D_{30}$. The evaluation
vector is cyclic, meaning that $v,Hv,\ldots,H^{47}v$ have rank 48.

Since $H$ has squarefree characteristic polynomial with irreducible
degrees 16 and 32, its centralizer over $k=\mathbf F_{31}$ is
$$
 \mathcal A=k[H]\simeq\mathbf F_{31^{16}}\times\mathbf F_{31^{32}}.
$$
The subalgebra $\mathcal S$ fixed by the $31^{16}$-power map has
dimension 32. The [calculation](../pivot/theta/point216.py)
forms $\mathcal S v$ using polynomial arithmetic and finds a
unique row $u$ with
$$
 u\mathcal S v=0,\qquad uD_j=0\ (0\le j<17),\qquad uHv=1 .
$$
Indeed the first two groups of vectors together have rank 47.
The resulting $\omega$ has expansion beginning
$25t^{17}dt+11t^{18}dt+\cdots$, with coefficient 1 at $t^{30}dt$.
It vanishes at $P$ but its Cartier image does not. The
[second calculation](../pivot/theta/test_216.py) replaces the
kernel computation by traces onto the fixed algebra, solves for
$s(t)$ coefficient by coefficient and uses $ds/f_z$ directly.
All three predicted rational matrices of D215 give zero here.

## 2. Why a nonzero value suffices

Let $q:J_Y\to B$ be the quotient. By D214 and dimension,
$\operatorname{Hom}_{\overline{\mathbf Q}}(J_C,B)=0$.
Consequently any geometric $T$ of $J_Y$ induces an actual
endomorphism $b$ of $B$ by $qT=bq$. It is defined over $F$
by D214. After reduction, the pullback on the trace-free forms
is thus a matrix $M$ over $k$ even if $T$ was defined over a
larger field. Here $q^*$ identifies the invariant forms as in
D213. The matrix commutes with Cartier by naturality of
Verschiebung over the prime field, so $M\in\mathcal A$.

If $[\mathbf Q(b):\mathbf Q]<48$, the degree is at most 24 since
it divides $[R:\mathbf Q]\mid48$. The reduced monic polynomial
of $b$ annihilates $M$. In the factor $\mathbf F_{31^{32}}$ the
component of $M$ therefore has degree at most 24 and dividing
32, hence dividing 16. The other component automatically lies in
$\mathbf F_{31^{16}}$. Thus $M\in\mathcal S$ and
$l(T)=uMv=0$. A single nonzero value forces $b$ to generate a
degree-48 field. This also shows why a correspondence inducing
just the rational sextic cannot pass this test.

## 3. Existence and degree bounds in the maximal case

Assume 1. Let $a_{31}$ be the trace endomorphism of
[D215](lift-d215.md). It is integral at 31 by that proof. It
also preserves each Tate lattice away from 31 by the identity
$\rho(g)+31\rho(g)^{-1}$ of [D211](sextic-d211.md#2-which-integral-operator-to-look-for).
Thus it is an integral endomorphism. Indeed after clearing a
denominator divisible by a prime $l$, the lattice condition gives
vanishing of the numerator on $B[l]$ and hence divisibility by
$l$ via the quotient map. Iterate to cancel denominators.

Let $j:B\to J_Y$ be induced by $3-\pi^*\operatorname{Nm}$, which
kills $\pi^*J_C$. Then $qj=3$ and
$$
                T=j a_{31} q,\qquad l(T)=3
$$
by D215 and the normalization $uHv=1$. This proves 2.
The action of $T$ on rational homology is zero on the old part
and $3a_{31}$ on its symplectic orthogonal complement, the
connected norm kernel up to isogeny. On that complement the
Rosati involution fixes $R$ by total reality for any polarization.
Thus $T$ is self-adjoint. The 48 real embeddings of $R$ give
mutually orthogonal symplectic planes with scalars $3a_i$, where
the $a_i$ are the conjugates of $a_{31}$. From the leading terms
$X^{48}+18X^{47}-617X^{46}$ of the
[Hecke polynomial](../data/computed/levelraise_p2k_charpolys.m),
$$
                  \sum a_i^2=18^2+2\cdot617=1558 .
$$

The degree-three divisor $\pi^*P_{32}$ of [D181](good-reduction-proof-d181.md)
gives a point of $Y$ over an extension of $F$ of degree one or
three. Over such a field take a line bundle $D$ on $Y\times Y$
of bidegree zero inducing $T$, by
[Milne, Jacobian Varieties, Corollary 6.3](https://www.jmilne.org/math/xnotes/JVs.pdf#page=20).
For the construction over $F$ use the norm of $D$ from the cubic
extension, or $D^{\otimes3}$ if the point was rational. Its
endomorphism is $3T$ since $T$ is defined over $F$, giving value 9.

For either bundle write $c=3$ or $9$ respectively, so the nonzero
part acts by $c a_i$. Its self-intersection is $-2c^2\cdot1558$.
Indeed the degree-zero conditions put its class in the mixed
Künneth summand. In symplectic bases of the planes just described
the mixed class is, up to the common sign convention, a sum of
$c a_i(\alpha_i\boxtimes\beta_i-\beta_i\boxtimes\alpha_i)$
by the correspondence action. The cross terms vanish and each
parenthesis has square $-2$ by the sign rule in cup products.

Twisting by a degree-$d$ divisor from each factor preserves the
endomorphism. By [Riemann–Roch on the surface](https://www.math.umd.edu/~pbrosnan/notes/Surfaces/sect0017.html)
the resulting Euler characteristic is
$$
              (d+1-64)^2-c^2\cdot1558 .
$$
Here the mixed class is orthogonal to both fibres and the
canonical class. For $d>126$ the second cohomology vanishes by
Serre duality, since the dual twist by the canonical class has
negative degree on a general fibre. For $(c,d)=(3,182)$ the
Euler characteristic is 139, and for $(9,420)$ it is 1251.
Use multiples of the chosen point in the first case and of
$\pi^*P_{32}$ in the second. Both twists therefore admit a
nonzero section over the indicated field and give the required
effective divisors. This proves 3 and 4, each of which implies 2.

**Remaining gap.** The Frobenius correspondence in characteristic
31 passes the test after adding its transpose. Existence of a
passing divisor in characteristic zero is open. Even that would
give the isogeny result of D209, leaving the independent step
linking the recognized polynomial to the torsion field in
[D212](tate-d212.md).
