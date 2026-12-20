# The Tate pairing recovers the two axes used in the polynomial

20 December 2026. D212. Use $p=673$, $k=\mathbf F_{p^{17}}$ and
$\Phi$ for arithmetic $p$-Frobenius. In the coordinates of
[script 12](../pivot/12_enumerate_Vb_modp.m) set
$$
 g(X)=X^8+X^7+X^6+X^4+X^2+X+1,\qquad
 k'=\mathbf F_2[t]/(g(t)).
$$
An integer mask encodes coefficients in ascending powers of $t$,
starting with the low bit. The two generators give a space
$V=(k')^2$ on which $\Phi=t$. The [D186 calculation](weil-y-d186.md#weil-pairing-and-possible-scalar-actions)
left 136 unordered pairs of isotropic axes. Precision tests selected
one pair in [D188](grouping-d188.md).

**New check.** Use just the two generators and their Frobenius
translates. The geometric Tate pairing, compared to the Weil
pairing, gives the following operator in column convention over $k'$.
$$
             U=\begin{pmatrix}172&62\\109&222\end{pmatrix}.
$$
Its only eigenlines have slopes **132 and 203**, with eigenvalues
**93 and 47** respectively. This calculation never reads the
recognized degree-257 polynomial, the higher precision values, the
D188 selection or the Hecke polynomials. Independently the Hecke
polynomial at 673 predicts exactly the eigenvalue set $\{47,93\}$.

**Consequence under the D209 endomorphism hypothesis.** The two
generators span the actual Dembélé summand with Frobenius of order
17 on $B[2]$. Its scalar action forces precisely the grouping used
for the polynomial. The line set is then stable over
$\mathbf Q(\sqrt2)$. This resolves the choice of axes under that
hypothesis. One must still prove the hypothesis and link the
recognized algebraic data to the geometric values.

## 1. Inputs and the norm to the base

We use the mod-673 model and section spaces of
[D186](weil-y-d186.md#a-rational-evaluation-point) with the
previously constructed torsion representatives. The identification
with the reduction of the explicit cubic uses the earlier change
of generator in [script 32](../pivot/32_canonical_cubic.m) and
[script 34](../pivot/34_assemble_cubic.m), followed by the contents
of D179. Only the special fibre is needed for the pairing.
The [script 08 results](../pivot/results/torsion_points673_log.txt)
include $2T=0$ and $g(\Phi)T=0$ on the generators. We take those
Jacobian calculations and the script 12 export of the sections
as inputs. The rank-16 Weil matrix checks independence. The new
computations do not rebuild the original Jacobian arithmetic.

For a separate check that the two classes belong to the norm
kernel put $P=P_{32}$ and $M=\pi^*(22P)$ on $Y$. For each class
$T$, the six products of three basis sections of $M+T$ after a
chosen trivialization of $2T$ are given in $H^0(Y,2M)$. Taking
the fibre trace and the leading coefficient at $P$ gives a
symmetric matrix of rank two. The fibre has one simple and one
double point. Its trace is the sum of the two evaluations weighted
by 1 and 2 respectively, in compatible local frames. Hence the
radical is exactly the space of sections vanishing at both points.
Take a nonzero radical section $r$.

Write $r^2$ for its product under the trivialization. The norm
of $r^2$ is a section in $L_C(132P)$ vanishing at $P$ as a
section, hence belongs to $L_C(131P)$. Evaluate at 116 distinct
complete split fibres. The [norm script](../pivot/theta/norm212.m)
checks that the evaluation of $L_C(131P)$ has rank 116 by
multiplying sections of $88P$ and $43P$. By Riemann–Roch this
is the full dimension, so these evaluations determine a section
uniquely.

The same script finds $u\in L_C(65P)$ such that
$$
                    \operatorname{Nm}(r^2)=c u^2,\quad c\ne0 .
$$
To find $u$, let $s$ be the first basis section. Solve
$u\operatorname{Nm}(rs)=v\operatorname{Nm}(r^2)$ at the 116 points
for $u,v$ in $L_C(65P),L_C(66P)$ respectively. This is only a
search. The actual proof is a separate equality test of the squares,
which belong to the injectively evaluated space above.
If $E_r$ is the zero divisor of $r$, taking divisors gives
$2(\pi_*E_r-66P)=2\operatorname{div}(u)$, so $\pi_*T=0$.
The [two checks](../pivot/results/theta_d212/norm.log) succeeded.
As the norm composed with pullback is multiplication by three, the
norm kernel on 2-torsion identifies with the 2-torsion of
$B=J_Y/\pi^*J_C$, and is orthogonal to the pullback summand.

## 2. Extracting a first-order Frobenius action

Let $W(T,S)$ denote the binary exponent of the Weil pairing, and
$A(T,S)$ the binary exponent of the reduced Tate pairing on the
same two rational 2-torsion classes over $k$. With $2Q=S$ the
second pairing is
$$
               A(T,S)=W(T,(\Phi^{17}-1)Q).
$$
Changing $Q$ by any 2-torsion point does not change this pairing
because $T$ is fixed by $\Phi^{17}$. The right side uses the
ambient Weil pairing. See [Bruin, sections 3–4 and Theorem 4.1](https://pub.math.leidenuniv.nl/~bruinpj/tate-pairing.pdf#page=5)
for the comparison with divisor evaluation. In order two the
orientation of the sign has no effect.

On $V$ let $U$ be determined by $W(T,US)=A(T,S)$. This definition
works even when the ambient Kummer representative is only defined
up to coinvariants. No 4-torsion point needs to be constructed.
Since the restriction of $W$ is nondegenerate, this determines
the projection uniquely. Frobenius preserves both forms, so $U$
commutes with $\Phi$ and is linear over $k'$.

**Divisor calculation.** With the notation of
[script 53](../pivot/theta/53_Y_pairing.m), evaluate the function
$J_T/b^2$ with divisor $2(E_T-E_b)$ on the divisor $E_S-E_a$.
The determinant formula gives
$$
  u=\frac{\det(C_T\Pi_S)}
          {\det(P_S)^2\det(C_{T,\mathrm{last}})},\qquad
  v=\frac{\det(C_S\Pi_T)}{\det(C_{S,\mathrm{first}})} .
$$
Here $v$ evaluates $J_S/a^2$ on $E_T-E_b$. In the quotient for
$E_S$, multiplication by $b^2$ gives the last block $P_S^2$.
On $E_a$ only the last block survives. For the other ratio $a^2$
gives the identity on the quotient and the first block survives
on $E_b$. The Weil sign is $u/v$ and the Tate sign is
$u^{(\#k-1)/2}$. The [new script](../pivot/theta/tate212.m)
checks all denominators, verifies $u^2=v^2$ and evaluates the
square classes. Replacing the sections defining the two divisors
and repeating gives the same answers, including on the diagonal.

The [Magma output](../pivot/results/theta_d212/tate.log) gives
all 17 shifts for the four ordered pairs of generators. In the
basis $x,\Phi x,\dots,\Phi^7 x,y,\dots,\Phi^7 y$, simultaneous
translation of the arguments gives both binary matrices. The
[replay](../pivot/theta/tate212.py) checks every shift against
the first eight and every Weil sign against D186. Both matrices
have rank 16. Multiplication $W^{-1}A$ gives $U$ above. The
[independent test](../pivot/theta/test_212.py) solves
$W(\cdot,\lambda v)=A(\cdot,v)$ on **each** of the 257 slopes
without computing that inverse. Only the stated two work.

## 3. Independent prediction modulo eight

Assume from here that $\operatorname{End}^0_F B$ contains a
degree-48 field, so [D209](prym-d209.md) applies. By
[D211](sextic-d211.md#2-which-integral-operator-to-look-for)
the operator $a_{31}$ acts integrally on $T_2 B$. Each nonzero
octic at 31 occurs simply in the degree-48 Hecke polynomial.
Consequently the corresponding primary summands of the Tate
module are free of rank two over the integers in the unramified
extension of $\mathbf Q_2$ of degree eight, as in
[D51](target-realization.md#2-the-integral-all-hecke-congruence).

Write $h$ for the [degree-48 Hecke polynomial at 673](../pivot/results/hecke673_polys.m).
On the rational Tate module the Frobenius polynomial is
$$
                  P(X)=X^{48}h(X+673/X).
$$
Modulo two its factor $g$ occurs twice and the gcd with
$X^{17}-1$ is $(X+1)g$. The two rank-16 summands above are the
two residual Dembélé systems. At the prime of order 17 in
[the comparison](labels-d198.md#4-comparison) one system has
Frobenius of order 17. Its two eigenvalues are reciprocal and
both have binary degree eight. They are conjugate by raising to
$16$ modulo 17. The gcd therefore makes their common polynomial
$g$. This accounts for the full $g$-primary part. Section 1 and
the Weil rank show that $V$ is exactly this summand.

On its rank-16 Tate lattice $\Phi^{17}-1$ is divisible by two.
The operator induced by $(\Phi^{17}-1)/2$ modulo two equals $U$.
Indeed lift the second argument to this lattice and take its
image modulo four as the half $Q$ in section 2. The quotient
lattice and the norm kernel identify integrally at two since
three is invertible.

For an independent eigenvalue test lift $t$ to its Teichmüller
representative $w$ modulo eight. Concretely in
$(\mathbf Z/8)[r]/(g(r))$ use $w=r^{256}$, with the same 0 and
1 coefficients in $g$. The code checks $w^{17}=1$. There are
two Frobenius roots reducing to $t$, both in the unramified
degree-eight field since the two eigenvalues on the rank-two
module have distinct reductions. For a root $w(1+2z)$, the
reduction of $((w(1+2z))^{17}-1)/2$ is $\bar z$. The Taylor
calculation with **integer polynomial** $P$ gives, in masks,
$$
                 P(w+2wZ)/4 \bmod 2 = 79+96Z+50Z^2 .
$$
The constant and linear terms before division are divisible by
four. Higher terms starting at degree three vanish modulo eight.
The two roots in $k'$ are 47 and 93. The nonvanishing leading
term and the two distinct roots show that each occurs once,
by the product formula over the two roots above $t$ with the
other factors units. A second check tries every mask $z$ in
$P(w+2wz)$ modulo eight without derivatives. The unordered pair
matches section 2.

## 4. Why these are precisely the required axes

The Hecke scalar field $H=\mathbf F_{256}$ on $V$ commutes with
$\Phi$ and $U$, since the scalar action lifts integrally on the
rank-two lattice. It is self-adjoint for the Weil pairing on the
norm kernel. Indeed the polarization on that kernel induces a
positive involution on its rational $F$-endomorphism algebra, the
totally real field of D209. Such an involution fixes the field
pointwise by positivity at the real embeddings. The restriction
of the polarization is nondegenerate at two by the norm splitting.
Integral scalar actions on the summand can be taken from the
operator at 31 and its polynomials.

Thus each of the two distinct $U$-eigenlines over $k'$ must be
an $H$-line. On each line $H$ acts by an embedding into $k'$.
Identify the first embedding with the identity. The second must
be $z\mapsto z^{16}$. In fact on each line self-adjointness and
alternation give zero pairing since every scalar is a square,
so the mutual pairing is perfect. The adjoint of $t=\Phi$ for
this pairing is $t^{-1}=t^{16}$. This determines the second
embedding since $t$ generates $k'$. The finite calculation also
tests all eight possibilities directly.

Taking $v=(1,132)$ and $w'=(1,203)$ therefore gives exactly the
lines
$$
          \{zv+s z^{16} w':z\in k'\}\quad(s\in k'),\qquad k'w'.
$$
This is the partition used by [D190](quadratic-d190.md).
Interchanging the axes leaves it unchanged. The two simple
summands are interchanged by odd powers of a generator of
$\operatorname{Gal}(F/\mathbf Q)$ by the all-Hecke comparison.
The sum is stable by the rational projector of D211. Each simple
summand is thus stable over $\mathbf Q(\sqrt2)$, and its scalar
field, the commutant of the full simple image, is normalized by
that Galois group. In particular the set of 257 lines is stable
over $\mathbf Q(\sqrt2)$.

## 5. Remaining equality

Under the same hypothesis the normalized values on the **actual**
torsion points give Galois-equivariant line sums by
[D186](theta-proposal-d186.md#1-normalize-before-summing).
If one such sum satisfies the recovered degree-257 polynomial
exactly, it gives a root in $F(B[2])$. This suffices for equality
by [D209](prym-d209.md#5-what-an-intersection-would-prove).
The sum can be evaluated on the norm kernel in $J_Y$ using the
integral identification at two. This implication does not need
a proof of all 66,306 recognized entries in D191.

The Tate calculation distinguishes the axes from finite-field
data. It supplies neither the missing geometric endomorphism
nor a characteristic-zero height bound. The comparison to
[512 digits](production-d191.md) remains finite precision.
