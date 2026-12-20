# An explicit nonsolvable extension of Q ramified only at 2

20 December 2026. D193. This is a computational proof for a particular
polynomial. The link with Dembélé's construction remains open.

## Result

Let $K=\mathbf Q(\pi)$ with $\pi=\sqrt2$, let $P$ be the
[saved monic polynomial of degree 257](../pivot/results/theta_d191/polynomial257.json),
and let $\iota$ be the nonidentity automorphism of $K$. Put

$$
 s=2^{31}3^{24}(7\cdot701\cdot2459\cdot14423\cdot1783867\cdot5620469)^4,\qquad
 f(X)=s^{257}P(X/s),\qquad H=f f^\iota .
$$

The [integer polynomial $H$](../pivot/results/theta_d193/polynomial514.json)
is monic and irreducible of degree 514. Its splitting field $L$ over
$\mathbf Q$ is nonsolvable and ramified at exactly one finite prime, 2.
For a root $\theta$ of $H$,

$$
 |\operatorname{disc}(\mathbf Q(\theta))|=2^{2913},
 \qquad \operatorname{rd}(\mathbf Q(\theta))=50.81967257\ldots,
 \qquad \operatorname{rd}(L)<2^{47/8}.
$$

The root field and the splitting field have different degrees. The
exponent 2913 is for the root field. Section 1 through section 3
suffice for nonsolvability and the set of ramified primes.
[Section 4](#4-the-two-group-possibilities) gives a group dichotomy.
The final sections compute the discriminant and the bound.

The proof starts with the **explicit coefficients**. No height
assumption about geometric quantities, choice of a Hecke action,
identification of a Shimura curve or certification of a torsion
calculation enters it. Reproduction instructions are in the
[theta directory](../pivot/theta/README.md#d193-and-d194).

## 1. The two polynomials

The input SHA-256 is
`5cf8054257a8f935076a99f7cc034aab7f150bfac063004dc7b95be7581cf3df`.
The coefficients are triples $[a,b,d]$ for $(a+b\pi)/d$, in ascending
order, encoded as signed hexadecimal strings. The
[integer conversion](../pivot/theta/discriminant193.py) checks
$d\mid s^{257-j}$ for every coefficient of $X^j$. In particular
$f=A+\pi B$ with $A,B\in\mathbf Z[X]$, $\deg A=257$, $\deg B=256$.
[The norm computation](../pivot/theta/norm193.py) forms $H=A^2-2B^2$
and checks the serialized polynomial at 515 distinct integers.
The [output](../pivot/results/theta_d193/norm.json) records its digest.

The following entries in the [factorizations](../pivot/results/theta_d193/frobenius.json)
are squarefree. A superscript denotes a multiplicity of degrees.

| Rational prime | Image of $\pi$ | Degrees over the residue field of $K$ |
| --- | --- | --- |
| 31 | 23 | $257$ |
| 31 | 8 | $1^2,255$ |
| 97 | 14 | $257$ |
| 97 | 83 | $1^2,51^5$ |
| 673 | 283 | $1^2,17^{15}$ |
| 3 | $u^2=2$ in $\mathbf F_9$ | $2,5,10,20^{12}$ |

Irreducibility at $(31,\pi-23)$ proves irreducibility over $K$.
The two distinct monic irreducible factors $f,f^\iota$ are exchanged by
$\iota$, so no proper monic nonconstant factor of $H$ is rational.
For $f(\theta)=0$, degree comparison gives
$\mathbf Q(\theta)=K(\theta)$, in particular $K\subset L$.

Write $E/K$ for the splitting field of $f$ and $G$ for its group on
the 257 roots. This is a transitive group of prime degree containing
an element of order 17. A solvable such group would have a minimal
normal subgroup acting regularly, cyclic of order 257. Its normalizer
has order $257\cdot256$, prime to 17. Thus $G$ is nonsolvable.
See also the [separate PARI check](production-d191.md#nonsolvability-of-the-saved-polynomial).
Since $L=EE^\iota$, the subgroup $\operatorname{Gal}(L/K)$ surjects
onto $G$.

## 2. Exact certificate for the two determinants

Let $n=257$, $g=f'$. For $j=0,1$ form a square matrix with rows
$X^i f$ for $i=n-2-j,\ldots,0$, then $X^i g$ for
$i=n-1-j,\ldots,0$. Keep coefficients in descending order from
$X^{2n-2-j}$ through $X^j$. Call its determinant $S_j$. Thus
$D=S_0=\operatorname{Res}(f,g)=\operatorname{disc}(f)$ because
$n(n-1)/2$ is even. Write $J=S_1$.

The [exact calculation](../pivot/results/theta_d193/discriminant.json)
gives

$$
 D\ne0,\qquad D=(u+v\pi)^2\quad(u,v\in\mathbf Z),\qquad
 \gcd(|N_{K/\mathbf Q} D|,|N_{K/\mathbf Q} J|)=2^{44847}.
$$

In particular the first assertion about the square is in $K$ itself.
For $D=a+b\pi$, the program finds $u,v$ by square roots of integers
and checks $u^2+2v^2=a$ and $2uv=b$. It computes the gcd on the
full integers. The individual norm valuations at 2 are 45,184 and
44,847. No factorization of the odd parts is used.

### Height bound

Write $w(a+b\pi)=|a|+2|b|$, a submultiplicative weight. The
[second verifier](../pivot/theta/verify193.py) checks
$w(f_{n-i})\le 2^{407i}$ for each $i$. An entry from $g$ may
acquire a multiplier at most 257. In each determinant term the sum
of the indices $i$ is the sum of the leading degrees of the rows
minus the sum of the column degrees. This is $n(n-1)-j(j+1)$.
There are at most $513!$ terms, and $257\cdot513<2^{18}$.
Consequently the absolute values of both integer coordinates of
either determinant are strictly below $2^B$, where

$$ B=407\cdot257\cdot256+18\cdot513=26\,786\,578. $$

### Two computations

The [first worker](../pivot/theta/subresultants193.c) uses polynomial
division at both roots of 2 for each split prime. For consecutive
degrees $k+1,k$, replace the larger polynomial by its remainder on
division by the smaller one. Subtracting the corresponding multiples
of rows leaves the determinant unchanged. Swapping the two row blocks
has sign $(-1)^{(k-j)(k+1-j)}=1$. The first two leading columns
then contribute the square of the smaller leading coefficient.
Recurse until the smaller degree is $j$, when its leading coefficient
is the answer at that step. Skip any prime lacking the required unit
pivots. The [CRT driver](../pivot/theta/discriminant193.py) combines
448,512 primes above $2^{60}$ and centers the four coordinates.

The [second worker](../pivot/theta/verify193.c) uses FLINT's
resultant and polynomial inverse instead. For $V=g^{-1}\bmod f$
of degree less than $n$, the identity it checks is

$$ J=D\,[X^{n-1}]V. $$

Indeed, the Sylvester matrix represents $(U,V)\mapsto Uf+Vg$
in row coordinates. The complementary minor to $J$ in the inverse
uses target rows $X,1$ and the constant terms of $U,V$. The cofactor
sign is positive for odd $n$. Given $Uf+Vg=1$, the solution for
$X$ is $(XU+c g,XV-c f)$ with $c=[X^{n-1}]V$. The two-by-two
determinant of these constant terms is $c$. The complementary minor
identity gives the formula.

This check starts afresh from the signed triples and the displayed
factorization of $s$. It tests both embeddings at 454,656 different
proved split primes in $(2^{59},2^{60})$, disjoint from the first
set. Their product exceeds $2^{26\,824\,704}>2^{B+1}$. The
[verification record](../pivot/results/theta_d193/independent.json)
and the bound certify equality over $\mathbf Z[\pi]$. The second
check also repeats the square and gcd tests. Only temporary files
contain the full large determinant coordinates.

## 3. Why every odd prime is unramified

Fix a prime ideal above an odd prime $p$. If $D$ is a unit there,
the roots reduce distinctly. Otherwise $J$ is a unit by the norm gcd.
If the reductions of $f,g$ had a common divisor of degree at least
two, then $(g/d,-f/d)$ for that divisor $d$ would give a nonzero
linear dependence of the rows for $J$. Thus the gcd has degree at
most one. Over the algebraic closure of the residue field there can
be at most one double root, with every other root simple.

Every root is integral, so inertia can only permute roots in each
residue class. The only possible nonidentity permutation is a
transposition. The square discriminant puts $G$ inside $A_{257}$,
excluding that transposition. This proves trivial inertia for $E/K$
at **all** odd primes, including divisors of the original denominators.
The same holds for $E^\iota/K$ and their compositum. The discriminant
of $K$ is 8, so 2 ramifies in $L/\mathbf Q$ and no other finite
prime does.

## 4. The two group possibilities

Put $F=\mathbf Q(\zeta_{32})^+$ and $S=\mathrm{SL}_2(\mathbf F_{256})
=\mathrm{PGL}_2(\mathbf F_{256})$. The group $G$ is primitive since
the degree is prime. The reduction at $(31,\pi-8)$ supplies a
255-cycle with two fixed points. Apply
[G. A. Jones, Theorem 1.2(3)](https://arxiv.org/pdf/1209.5169#page=2),
which uses the classification of finite simple groups. Either
$G=A_{257}$ or
$$ S\le G\le \mathrm{P\Gamma L}_2(\mathbf F_{256}) $$
in the natural permutation representation. In the latter case
$G/S$ is cyclic of order dividing 8. The element at 3 has order
20, so its square has order 10. Elements of $S$ have order 1, 2,
a divisor of 255 or a divisor of 257, by the two eigenvalues or
the unipotent case. Thus $4\mid |G/S|$.

### Determining the cyclic quotient

Let $B/K$ be the fixed field of $S$ in the projective case. It is
abelian of exponent dividing 8, unramified outside 2 at finite places.
Both primes over 31 and both over 97 split completely in $B$, since
all four Frobenius orders are odd.

Here is a ray class computation that allows both real places in the
modulus. By [Artin reciprocity](https://jmilne.org/math/CourseNotes/CFTc.pdf#page=167)
the Artin map factors through the narrow ray group of modulus
$32\mathcal O_K$. Indeed every local unit in $1+32\mathcal O_{K,2}$
is an eighth power. For $m\ge2$, squaring carries $1+2^m\mathcal O_{K,2}$
onto $1+2^{m+1}\mathcal O_{K,2}$, by solving
$x+2^{m-1}x^2=y$ with unit derivative. Apply this three times.

The ring $\mathbf Z[\pi]$ is norm Euclidean by rounding the two
coordinates, and $-1,1+\pi$ realize all unit signatures together.
Every ideal therefore has a totally positive generator. In the
512-element unit group modulo 32 the following residues have trivial
Artin symbol:
$$
 3+2\pi,\quad 7\pm3\pi,\quad 13\pm6\pi .
$$
The first is a totally positive unit. The other four are totally
positive generators of the primes just considered. The
[enumeration](../pivot/theta/frobenius193.py) gives subgroup order 128,
hence quotient order at most 4. The cyclotomic field $F$ has degree
4 over $K$ and satisfies the same conditions, since $31,97$ are
$\pm1\bmod32$. Applying the bound to $BF$ gives $B=F$.

Consequently there are exactly two remaining candidates over $K$:

* $S\rtimes\langle x\mapsto x^4\rangle$ on the projective line,
  of order $4\cdot256\cdot255\cdot257$.
* $A_{257}$.

The [cross-ratio experiment](cross-ratios-d194.md) investigates the
first case. The subsequent [cubic identity](group-d196.md) proves
it and rules out the alternating group.

### Consequences over Q

The splitting fields $E,E^\iota$ differ. At the same prime above 31
their Frobenius orders are 255 and 257 in opposite order. In the
projective case both are simple Galois extensions of $F$ with group
$S$. Their intersection is $F$, so
$$
 1\longrightarrow S^2\longrightarrow\operatorname{Gal}(L/\mathbf Q)
 \longrightarrow C_8\longrightarrow1,\quad
 [L:\mathbf Q]=2\,251\,731\,094\,732\,800.
$$
The quotient acts by interchanging the two factors for a generator,
whose square acts through a field automorphism of order four on each
factor. In detail, choose the generator so its square acts on the
first block by fourth powering modulo $S$. Label the second block by
the image of the first under a lift of this generator. The return map
from the second block to the first then belongs to the coset of fourth
powering. Multiplication by an element of $S^2$ makes it exactly
fourth powering. This lift has order eight, giving a split extension.
This is the group structure predicted by
[Dembélé, Theorem 2 and Corollary 3](https://arxiv.org/pdf/0811.4379#page=3).

In the alternating case simplicity gives $E\cap E^\iota=K$.
The kernel over $K$ is $A_{257}^2$. The same labeling argument makes a
lift of $\iota$ exchange the two blocks with identity return map,
so the group over $\mathbf Q$ is $A_{257}\wr C_2$.

## 5. The dyadic root field

Normalize $v(\pi)=1$ in $K_2$. For $a+b\pi$ use
$\min(2v_2(a),2v_2(b)+1)$. The lower Newton polygon of $f$ has
vertices $(0,124),(1,80),(257,0)$. There is one root $r$ of valuation
44 in $K_2$ and 256 roots of valuation $5/16$. Set $h=f/(X-r)$.
The [local calculation](../pivot/theta/dyadic193.py) finds an
approximation to $r$ with $v(f(r_{\rm approx}))\ge768$ and
$v(f'(r_{\rm approx}))=80$, so Hensel's lemma gives $h$ modulo
$\pi^{688}$ by synthetic division.

### Computing a valuation basis

For any root $x$ of $h$, start with basis $1$ and trial polynomial
$\phi=X$. At a stage with $m$ basis elements, each is monic in a
different degree $0,\ldots,m-1$ and the valuations of their values at
$x$ are distinct modulo 1. Expand
$$
 h=\phi^{256/m}+\sum_{j<256/m} a_j\phi^j,\qquad \deg a_j<m.
$$
The valuation of each $a_j(x)$ is the minimum in its basis
expansion, since distinct fractional parts preclude cancellation.
At every step the minimum $w$ of $v(a_j(x))/(256/m-j)$ is attained
at $j=0$. Therefore $v(\phi(x))=w$. A smaller value would make the
leading term uniquely minimal and a larger one would do the same
for the constant term. All expansions are monic divisions over
the integers. Zero residues are used only as lower bounds, since
the constant term determining the slope has valuation below 688.

Let $e$ be the denominator of $mw$. Multiply the old basis by
$1,\phi,\ldots,\phi^{e-1}$. These products are monic in consecutive
degrees and have distinct valuations modulo 1. For the next trial use
$\phi^e-\pi^k b_i$ with $b_i$ from the old basis and
$k+v(b_i(x))=ew$. When $e=1$ this just refines the trial. The
[97 steps](../pivot/results/theta_d193/dyadic.json) have the following
five increases.

| Trial degree | Valuation | Index of value groups |
| ---: | ---: | ---: |
| 1 | $5/16$ | 16 |
| 16 | $323/32$ | 2 |
| 32 | $1375/64$ | 2 |
| 64 | $5583/128$ | 2 |
| 128 | $22687/256$ | 2 |

Thus $T=K_2(x)$ is totally ramified of degree 256. Dividing each
basis element by $\pi$ to the floor of its valuation gives an
integral basis. In this basis a linear combination is integral
exactly when every coefficient is integral, again by the distinct
fractional parts. The sum of the floors is 21,441. Since
$v(h(r))=80$, the local field discriminant exponent relative to
$K_2$ is
$$ 45184-2\cdot80-2\cdot21441=2142. $$
The linear factor contributes zero. The absolute discriminant
exponent of the degree-514 field is $3\cdot257+2142=2913$, by the
tower formula and $N_{K/\mathbf Q}((\pi))=2$.

### Checking with a uniformizer

[The second dyadic calculation](../pivot/theta/eisenstein193.py)
uses the saved steps only as a recipe for polynomials and divisors.
It constructs the matrix of multiplication by $t=b_{247}(x)/\pi^{166}$
on the proposed lattice. Before division it uses monic reductions
modulo $h$ and triangular basis changes. The largest denominator
exponent is at most $2\cdot168$ in a matrix entry. The program checks
integrality of every entry and retains 28 digits in $\pi$.

The powers $1,t,\ldots,t^{255}$ form an invertible matrix over the
residue ring. Solving for $t^{256}$ gives a
[monic Eisenstein polynomial $Q$](../pivot/results/theta_d193/eisenstein.json)
to this precision. This proves total ramification independently of
the slope search and gives a power integral basis for $T$. In the
normalization $v_T(t)=1$, the valuation of the $j$th coefficient
of $Q(t+X)$ for $j\ge1$ is
$$
 \min_{k\ge j}\left(256v\left({k\choose j}Q_k\right)+k-j\right).
$$
The terms have distinct valuations modulo 256. Unknown terms have
valuation at least $28\cdot256$, above the lower hull. The vertices
are $(1,2142),(4,1848),(16,1440),(64,768),(256,0)$. This verifies
$v_T(Q'(t))=2142$ directly.

## 6. Ramification of the splitting field at 2

This argument uses upper numbering with the tame break at zero.
See [J. W. Jones, §§1.1–1.2](https://hobbes.la.asu.edu/papers/simple2.pdf)
for the relation to discriminant slopes, which are upper breaks
plus one. We give the calculation because a root field discriminant
by itself does not give the discriminant of its normal closure.

The distances from $t$ to its other conjugates, measured by $v_T$,
come from the slopes in section 5.

| Distance valuation | Number of conjugates |
| ---: | ---: |
| 4 | 192 |
| 14 | 48 |
| 34 | 12 |
| 98 | 3 |

Pass to the maximal unramified part of the local normal closure
over $K_2$. This preserves the positive breaks and the Eisenstein
polynomial stays irreducible. Write $I$ for inertia and $H_0$ for
the stabilizer of $t$ in $I$. With $z$ a uniformizer upstairs and
$w$ its normalized valuation, write $i(g)=w(gz-z)$ and $i(1)=\infty$.
For a subgroup $A$ put
$$
 R_A(y)=|A|^{-1}\sum_{g\in A}\min(i(g),y).
$$
In particular $R_I(y)-1$ is the upper parameter corresponding to
lower parameter $y-1$ for $y\ge1$.

For a nonidentity coset $C=gH_0$, set $m_C=\max_{a\in C}i(a)$.
Then
$$
 \delta_C=v_T(gt-t)=|H_0|^{-1}\sum_{a\in C} i(a)=R_{H_0}(m_C).
$$
For the first equality after the distance, evaluate the conjugate
of the minimal polynomial of $z$ over the fixed field of $H_0$ at
$z$. The product of the differences has valuation $\sum_{a\in C}i(a)$.
Subtracting the original polynomial, the constant term gives
$w(gt-t)$ because it is the difference of conjugates of a uniformizer
of that fixed field. Indeed any integral element there is a polynomial
in $t$ over the unramified integers, so its difference has at least
this valuation. For another uniformizer the reverse inequality follows
by exchanging generators. Each positive-degree term has an extra
factor of $z$. Finally choose $g$ attaining the maximum. Then
$i(gh)=\min(m_C,i(h))$ by the ultrametric inequality and maximality.

Use $\delta_{H_0}=\infty$. The same calculation with a cutoff gives
$$
 R_I(y)=\frac1{256}\sum_C \min(\delta_C,R_{H_0}(y)).
$$
The cosets meeting the group at cutoff $y$ are exactly those with
$\delta_C\ge R_{H_0}(y)$. Substituting the four finite distances
therefore gives the four visible upper breaks over $K_2$,

$$ 3,\quad 11/2,\quad 27/4,\quad 31/4. $$

At each break the orbit of the chosen root under the filtration
shrinks by a factor of four. The last break is the last of the full
local group. A normal subgroup fixing that root fixes all its
conjugates by transitivity. Faithfulness then makes it trivial.
The conjugate splitting field has the same last break, and Herbrand's
quotient theorem gives this break for the compositum over $K_2$.
The quadratic extension $K_2/\mathbf Q_2$ has break 2, so the last
upper break over $\mathbf Q_2$ is $2+(31/4-2)/2=39/8$.
The different divided by the ramification index is strictly less
than the largest break plus one, by the ramification group formula
(or the weighted mean of slopes). This proves
$\operatorname{rd}(L)<2^{47/8}$ unconditionally. It matches the
bound in [Dembélé, Proposition 4](https://arxiv.org/pdf/0811.4379#page=5).
The later [local calculation](local-d197.md) gives equality in
Serre's sharper bound using the group determination.

### Additional consequences in the projective case

Assume here that $G$ is the semilinear candidate. Write $F_2$ for
the completion of $F$ at 2. The local extension $F_2/K_2$ is cyclic
quartic with breaks 4 and 6. For instance its quadratic step over
$K_2$ is generated by $\sqrt{2+\pi}$ with different exponent 5.
The next quadratic step adjoins $\sqrt{2+\sqrt{2+\pi}}$ with
different exponent 9. Both polynomials are Eisenstein. The relative
different exponent for the quartic is $2\cdot5+9=19$.
The first break comes from the quadratic quotient. The different
formula $3(4+1)+(b-4)=19$ gives second lower break $b=8$, hence
second upper break $4+(8-4)/2=6$.

The unique quadratic step has break 4, absent in the visible list
for $T$. Thus $T$ and $F_2$ are disjoint even after unramified base
change. Indeed, containment of that quadratic step would force a
drop at 4 in the orbit filtration on the cosets of $H_0$ by the
quotient theorem. Consequently the inertia over $F_2$ acts transitively
on the 256 roots. The decomposition group over $F_2$ fixes the single
other root and lies in the affine subgroup of $S$. Its multiplier
map has odd image. The tame inertia image under this abelian character
is trivial since the residue field has order 2. Thus inertia is the
full additive group of $\mathbf F_{256}$.

The multiplier image of the decomposition group over $F_2$ has
order dividing 3. A lift in inertia over $K_2$ of a generator of
$\operatorname{Gal}(F_2/K_2)$ acts on multipliers by fourth powering
after choosing the generator appropriately. Conjugation by inertia
acts trivially on the unramified quotient. This gives $a^4=a$ for
every multiplier $a$.

This image is nontrivial. Above upper parameter 6 the groups lie
in the translations and their orbit sizes give their orders. At
the last break the group drops from order 4 to 1. The corresponding
lower ramification quotient injects into the additive residue field
upstairs by the leading coefficient of the action on a uniformizer.
Residue degree one is impossible, so it is three.

In fact all four drops on the 256 letters give the drops in the
translation subgroup. Move the distinguished fixed point to infinity.
For a given ramification group let $V$ be its translations. Its
elements have the form $x\mapsto a x^{4^j}+b$. The decomposition
group contains a pure scalar $c$ of order 3 since it contains all
translations. Normality and $c^4=c$ show $(c-1)b\in V$ by taking a
commutator. As $V$ is stable under $c$, it is an $\mathbf F_4$-space,
so $b\in V$. Its orbit of zero is therefore precisely $V$.
Converting parameters via the inverse Herbrand function of
$F_2/K_2$ gives upper breaks $3,7,11,15$ over $F_2$, each with
multiplicity two. The unramified character of order 3 and the
upper triangular local action agree with the ordinary description
in [Dembélé, §3](https://arxiv.org/pdf/0811.4379#page=5).
This paragraph is conditional on the group case, and supplies no
global modularity theorem.
