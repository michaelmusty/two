# Testing the normalized Weil function on Y

2026-12-14. This is a numerical experiment on the D158 track. It uses the [normalization](theta-proposal-d186.md) and the [determinant formula tested on C](normalized-weil-d186.md). The objective is the degree-257 line field attached to the putative Hecke module $V_b$. A polynomial and the correct global grouping of the points are still open.

## A rational evaluation point

Let $\pi:Y\to C$ be the cubic cover, $P=P_{32}$, $Z=D_{17}$ and $R$ the degree-nine reduced divisor over $B_3$, so $\pi^*B_3=3R$. See the [good reduction note, §4](good-reduction-proof-d181.md). Use

```math
D=\pi^*(K_C+2P-Z)+2R,\qquad M=\pi^*(22P),\qquad S=H^0(Y,D+M).
```

Here $\deg D=63$, $\deg M=66$. These choices only involve the rational cover and marks. The auxiliary choices in the local presentation of the cubic and the two pencils drop out of the normalized value.

[Script 51](../pivot/theta/51_Y_weil.m) uses the 116 complete split fibres among the stored evaluation points at 673. Script 16 supplies evaluations of $H^0(Y,\pi^*(44P))$, $H^0(C,44P)$ and Laurent coefficients of the latter. The basis of the first space matches the one in script 12 modulo 673. Products, kernels and trace on the split fibres suffice to construct $S$.

1. Write $L_0=K_C+24P-Z+B_3$, so $D+M=\pi^*L_0-R$. Build $H^0(20P)$ and $H^0(22P)$ by the jets. Products give $H^0(64P)$, $H^0(88P)$ and $H^0(\pi^*88P)$ of ranks 49, 73 and 201.
2. Put $U=H^0(88P-L_0)$, $U^+=H^0(88P-L_0+B_3)$. Multiply by a fixed $q\in H^0(2K_C-Z)$ nonzero at the evaluation points. Recover $qU$ inside $H^0(64P+K_C-B_3)$ by requiring that multiplication by every quadric through $Z$ land in $qH^0(64P+K_C-B_3)$. Omit $-B_3$ for $qU^+$. The measured dimensions are 27 and 36.
3. Pick a section $u$ of $U$ nonzero on the evaluation set. Inside $`H^0(\pi^*88P)`$ require multiplication by $`\pi^*(qU)`$ to land in $\pi^*(qu)H^0(\pi^*88P)$. This gives $\pi^*u\cdot H^0(\pi^*L_0)$ of rank 75. On the base use $qU^+$ as multipliers and the same $qu$ on the right, giving $u H^0(L_0-B_3)$ of rank 22. For each division, the true space is contained in the sampled solution space. Its expected dimension follows from Riemann–Roch and injective evaluation in the ambient space. Reaching that dimension rules out spurious solutions, even when the product degree would exceed the number of samples.
4. Require the trace from the 75-dimensional space to lie in the 22-dimensional one. At a point of total ramification the trace in a local frame is three times evaluation at the reduced point. The result is $S$ up to a common factor, of rank 66. Products with $a,b$ pulled up from $H^0(22P)$ and with $a^2,ab,b^2$ have ranks 132 and 198. The first rank implies the pencil is base point free and $H^0(D)=0$ by the pencil trick.

For $T$ use the products $G=A^2,H=AB,J=B^2$ of two sections of $M+T$ supplied by the old computation. Script 51 applies the same $U,V,C$ determinant formula as on the control, with block size 66. The relations $Ju=Hv$ and $Hu=Gv$ are equalities in degree 327, below the 348 evaluation points. The coordinates of $JS$ are checked in degree 261. For the first record, $U_0=1$ and the nonzero value for $T$ passed simultaneous changes of pencil and trivialization, and a direct evaluation after Frobenius. See the [one-record log](../pivot/results/weil_y673_d186.txt). Its value has degree 17 over $\mathbf F_{673}$.

## Weil pairing and possible scalar actions

[Script 53](../pivot/theta/53_Y_pairing.m) computes the Weil pairing by norms. Write $E_T=(B_T)_0$, $`E_a=(a)_0`$, $`E_b=(b)_0`$. Trivialize $`2T`$ as in the products above. The function $`J_T/b^2`$ has divisor $`2(E_T-E_b)`$. For a second class $`T'`$ use $`J_{T'}/a^2`$ and $`E_{T'}-E_a`$. The pairing is

$$
 e_2(T,T')=
 \frac{(J_T/b^2)(E_{T'}-E_a)}
      {(J_{T'}/a^2)(E_T-E_b)}.
$$

To evaluate on $E_T$ take the quotient of $H^0(D+3M)$ by the span of $aB_T S'_T,bB_T S'_T$, where $S'_T=H^0(D+M+T)$. In the notation for the control its projection is the block column

$$
\Pi_T=(I,P_T,P_T^2)^t,\qquad P_T=-(V_b)^{-1}V_a.
$$

Here the superscript denotes stacking the blocks, without transposing their entries. Indeed both displayed multiples of $`B_T S'_T`$ are killed, and the rank is 66. The numerator of the determinant ratio for $`J_{T'}`$ on $E_T$ is $\det(C_{T'}\Pi_T)$, where $C_{T'}$ gives the coordinates of $J_{T'}S$. The corresponding determinants for $a^2,b^2$ are $1,\det(P_T)^2$. On $E_a,E_b$ take the last and first blocks, respectively. The calculation checks nonzero divisors in the ratios and that the result is a sign. Signs for both generators and every Frobenius shift agree after moving representatives, including an independent diagonal check. See the [pairing log](../pivot/results/weil_pairing673_d186.txt).

Use the labels of script 12, $F'=\mathbf F_2[t]/(t^8+t^7+t^6+t^4+t^2+t+1)$, where $t$ acts by Frobenius. [pairing.py](../pivot/theta/pairing.py) checks the redundancy among the 17 shifts on the 16-dimensional binary space, and finds rank 16. Among the 257 $F'$-lines the totally isotropic slopes $(1,m)$ have the following masks.

```
4 5 51 61 115 131 132 152 163 203 219 225 229 232 234 247 255
```

Under the [Hecke assumptions in the design notes, §2](../pivot/step4_design_notes.md), Frobenius has two reciprocal eigenvalues over the desired scalar field $\mathbf F_{256}$, and the scalar action is self-adjoint. Each eigenline is isotropic. Indeed the restriction of the pairing to a scalar line has the form $\ell(xy)$ by self-adjointness, and alternation forces $\ell$ to vanish on all squares. Each eigenline is an $F'$-line because it is Frobenius stable. Thus there are $\binom{17}{2}=136$ unordered pairs to try, down from $\binom{257}{2}=32896$. This reasoning uses the working identification of $V_b$ and the polarization. It does not identify the correct pair.

## Low-degree functions on lines

For candidate eigenvectors $u,v$, a scalar $z$ acts on the two components as $(z,z^{16})$ since $t^{16}=t^{-1}$. The nonzero points on a line of slope $s$ are $zu+sz^{16}v$, $z\in F'^\times$. Include the second axis as slope infinity. Frobenius sends $s$ to $t^{1-16}s$. The 257 lines therefore split into two fixed lines and fifteen orbits of length 17. The two axes are the only lines on which the Hecke partition agrees with the Frobenius-stable partition.

Write $z=\gamma^j$ for script 12's generator (mask 156), and $w_j$ for the normalized value at the corresponding point. Partition offsets modulo 255 into the 35 orbits $g$ of doubling, and set $h_g(j)=\sum_{r\in g}w_{j+r}$. Use the constant and the 666 functions

$$
  \sum_j w_j,\qquad
  \sum_j w_jh_g(j),\qquad
  \sum_j w_jh_g(j)h_{g'}(j)\quad(g\le g').
$$

All are unchanged by the choice of origin and the field automorphisms of the scalars. Thus a single evaluation per torsion point can supply the columns needed for the moment calculation. If these functions span, choosing a basis by column elimination gives moments of degree at most seven, as on the control.

[y_lines.py](../pivot/theta/y_lines.py) replaces each free orbit of 17 rows by the 17 coordinates of its representative. This preserves rank because the embeddings of a finite field extension form an invertible matrix on a basis. To form the cubics, evaluate degree-16 polynomials at 49 points, multiply and sum, interpolate the degree-at-most-48 result and reduce modulo $x^{17}+x+131$. The floating-point dot products here sum nonnegative integers bounded in total by $255\cdot672^3\lt2^{53}$. All arithmetic is exact. An independent schoolbook product check is in [test_y.py](../pivot/theta/test_y.py).

### Results modulo 673

The 16 [script 52](../pivot/theta/52_Y_orbits.m) logs in `pivot/results/weil_y673_00.txt` through `weil_y673_15.txt` give 3,855 representatives. Their labels expand to the 65,535 nonzero vectors exactly once. All **65,535 values are distinct and nonzero**. Their sum is **401** modulo 673 both by direct expansion and by the trace formula $17w_0-16w_{16}$ on the representatives. This first trace is independent of any line grouping. The runs used 6,843 CPU seconds in total.

The [candidate table](../pivot/results/weil_y_lines_d186.json) uses the masks above for $u,v$. For **all 136 pairs**, the line sums separate the 257 lines and the columns through degree three have **rank 257**. No pivot beyond column 271 (zero-based) was needed. The second power sum of the 257 line sums takes 122 different residues. The **second and third power sums together give 136 distinct pairs**. For example the pair of slopes 4 and 5 gives $(299,220)$. This distinguishes the candidates at this prime once the desired moments are known. None of these rank or separation tests selects the Galois-stable grouping.

## Lifting a value

[Script 54](../pivot/theta/54_Y_lift.m) uses the Newton solve in script 17 up to the first two sections, with their imposed zeros on two fibres. The old Laurent outputs alone are insufficient. The new solve uses the pivot columns of $W_2=(aS,bS)^t$ away from the second fibre. Let $L$ interpolate from those 132 columns to all points. If $r=H/J$ on the pivot columns, and $v_0$ denotes the pivot evaluations of $v$, then $u_0=v_0\mathrm{diag}(r)$. Thus it suffices to find the left kernel of

$$
\mathrm{diag}(r)L\mathrm{diag}(J)-L\mathrm{diag}(H).
$$

This matrix has rank 66. Recover $U,V$ from its kernel and check both relation identities at all 348 evaluation points. Put $P_U=-U_b^{-1}U_a$. Eliminating two block rows of the determinant for $U_T(D)$ reduces it to

$$
 \frac{\det(V_b)^2\det(C_0+C_1P_U+C_2P_U^2)}
      {\det(V_a+V_bP_U)^2\det C_2}.
$$

The four determinants have size 66. The present timing code assumes unit pivots for that one record. Production would need pivoting and a way to move either pencil when a minor degenerates. Check the lift against the first residue-field value, which used different pencils and the larger determinants.

The first record (mask 1,0) passed at all four precisions. Each row reduces to the preceding one on all 17 coordinates. The two-digit test reduced the five-digit input model, while 32 and 213 used their separately saved models. Times are Magma CPU seconds on Chatelet.

| Digits at 673 | Setup | Newton | Kernel and coordinates | Projection and determinants | Per point after setup |
| ---: | ---: | ---: | ---: | ---: | ---: |
| [2](../pivot/results/weil_y_lift_2.txt) | 0.68 | 3.51 | 1.20 | 0.36 | 5.07 |
| [5](../pivot/results/weil_y_lift_5.txt) | 2.16 | 11.67 | 6.14 | 3.57 | 21.38 |
| [32](../pivot/results/weil_y_lift_32.txt) | 4.97 | 27.17 | 16.62 | 10.70 | 54.49 |
| [213](../pivot/results/weil_y_lift_213.txt) | 81.21 | 71.37 | 193.99 | 97.64 | 363.00 |

## Decision for the next computation

The cheapest target for recognition is the first trace. The residue 401 alone gives no height measurement. At the last measured speed a full 213-digit pass would take $3855\cdot363/3600\simeq389$ CPU-hours before setup, parallel slowdown, memory constraints or retries. Perfect utilization on 24 cores would give 16.2 hours. This is an extrapolation from **one** record. No full lift with this function has been launched.

I would first batch a few records at 213 digits and profile memory, pivot handling and throughput. The kernel and coordinates take over half the point time. Reuse setup and retain the raw 17-coordinate values for each orbit so that changing the grouping never requires another lift. For recognition take 180 digits and reserve 33 for checking. Try $\mathbf Q$, $\mathbf Q(\sqrt 2)$ and $F=\mathbf Q(\zeta_{32})^+$ at the possible 673-adic embeddings, as in script 18. The smaller coefficient field is a hypothesis. For example the training modulus gives about 1,691 bits, so a lattice for a numerator with two coordinates and a common rational denominator has a random scale of about 564 bits per coordinate. This is a guide to the precision test, not a reconstruction guarantee.

Only if the first trace has a manageable height should one try scaling by its denominator, recognizing the second and third moments across the 136 groupings and measuring how much precision the higher moments need. Possible cancellation in the first trace, dyadic denominators and archimedean heights remain risks. Even success on all these numerical tests would leave the field verification and the identification with Dembélé's representation to do.
