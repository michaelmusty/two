## 5. The real and dyadic places

It remains to prove the assertions on signatures and discriminants
in Theorem B. We first compute in the degree-514 field $M$. To pass
to its Galois closure $L$ we will use the distances between conjugate
uniformizers and then the action of cyclotomic inertia on quadratic
characters.

### 5.1. The real places

Write $a_j=[X^{257-j}]f$. If $f$ had only real roots at a given
embedding, Newton's inequality at index 6 would give
$$
        6\cdot251\,a_6^2-7\cdot252\,a_5 a_7\ \ge\ 0 .
$$
Indeed, differentiate 250 times, reverse the resulting polynomial
of degree seven, then differentiate five times. Real-rootedness
persists at each step, and the inequality is the discriminant
condition for the resulting quadratic. Here $a_7\ne0$.

For our coefficients the expression on the left is negative at
**both** embeddings. Writing it as $a+b\pi$, the
[integer check](check31.py) gives $a<0$ and $a^2>2b^2$. Thus complex
conjugation acts nontrivially on each block. Since $F$ is totally
real, both actions are involutions in $S$. Each nonidentity
involution in characteristic two has a single eigenline, hence
exactly one fixed point on the projective line. The signature of
$M$ is therefore $(2,256)$.

### 5.2. A local equation for the root field

Use a fixed embedding into $\overline{\mathbf Q}_2$. Write $K_0$
and $F_0$ for the completions of $K$ and $F$. Normalize $v$ on $K_0$
by $v(\pi)=1$. The lower Newton polygon of $f$ has vertices
$(0,124),(1,80),(257,0)$. The first segment gives a single root
$r\in K_0$ of valuation 44. Write $h=f/(X-r)$.

We give the computational details that certify the local algebra
$K_0[X]/(h)$. The point of the calculation is to replace its
generator $x=X\bmod h$, of valuation $5/16$ at every root, by a
uniformizer $t$.

1. The [linear factor calculation](../../dembele/pivot/theta/dyadic193.py)
   finds $r_0$ of valuation 44 with $v(f(r_0))\ge768$ and
   $v(f'(r_0))=80$. Hensel's lemma gives $r$ and hence the
   coefficients of $h$ modulo $\pi^{688}$.
2. The [basis data](../../dembele/pivot/results/theta_d193/dyadic.json)
   specify monic polynomials $p_i$ of degree $i$ and integers $d_i$
   for $0\le i<256$. Put $e_i=p_i(x)/\pi^{d_i}$. In particular
   $e_0=1$ and $t=e_{247}=p_{247}(x)/\pi^{166}$. We use the $e_i$
   as a basis over $K_0$ by triangularity. At this stage there is
   no assumption on integral bases or irreducibility.
3. For each $i$, reduce $p_i p_{247}$ modulo $h$, then express the
   remainder in the monic basis $p_j$ by descending degree. Divide
   coordinate $j$ by $\pi^{d_i+166-d_j}$ to obtain the matrix of
   multiplication by $t$ in the $e_i$ basis. The
   [calculation](../../dembele/pivot/theta/eisenstein193.py)
   verifies that all entries are integral. The largest $d_i$ is 168,
   so at most 336 digits of precision are lost. We retain 28.
4. Form the coordinates of $1,t,\ldots,t^{256}$ by multiplication.
   The first 256 rows have unit determinant. Solving for the last
   gives the [monic equation](../../dembele/pivot/results/theta_d193/eisenstein.json)
   $R(t)=0$ of degree 256, with coefficients known modulo
   $\pi^{28}$. The unit determinant ensures the exact relation is
   defined over the valuation ring. Every nonleading coefficient
   vanishes modulo $\pi$ and the constant term has valuation one.

For reproducibility, the 97 rows of the basis data encode the
polynomials as follows. Start with the single pair $(1,0)$ and
$\phi=X$. For a row with entries `step` $e$, `value` $w$,
`index` $i$ and `power` $k$, replace the current list of pairs
$(p,u)$ by the lists $(p\phi^j,u+jw)$ for $j=0,\ldots,e-1$,
concatenated in that order. Set $\phi$ for the next row to
$\phi^e-\pi^k p_i$ using index $i$ in the old list, starting at zero.
Take floors of the final second coordinates to obtain $d_i$.
Polynomial arithmetic in this recipe may be performed modulo
$\pi^{768}$. Only the checks in steps 3 and 4 are needed to
justify the resulting choice.

By Eisenstein's criterion $T=K_0[X]/(h)$ is a totally ramified field
of degree 256, with ring of integers generated over $\mathcal O_{K_0}$
by $t$. Normalize $v_T(t)=1$. Writing $R(X)=\sum_k R_k X^k$, we have
$$
 v_T([X^j]R(t+X))=
 \min_{k\ge j}\left(256v\left(\binom{k}{j}R_k\right)+k-j\right)
 \qquad (1\le j\le256).
$$
For fixed $j$ the summands have distinct valuations modulo 256.
Undetermined terms have valuation at least $28\cdot256$. The lower
hull has vertices
$$
       (1,2142),\ (4,1848),\ (16,1440),\ (64,768),\ (256,0).
$$
In particular $v_T(R'(t))=2142$, the different exponent. The local
algebra of $M$ over $K_0$ is $K_0\times T$. Since $K$ has discriminant
8 and its dyadic prime has norm 2, the tower formula gives
$$
                     |\operatorname{disc}(M)|
                    =2^{3\cdot257+2142}=2^{2913}.
$$

### 5.3. From conjugate distances to upper breaks

Write $E_0$ for the completion of $E$, the normal closure of $T/K_0$.
It contains $F_0$. We use the upper numbering with tame break zero,
as in [Sharifi, Section 6.5](https://www.math.ucla.edu/~sharifi/notes/algnum-ch06.html).
The slopes of the polygon in Section 5.2 give the valuations
$v_T(t'-t)$ for the other conjugates $t'$ of $t$.

| Distance valuation | 4 | 14 | 34 | 98 |
|:---|---:|---:|---:|---:|
| Number of conjugates | 192 | 48 | 12 | 3 |
| Corresponding upper break over $K_0$ | $3$ | $11/2$ | $27/4$ | $31/4$ |
| Orbit size just after the break | 64 | 16 | 4 | 1 |

We justify the last two rows because $T/K_0$ need not be normal.
Pass to the maximal unramified subextension $K'$ of $E_0/K_0$.
The polynomial $R$ remains Eisenstein. Inertia $I$ acts transitively
on the 256 conjugates, with stabilizer $J$ of $t$. For a uniformizer
$z$ of $E_0$ and its normalized valuation $w$, put
$i(g)=w(gz-z)$ and $i(1)=\infty$. For $A=I,J$ set
$$
              r_A(y)=\frac1{|A|}\sum_{g\in A}\min(i(g),y).
$$
For $y\ge1$ the upper parameter corresponding to lower parameter
$y-1$ is $r_I(y)-1$.

For a coset $C=gJ\ne J$ put $m_C=\max_{a\in C}i(a)$. We have
$$
 \delta_C=v_T(gt-t)=\frac1{|J|}\sum_{a\in C}i(a)=r_J(m_C).
$$
Indeed let $p(Z)=\prod_{h\in J}(Z-hz)$. Evaluating $g(p)$ at $z$
gives the valuation sum in the numerator. Comparing with $p(z)=0$,
the constant coefficient of $p$ is a uniformizer of $K'(t)$. Its
difference from its conjugate has valuation $w(gt-t)$. To see this,
every integral element of $K'(t)$ is a polynomial in $t$ over the
integers of $K'$, so its difference has valuation at least $w(gt-t)$.
For another uniformizer one can interchange the two generators.
All positive powers of $z$ raise this bound strictly. Finally
$w|_T=|J|v_T$. For the last equality choose $g$ attaining $m_C$.
Then $i(gh)=\min(m_C,i(h))$ by the ultrametric inequality, using
maximality when the two arguments coincide.

The same averaging with a cutoff, taking $\delta_J=\infty$, gives
$$
                  r_I(y)=\frac1{256}\sum_C\min(\delta_C,r_J(y)).
$$
The cosets meeting the lower group at $y-1$ are exactly those with
$\delta_C\ge r_J(y)$. Substituting the four finite distances for
$r_J(y)$ gives the table. The last entry is the last break of
$E_0/K_0$. Once a ramification group fixes $t$, normality makes it
fix all conjugates, and they generate $E_0$ over $K_0$.

### 5.4. Inertia over the cyclotomic field

The two quadratic steps from $K_0$ to $F_0$ successively adjoin
$\sqrt{2+\pi}$ and $\beta=\sqrt{2+\sqrt{2+\pi}}$, choosing compatible
roots so $\beta=\zeta_{32}+\zeta_{32}^{-1}$. Their Eisenstein equations
give different exponents 5 and 9. Thus $F_0/K_0$ is cyclic quartic
of different exponent 19. The quadratic quotient has break 4.
For the second lower break $b$ we get $3(4+1)+(b-4)=19$, whence
$b=8$. The upper breaks are 4 and 6.

Even over $K'$, the fields $K'(t)$ and $K'F_0$ are disjoint over
$K'$. Otherwise $K'(t)$ would contain the unique quadratic step of
$K'F_0/K'$. By compatibility of upper numbering with quotients,
the orbit of $t$ would then shrink at 4, as its projection onto
the two embeddings of that step shrinks there. This contradicts
the table. It follows that inertia over $F_0$ still acts transitively
on the 256 conjugates.

The decomposition group over $F_0$ lies in $S$ and fixes the
remaining root $r$. Taking $r$ to infinity puts the group in the
affine group $x\mapsto ax+b$ on $\mathbf F_{256}$. The multiplier
$a$ has odd order. Its restriction to wild inertia is trivial,
and its restriction to tame inertia is trivial as well. Indeed
Frobenius conjugates tame inertia by squaring because the residue
field of $F_0$ is $\mathbf F_2$, whereas the multiplier group is
abelian. Transitivity now forces inertia over $F_0$ to be the
full group of translations.

The multiplier group identifies with the unramified quotient.
An inertial lift over $K_0$ of a suitable generator of
$\operatorname{Gal}(F_0/K_0)$ acts by fourth powering on multipliers
by Section 3. It acts trivially on the unramified quotient.
Thus $a^4=a$, so the residue degree divides three. To exclude
residue degree one, observe that above upper parameter 6 over $K_0$
the ramification groups lie in the translations. On the 256 letters
their orders equal their orbit sizes. The last nontrivial group
has order four, hence so does the last lower ramification quotient.
This quotient embeds in the additive group of the residue field
by taking the leading coefficient of $gz-z$ at the last break.
The residue degree must therefore be three.

Let $N/F_0$ be the unramified cubic extension. Then $E_0/N$ is
totally ramified and elementary abelian of rank eight. Its last
upper break is 15. Indeed the inverse Herbrand function of $F_0/K_0$
sends $31/4$ to $4+2(6-4)+4(31/4-6)=15$, and the unramified
step does not change positive breaks. The same conclusions hold
for the completion of $E^\iota$ at the chosen place.

### 5.5. The compositum and the exact root discriminant

We follow the conductor count in
[Serre's supplement, pp. 7–8](https://arxiv.org/pdf/0811.4379#page=7).
In Serre's notation the largest possible contribution occurs when
$c_1=16$ and $m=8$. For the field of our polynomial we can decide
both issues. The last break computed above gives the largest
conductor, and the action of a cyclotomic automorphism will force
all eight steps of the filtration.

Write $L_0$ for the completion of $L$. Over $N$ it is the compositum
of the two elementary abelian extensions just obtained. Its quadratic
character space $X\subset N^\times/N^{\times2}$, under Kummer theory,
has dimension at most 16. The group $C=\operatorname{Gal}(N/F_0)$
acts on each of the two translation groups by a scalar of order three.
Thus for a generator $c$ of $C$, $1+c+c^2$ kills both dual spaces
and hence their sum $X$. We show that all 16 dimensions occur.

Normalize $v_N(\beta)=1$, so $v_N(2)=8$ and the residue field is
$\mathbf F_8$. Classes in $X$ have even valuation since the valuation
parity map is $C$-invariant. We may represent them by units congruent
to 1 modulo $\beta$, since squaring is bijective on the residue field.
Call the valuation of the difference from 1 the depth. At an even
depth below 16 one can remove the leading term by dividing by a
square. At an odd depth below 16 this is impossible, since the first
term below depth 16 of $(1+y)^2-1$ for $v_N(y)>0$ has even valuation.

For odd $j=2h+1<16$ and a unit $a$, the class of $1+a\beta^j$
has conductor exponent $17-j$. Indeed
$(\sqrt{1+a\beta^j}-1)/\beta^h$ satisfies the Eisenstein equation
$$
                    Z^2+(2/\beta^h)Z-a\beta=0,
$$
whose derivative gives different exponent $16-2h$. At depth at
least 16 the substitution $(\sqrt{1+a\beta^{16}}-1)/2$ instead
gives an equation with unit derivative, so at most an unramified
extension occurs.

The last break 15 supplies a quadratic character of conductor
exponent 16, hence a class of depth one. Now $N$ is the compositum
of $F_0$ and the unramified cubic extension of $\mathbf Q_2$.
Let $\tau$ act by cubing $\zeta_{32}$ before restriction to $F_0$
and fix the unramified cubic field. Since $L_0/\mathbf Q_2$ is
Galois, $\tau$ preserves $X$. We have
$$
             \tau\beta=\beta^3-3\beta,\qquad
             \tau\beta/\beta=1+\beta^2-4.
$$
If a unit $u$ has odd depth $j\le13$, then $\tau(u)/u$ has
depth $j+2$. To see this, expand $u$ in powers of $\beta$ using
residue representatives in the unramified cubic field. The leading
coefficient at depth $j$ contributes $j$ times that coefficient
at depth $j+2$, while higher terms do not contribute there.

Starting from depth one we therefore obtain a nonzero graded piece
of $X$ at every odd depth through 15. Its leading residues form a
$C$-stable subspace of $\mathbf F_8$ killed by $1+c+c^2$, which acts
as the trace to $\mathbf F_2$. The trace kernel has dimension two
and contains no nonzero $C$-fixed vector. Each of our eight pieces
thus has dimension two. They exhaust the upper bound of 16 and leave
no unramified quadratic character. In particular $L_0/N$ is totally
ramified.

There are $3\cdot4^{j-1}$ characters of conductor exponent $2j$
for $1\le j\le8$. The conductor-discriminant formula gives the
relative different exponent
$$
                  \sum_{j=1}^8 2j\cdot3\cdot4^{j-1}=1\,004\,886 .
$$
The different exponent of $F_0/\mathbf Q_2$ is $4\cdot3+19=31$.
The unramified step to $N$ preserves it. Since $L/\mathbf Q$
is Galois and unramified at all odd primes, the logarithm to base
two of its root discriminant is the local different exponent divided
by the ramification index. Thus
$$
       \log_2\operatorname{rd}(L)=
       \frac{31}{8}+\frac{1\,004\,886}{8\cdot4^8}
                    =\frac{1\,518\,251}{262\,144}.
$$
This completes the proof of Theorem B.
