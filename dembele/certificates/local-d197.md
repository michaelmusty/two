# Real places and the discriminant of the splitting field

20 December 2026. D197. Use the notation of the [field proof](field-d193.md).
Section 1 only needs the polynomial. Sections 2 and 3 use the
[group proved in D196](group-d196.md) and the local calculation of D193.

## 1. Exactly two real roots

The [real-root calculation](../pivot/theta/signature197.py) works in
$\mathbf Z[\sqrt2]$. Every root has absolute value below $2^{408}$.
For each embedding, apply Descartes' rule on the two intervals
parametrized by $X=\pm 2^{408} t$ for $0<t<1$.
In the degree-$n$ Bernstein basis with $n=257$ the coefficients of
$t^i$ at positions $j\ge i$ are $\binom ji/\binom ni$ by the binomial
theorem. Clear the denominators and bisect by de Casteljau's rule,
adding successive adjacent coefficients and scaling by powers of two.
A sign is exact by comparing squares of integers. Substituting
$t=u/(1+u)$ and multiplying by $(1+u)^n$ shows why Bernstein sign
variations give the Descartes count on each open subinterval.
All endpoints are checked to be nonroots. A leaf with zero or one
variation gives the exact count.

The [four trees](../pivot/results/theta_d197/real.json) give one
positive root and no negative root in each embedding. Thus the
degree-514 root field has signature $(2,256)$, and its Galois closure
is totally complex. On each block complex conjugation fixes one
letter and exchanges 128 pairs.

## 2. The full local character space in the projective case

Let $F_2$ denote the dyadic completion of $\mathbf Q(\zeta_{32})^+$,
and let $M$ be its unramified cubic extension. In the projective
case [D193, section 6](field-d193.md#additional-consequences-in-the-projective-case)
gives $M$ inside each local splitting field. Over $M$ each extension
is elementary abelian of rank eight, with last upper break 15.
Their compositum $L_2$ is again elementary abelian over $M$, of
rank at most 16. It is Galois over $\mathbf Q_2$.

Let $X$ be its space of quadratic characters, identified with a
subspace of $M^\times/M^{\times2}$. The cubic Galois group $C$ of
$M/F_2$ acts without invariants on each of the two eight-dimensional
spaces by the nontrivial scalar action in D193. Their sum also has
no invariants by averaging. Thus $X$ lies in the nontrivial part
$Y^-$ of the square classes. See
[Serre's supplement, pp. 7–8](https://arxiv.org/pdf/0811.4379#page=7).
Here we show that **$X=Y^-$**.

Normalize $v_M(\beta)=1$ for $\beta=\zeta_{32}+\zeta_{32}^{-1}$.
The residue field is $\mathbf F_8$ and $v_M(2)=8$. Write an element
of $Y^-$ as a unit congruent to 1 modulo $\beta$, using invariance
of the valuation parity and bijectivity of squaring on the residue
field. If its leading depth $j$ is even and below 16, multiplication
by a square removes that term. At odd depth $j<16$ a leading term
cannot be removed, since the first term of $(1+y)^2-1$ below depth
16 has even valuation. For $j=2h+1<16$, write the class as
$1+b\beta^j$ with $b$ a unit. Then
$$
     t=(\sqrt{1+b\beta^j}-1)/\beta^h
$$
satisfies an Eisenstein polynomial $t^2+(2/\beta^h)t-b\beta=0$.
Its different exponent, and hence the conductor of the quadratic
character, is $16-2h=17-j$. At depth 16 or greater the substitution
$(\sqrt{1+b\beta^{16}}-1)/2$ gives a polynomial with unit derivative
and at most an unramified quadratic extension.

Since the last break over $M$ is 15, $X$ contains a character of
conductor 16, thus of depth 1. Indeed some character is nontrivial
on the last group and upper numbering respects the quotient.
Take $\tau$ generating the order-eight inertia subgroup of
$\operatorname{Gal}(M/\mathbf Q_2)$, acting as cubing on the
cyclotomic parameter and fixing the unramified cubic subfield.
Then
$$
 \tau\beta=\beta^3-3\beta,\qquad
 \tau\beta/\beta=1+\beta^2-4 .
$$
The space $X$ is stable under $\tau$ by normality. For a unit of
odd leading depth $j\le13$, the quotient of its transform by itself
has leading depth $j+2$. Expand in powers of $\beta$ with coefficients
fixed by $\tau$, using representatives from the unramified subfield.
The leading term contributes its own nonzero residue times
$j\beta^{j+2}$ and the higher terms have larger depth. The resulting
odd leading depth survives passage to square classes.

Thus $X$ meets every odd depth $1,3,\ldots,15$. Its leading residues
at each such depth span at least two binary dimensions. They form a
nonzero $C$-stable subspace of $\mathbf F_8$ killed by $1+c+c^2$ for
a generator $c$ of $C$. This kernel has dimension two and contains
no nonzero fixed vector. The lower bound of 16 dimensions equals
the upper bound from the two factors. This also shows that the
extensions over $M$ are disjoint and totally ramified in compositum.

## 3. Exact exponent in the projective case

There are $3\cdot4^{j-1}$ characters of conductor $2j$ for each
$1\le j\le8$. The conductor-discriminant formula gives different
exponent $\sum_{j=1}^8 2j\cdot3\cdot4^{j-1}=1004886$ over $M$.
The ramification index over $\mathbf Q_2$ is $8\cdot4^8=2^{19}$
and the residue degree is 3. The field $F$ has discriminant $2^{31}$
by the tower of quadratic steps of D193. Consequently
$$
 \log_2\operatorname{rd}(L)=
 \frac{31}{8}+\frac{1004886}{8\cdot4^8}
 =\frac{1518251}{262144}.
$$
This gives $\operatorname{rd}(L)=55.394388728\ldots$ and
$|\operatorname{disc}(L)|=2^{13041278786884950}$.
The root discriminant attains the upper bound calculated by
[Serre](https://arxiv.org/pdf/0811.4379#page=8).
This is the exact value for the explicit polynomial. The
[comparison with Dembélé's field](identification-d199.md) is separate.
