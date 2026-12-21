# Square roots of the Weil values and a change of base point

21 December 2026. A product of square roots of Weil values at **two**
base points cancels the sign ambiguity. On the degree-17 control we
can divide a difference of two such products, after summing, scaling
and translating, by 8. This [reduces the squared length](#minimum-for-all-six-products-together)
by a factor of 54. The [mixed evaluation on Y](#a-mixed-evaluation-on-the-genus-64-curve)
has since passed the [full line test at 673](mixed673.md).
The canonical equation in degree 514 remains open.

Taking single square roots cuts the coefficient length roughly in half
on the control. Under the expected Galois action on the genus-64
torsion, the [global signs](#hypotheses-and-conclusion) prevent
this simpler construction from giving an element of the line field.

## The control field

Use $H$ for [Elkies's polynomial](https://mathoverflow.net/questions/172148/degree-17-number-fields-ramified-only-at-2)
and $M=\mathbf Q[t]/H$. Set $d=7\cdot701\cdot1783867$.
Use the two matched lines of [D186](../../certificates/normalized-weil-d186.md#results-on-c),
with 15 nonzero points apiece. The table concerns the sum of the 30
indicated values. The denominator is the least positive integer
making the sum integral. The last two columns use the primitive
centered integral generator on the same rational affine line.

| Summands | Denominator | $T_2$ rounded | Largest coefficient in bits |
|---|---|---:|---:|
| $U_T$ | $d^4$ | $3.342709\cdot10^{82}$ | 2,279 |
| Selected square roots of $U_T$ | $d^2$ | $3.046889\cdot10^{41}$ | 1,130 |

The original D186 equation used the full multiple $d^4$, before
centering or dividing out content. Its largest coefficient takes
2,294 bits. The [canonical root](ratios.md#what-the-degree-17-example-shows)
has $T_2$ about 34.15.

### How the roots were selected

In the unramified ring at 31 take $q=31^{17}$. Each residue $u$
is a nonzero square. Since $q\equiv3\bmod 4$, the root
$u^{(q+1)/4}$ is itself a square. Lift it by Newton iteration.
This local prescription has no automatic global meaning.

We first looked for subsets of the 30 orbit representatives whose
degree-17 traces, multiplied by $d^4$, sum to a small integer modulo
$31^{256}$. The five minimal groups suggested by that search are below.
The indices count from zero in the order of
[`Unramified.points`](../theta/lines.py). Apply the D186 rotations 7
and 13, respectively, before taking the two packets together.

| First packet | Second packet |
|---|---|
| 3 | 1 |
| 8, 13 | 6, 11 |
| 0, 6, 9, 12 | 4, 7, 10, 13 |
| 4, 5, 7, 11 | 2, 3, 5, 9 |
| 1, 2, 10, 14 | 0, 8, 12, 14 |

[roots17.py](roots17.py) checks this grouping independently of the
trace search. In each group form the two monic polynomials with
respective root lists $d^4 U_T$ and $d^2\sqrt{U_T}$ in the local ring.
Reconstruct their coefficients in $M$ as follows.

1. Use the [same embedding](../theta/control_field.py) as D186.
   The common denominator of the power coordinates of the integral
   basis is 23126202879577982. Multiply by it before centering.
2. Center the raw polynomial at 232 digits and the square-root
   polynomial at 144. Check every coordinate at all 256 digits
   and every coefficient for integrality in $M$. The grouping used
   the full input, so the extra digits check the reconstruction only.
3. Call the resulting polynomials $A$ and $B$. Both are irreducible
   over $M$ and satisfy the **exact** identity

$$
A(X^2)=B(X)B(-X).
$$

The two factors on the right differ. Indeed $A$ is separable with
nonzero constant coefficient. Thus for a root $b$ of $B$,
$M(b^2)=M(b)$ by the equality of degrees. There are exactly two
equivariant square-root choices for that group. Neither sign gives a
second extraction inside this field, since $B(X^2)$ and $B(-X^2)$
are both irreducible over $M$. The sum of the five raw root sums
equals the [D186 witness](../results/harbater_witness_d186.json)
in $M$ exactly. These identities concern the reconstructed algebraic
numbers. The identification of the individual numbers with the
geometric evaluations rests on the finite-precision data.

For a nonconstant sum $a$, write it in the integral basis starting
with 1. Subtract the first coordinate and divide by the rational
content of the rest. This generates the integral points on the line
modulo $\mathbf Z$. Subtract the nearest integer to the trace divided
by 17. We evaluate the resulting power polynomial on all 17
[complex root intervals](https://doc.sagemath.org/html/en/reference/polynomial_rings/sage/rings/polynomial/complex_roots.html)
of $H$ and sum the squared absolute values. The all-positive choice
relative to the lifted roots has the smallest $T_2$ among the
16 choices up to sign. The [record](../results/height/functions17/roots.json)
stores the five $B$'s, coordinates of the generators, and integer
interval endpoints. It suffices to recover $A$ from each $B$ using
the identity above.

## Why the same sign choice fails on the proposed module

Locally the test looks encouraging. Of the 3,855 representatives in the
[genus-64 archive](../../certificates/trace-d187.md), **all 3,855**
are squares in the residue field at 673 and 1,935 are fourth powers.
The [check](signs_y.py) takes norms to the prime field. A generator
of the multiplicative group maps to a generator, so this detects
both conditions. All these units lift. This leaves the global signs
undetermined.

### Hypotheses and conclusion

Let $k$ be a number field over which the base point, theta divisor
and a group $V$ of 2-torsion are defined, with $V$ stable as a set.
Suppose $V=\mathbf F_{256}^2$, its Galois image contains the natural
$S=\mathrm{SL}_2(\mathbf F_{256})$, and the restricted Weil pairing is

$$
e(v,w)=(-1)^{\ell(\det(v,w))}
$$

for a nonzero binary linear functional $\ell$. Assume the values at
the base point are finite and nonzero. **Every signed sum of square
roots over a line has 256 conjugates even over the field fixing
the torsion and $i=\sqrt{-1}$.** In particular it cannot lie in the
line field. More generally, its degree over $k$ is divisible by 256.

The [D186 pairing calculation](../../certificates/weil-y-d186.md#weil-pairing-and-possible-scalar-actions)
and [D190 coordinates](../theta/quadratic190.py) give the displayed
pairing on the finite model with slopes 132 and 203. The
[log](../results/height/functions17/signs_y.log) records the check
on a binary basis. Applying the Galois hypothesis to that particular
geometric module remains conditional. [D196](../../certificates/group-d196.md)
proves a group for the polynomial. It does not supply this identification.

### Proof

Use the functions $f_v$ in the [original normalization](../../certificates/theta-proposal-d186.md).
The product $`c_v=f_v\,t_v^*f_v`$ is constant by its divisor.
Set $r_v=f_v/\sqrt{c_v}$. Then $r_v^2=U_v$ pointwise and
$`r_v\,t_v^*r_v=1`$. In the theta group of $2\Theta$ the two choices
$R_v=(v,\pm r_v)$ are the involutory lifts for $v\ne0$. We use
$R_0=1$. Multiplication sends $(v,r),(w,s)$ to $`(v+w,r\,t_v^*s)`$.
The commutator of the lifts is $e(v,w)$.
See [The Theta group of a line bundle, `8.5](https://www.math.ru.nl/personal/bmoonen/BookAV/ThetaGr.pdf#page=2)
on the commutator and [Lubicz and Robert, Weil pairing and theta functions](https://www.math.u-bordeaux.fr/~damienrobert/pro/publications/slides/2011-09-Bordeaux.pdf#page=15)
on its identification for the principal polarization.
In particular $(R_v R_w)^2=e(v,w)$, so $R_v R_w$ differs from
$R_{v+w}$ by a fourth root of unity.

Restrict to Galois elements acting through $S$ and fixing $i$.
They still surject onto $S$ since $S$ has no quotient of order two.
In their finite action on the lifts and fourth roots of unity, the
kernel over $S$ consists of characters $V\to\{\pm1\}$. Indeed
multiplication of lifts forces the signs to multiply. The kernel is
$S$-stable, and the pairing identifies the character group with
$V$. Transitivity on nonzero vectors implies that the kernel is
trivial or the entire character group.

If it were trivial, the shear $g_a:(x,y)\mapsto(x+ay,y)$, $a\ne0$,
would act on the lifts by a unique involution $\sigma_a$. For
$v=(x,0)$ take $w=(0,x/a)$, so $w+g_aw=v$.
The product $R_w\,\sigma_a(R_w)$ is a fourth root of unity times $R_v$.
Applying $\sigma_a$ interchanges the two factors and fixes the scalar.
Consequently

$$
\sigma_a(R_v)=e(w,g_aw)R_v=(-1)^{\ell(x^2/a)}R_v .
$$

For fixed $x$ the sign must be additive in the parameter, in the
sense that the signs for $a,b$ multiply to the sign for $a+b$.
Take $a=1$ and $b$ outside $\mathbf F_4$. Then
$1+1/b+1/(1+b)\ne0$. Squaring permutes the field and $\ell$ is
nonzero, so some $x$ contradicts additivity. In the stored masks
$a=1,b=2,x=2$ already gives exponents $0,0,1$.
This proves that the kernel is full.

At the rational base point the nonzero values $r_v(D)$ lie in distinct
character spaces for this kernel. They are therefore linearly independent
over its fixed field. Every character of a line extends to $V$.
All 256 sign patterns obtained in this way give distinct sums.
The subgroup fixing $V$ pointwise and fixing $i$ is normal over $k$.
Its orbits on the full set of conjugates have equal size, proving the
divisibility statement.

### What survives the signs

A monomial in the $r_v$ can be invariant under this kernel only when
the sum of its indices is zero. In degree two and at a single base
point this returns $U_v$. A different possibility at the same degree
uses two rational base points. The product

$$
 r_v(D_1)r_v(D_2)=f_v(D_1)f_v(D_2)/c_v
$$

is independent of the lift, with no division by the value at either
point. Its poles along theta have order two in each argument. This
gives a reason to test mixed products on the control.

## Screening base points with jets

Let $K=K_C$, $P=P_{32}$, $Z=D_{17}$ and $B_3$ be the marked
degree-nine divisor. On the same curve we used three points of
$\mathrm{Pic}^{15}$. Each choice appears together with the class
used to test membership in theta. For the first two we use Serre
duality, which preserves the normalized values on 2-torsion.

| Label | Evaluation point | Class tested | Jet coefficients | Primes greater than 3 in the determinant numerator |
|---|---|---|---:|---|
| A | $K+2P-Z$ | $Z-2P$ | 2 | 7, 701, 1783867 |
| B | $K+3P-2B_3$ | $2B_3-3P$ | 3 | 42649, 171805409 |
| C | $2K-Z-3B_3-P$ | same | 1 | 7, 29, 3023, 3821 |

The first two lists were checked after the denominator calculations.
We used the third list to choose C **before** evaluating its torsion.
The product for C is smaller than the product for A. These tests
predict possible support away from 2 and 3. They do not determine
the dyadic scale, cancellation in a sum or the complex size.

[base_jets.m](base_jets.m) uses the [model at odd primes](../results/C_model_good_at_odd_primes.m)
and [script 37](../37_integral_ring.m) through degree four. See
[D181](../../certificates/good-reduction-proof-d181.md) on the model
and the marked divisors. We choose a primitive representative of $P$
and complete it to a basis of the saturated tangent space to the cone.
This gives the linear term of a local expansion. Solve the quadrics
to order two for the next term and verify all three coefficients.
Only B needs the quadratic term. The denominators introduced in solving
for it are units at its tested primes.

* For A and B let $E=Z$ or $2B_3$ and $k=\deg E-15$. Choose
  quadrics $q,r$ through $E$ with $q(P)$ a unit at the test primes.
  A section $h$ of $E$ maps injectively to $(qh,rh)$ in two copies
  of $H^0(2K)$, in the kernel of $(u,v)\mapsto ru-qv$.
  Riemann–Roch gives at least $k$ sections. The computed kernel has
  dimension exactly $k$ both in characteristic zero and at the
  listed primes, 31 and 673. Evaluate its first component to $k$ terms
  and divide the determinant by $q(P)^k$, correcting also for
  the denominator of the quadratic term. Two choices of pencil
  give the [reported numerators](../results/height/functions17/jets.log).
  The rank drops by one at each listed prime and stays full at
  31 and 673. This extends the [D186 test](../theta/check_base.py).
* For C the products of three linear forms through $B_3$ span
  $H^0(3K-3B_3)$ by the rank 48. Requiring the product of a quadric
  with every linear coordinate to belong to this space gives
  $H^0(2K-3B_3)$ of rank 18. Intersect it with $H^0(2K-Z)$ of rank
  28. Both lattices are saturated in degree two and their reductions
  have the correct dimensions by Riemann–Roch. The intersection is
  one-dimensional at all six primes tested for C. Its primitive section
  evaluates at $P$ to $\pm 2^{12}\cdot7\cdot29\cdot3023\cdot3821$.
  The rank check detects the four primes in the table.

The [second and third evaluations](bases17.py) keep the original
pencil $M_0=2K-43P$ and the D186 Newton lift. For B the sections before
the 40 conditions at $P$ are cubics through $2B_3$ of rank 57.
For C take products of quadrics through $Z$ with the quadrics through
$3B_3$ expressed in the original coordinates. These quartics have
rank 61 and we impose 44 conditions. Both give 17 sections of
$D+M_0$. The determinant formula and its internal checks are
unchanged. We rechecked all 30 representatives under changes of
pencil and trivialization modulo 31 at both points.

### Comparing the results

In the next table a single letter denotes the selected square roots
at that point. Repeated letters give the ordinary normalized values.
Distinct letters denote products at the same torsion label before
summing. The mixed calculation uses the two local roots that are
themselves squares in the residue field.

For the geometric interpretation of this convention, the ratio
$f_v(D_1)/f_v(D_2)$ has a square class multiplicative in $v$.
Indeed the divisor of $f_v f_w/f_{v+w}$ is twice a principal divisor
by the theorem of the square. Taking the ratio of its values at the
two rational points removes the constant. This works over the residue
field of the torsion labels by taking functions with rational divisors
over that field. Thus the square class is a Frobenius-invariant
character. On the two script-24 modules the sum of the 17 Frobenius
translates of a label vanishes, so the character is trivial there.
The two locally selected roots therefore have the same relative sign
as a single choice of $r_v$ at both points. As in D186 the interpretation
assumes the torsion and its reductions are as specified.

We reconstruct the rational trace first and combine its denominator
with the jet prediction and a further factor of $2^{20}3^8$. Center
the scaled power coordinates with 24 digits reserved for checking.
Verify the full residue and the rational trace. Compute the actual
denominator, primitive integral generator and interval for $T_2$
inside $M$ as above. The [saved comparisons](../results/height/functions17/bases.json)
include both the sums and the centered generators. The agreement of
each sum with its geometric source is numerical.

Write $a=7\cdot701\cdot1783867$, $b=42649\cdot171805409$ and
$c=7\cdot29\cdot3023\cdot3821$. The denominator here belongs to the
unscaled sum. As in the first table, $T_2$ and coefficient lengths
refer to its primitive centered integral generator.

| Sum | Denominator | $T_2$ rounded | Largest coefficient in bits |
|---|---|---:|---:|
| A | $a^2$ | $3.047\cdot10^{41}$ | 1,130 |
| B | $2^{14}b^2$ | $1.914\cdot10^{70}$ | 1,945 |
| C | $c^2$ | $1.613\cdot10^{42}$ | 1,148 |
| AA | $a^4$ | $3.343\cdot10^{82}$ | 2,279 |
| BB | $2^{27}b^4$ | $6.200\cdot10^{138}$ | 3,869 |
| CC | $c^4$ | $4.073\cdot10^{83}$ | 2,309 |
| AB | $2^{12}a^2 b^2$ | $5.567\cdot10^{108}$ | 3,023 |
| BC | $2^{12}b^2 c^2$ | $2.506\cdot10^{109}$ | 3,050 |
| AC | $a^2 c^2$ | $2.746\cdot10^{81}$ | 2,257 |

The BC trace cancels one factor of 29. The coordinate search
uses the least common multiple of the trace denominator and the
jet prediction before allowing the extra powers of 2 and 3.
No extra power of 3 is needed in the final elements.
CC costs more than AA despite the smaller denominator.
The mixed term AC improves on both.

### Minimum for all six products together

Let $g_{IJ}$ denote the **primitive centered generator** in row
$IJ$ of the table, with sign fixed by the saved coordinates.
In the rational span of 1 and the six $g_{IJ}$, the minimum
over integral generators of $M$ is attained, up to sign, at

$$
y=\frac{g_{AA}-g_{AC}-1}{8},\qquad
6.16111407\cdot10^{80}<T_2(y)<6.16111408\cdot10^{80}.
$$

The [generator](../results/height/functions17/products.json)
has degree 17 and trace $-2$. The largest coefficient of its
minimal polynomial takes 2,231 bits.
The reduction in $T_2$ from the centered AA is a factor of about 54.25.

[products17.py](products17.py) writes the six rows in a basis of
the maximal order beginning with 1. Deleting the first column leaves
elementary divisors $1,1,1,1,8,16$. Thus an integral combination
has coefficients $n_j/16$ for integers $n_j$, apart from the adjustable
constant. Let $G$ be the Gram matrix after orthogonal projection off
the rational line. For squared length at most $U$, Cauchy–Schwarz gives

$$
 n_j^2\le 16^2 U (G^{-1})_{jj}.
$$

Use the upper endpoint for AC as $U$. Complex interval evaluations
of the six elements, followed by real interval determinants for the
diagonal cofactors and determinant of $G$, give the bounds
$7,17,1,0,0,0$ in the order AA, AC, CC, AB, BC, BB. In that box
24 nonzero vectors up to sign pass the integrality test modulo
the rational line. Centering the trace minimizes the length among
integer translates. The smallest interval is disjoint from every
other one and the [check](../results/height/functions17/products.log)
verifies the formula for $y$ exactly. The degree is prime, so every
nonrational element generates $M$.

## A mixed evaluation on the genus-64 curve

We can evaluate AC **without choosing a local square root**.
In the notation of the [D186 determinant formula](../../certificates/normalized-weil-d186.md#avoiding-divisor-factorization)
set

$$
 x_D=\frac{\det V_b\det U_a}{\delta},\qquad
 s=\frac{\det Q}{\det C_2(\det U_a)^2}.
$$

The first expression is the ratio of the two evaluation determinants
$d(E_0)/d(E_1)$, up to a common ordering sign. The second is
$h(E_1)/h(E_0)$, independent of $D$. Hence $U_T(D)=x_D^2s$.
On the open set of invertible blocks these ratios vary rationally
with $D$, since changing bases cancels in the determinant quotients.
Consequently $r_T(D)/x_D$ has constant square $s$ and is constant
on this irreducible variety. The desired product is $s\,x_A x_C$.
In particular, the same pencils must be used at both points.

[mixed_y.py](mixed_y.py) adapts [script 51](../theta/51_Y_weil.m).
Use $D_Y=\pi^*D+2R$ for both base points. For C the base-curve
bundle $L_0$ in the [construction on Y](../../certificates/weil-y-d186.md#a-rational-evaluation-point)
becomes $2K+21P-Z-2B_3$. To find $U=H^0(88P-L_0)$ use a section
$q$ of $2K-Z-2B_3$ nonvanishing on the sample. The program finds
$qU$ inside $H^0(67P)$ by requiring its products with the sections
of $2K-Z-2B_3$ to land in $qH^0(67P)$. This gives rank 27. Multiplication
by canonical sections gives $qH^0(88P-L_0+K)$ of rank 57. Divide
by the sections of $K-B_3$ in the same fashion to obtain
$qH^0(88P-L_0+B_3)$ of rank 36. The true spaces are contained
in the computed spaces and the ranks reach their Riemann–Roch
dimensions. The fibre trace and the remaining checks are unchanged.

For the first nonzero label $(1,0)$ at 673 the two computed $s$'s
agree. AA matches the [original value](../results/weil_y673_d186.txt).
CC agrees with a separate single-point evaluation.
The [mixed result](../results/height/functions17/mixed_y.log) squares
to the product of those values, survives a change of pencil and scale,
and commutes with Frobenius. All three values are 1 on the zero label.
This tests one nonzero orbit representative. It gives no global size
or integrality result in degree 514.

## Reproduction on Châtelet

The run used SageMath 10.3 and Magma V2.30-1. From `dembele/pivot`
in a checkout with the stored inputs, run

```sh
export YMODEL="$HOME/two_remote_magma/pivot_lift/prec_5"
bash height/replay_functions17.sh
```

[The script](replay_functions17.sh) checks the
[digests](../results/height/functions17/inputs.sha256), repeats the
number field calculations and local tests, rebuilds the integral
ring through degree four, checks the jets and prepares two Magma
inputs in a fresh directory. The [D186 model files](../results/height/functions17/ymodel.sha256)
are needed only for the one-orbit test on Y. Leave `YMODEL` unset
to omit it. The file comparison of the generated quadrics uses the
basis and serialization of the recorded Magma version.

To recompute all 60 additional torsion values instead of reading the
saved transcripts, use the retained directory printed by the script.
For each row of this table run the command below separately. The
original run used 10 concurrent jobs for each row.

| `which` | `PREC` | `VERIFY` | Transcript |
|---|---:|---:|---|
| B | 1 | 1 | [m1.txt](../results/height/functions17/m1.txt) |
| B | 128 | 0 | [m128.txt](../results/height/functions17/m128.txt) |
| C | 1 | 1 | [c1.txt](../results/height/functions17/c1.txt) |
| C | 112 | 0 | [c112.txt](../results/height/functions17/c112.txt) |

```sh
export which PREC VERIFY
seq 1 3 30 | xargs -n 1 -P 10 sh -ec '
    file="${which}-${PREC}-$1.log"
    FIRST="$1" LAST="$(($1+2))" magma -b "$which.m" > "$file"
    grep -q "^DONE|50_C_WEIL" "$file"
' worker
for i in $(seq 1 3 30); do cat "${which}-${PREC}-$i.log"; done > "${which}-${PREC}.txt"
```

Compare the `VALUE|` lines with the linked transcripts. Timings vary.
The two generated headers correct the base-point comment in the
original calculation. The builder checks the original input hash
before making this comment change.
