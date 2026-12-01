# Literature review: is the field in reach, and can the curve be proved? (D179)

Date: 2026-12-01. Requested by the user after D178. Four search agents
read the sources (arXiv full texts unless marked); I checked the key
source (Elkies–Kieffer, section 6) in the PDF text myself. Items marked
[abstract] or [snippet] were not read in full by anyone. Figures quoted
from papers are the agents' readings unless I say otherwise. Estimates
marked "mine" are not from a source.

## Summary

1. **One published method avoids the height obstacle** of D175–D177. It
   does not evaluate functions at torsion points. It evaluates a level-one
   modular form at the *quotients* A/K by 2-torsion subgroups, from a
   complex period matrix (Elkies–Kieffer 2025, section 6; van Bommel–Costa–
   Elkies–Keller–Schiavone–Voight 2024–26). It has produced SL2(F64) in
   degree 65 and PSL2(F16).2 in degree 17. It was not in the D173 review.
2. **It does not reach Dembélé's field today.** It needs a principally
   polarized abelian variety of small dimension with a computable period
   matrix. Here the smallest carrier is the conjectural A_f of dimension 16
   over a field of degree 8, with no curve; its periods would need Hecke
   eigenvalues at about 10^20 ideals (mine), and the theta step has 2^32
   characteristics. The carrier inside Jac(Y) has dimension 48.
3. **Nothing else was found**: no smaller function on torsion, no way to
   get a small generator from approximate conjugates, no easier field.
   Nobody has published a polynomial, curve or abelian variety for any
   nonsolvable field ramified only at 2. Dembélé's 2020 paper says an
   equation for C "would be very interesting" and gives none.
4. **Proving the curve.** No published technique proves an equation of a
   Shimura curve of this kind (totally real base of degree > 1, not a
   triangle group). Two routes remain: (A) the project's own D155
   criterion, which identifies C with the Shimura quotient; (B) a
   self-contained proof that the 2-torsion field of Y is nonsolvable and
   ramified only at 2, without any Shimura curve.
5. **New fact found while preparing (B)** (script 36): the large
   coefficients of the D178 cubic are an artifact of the monomial basis.
   In integral bases of the forms on C the cubic is
   **2 Z^3 + 3 F4 Z + F7/ell = 0** with constant exactly 2 (up to sign),
   and F4 has coordinates of at most 446 bits instead of 5468.

## Part I. Methods for the field

### I.1 Evaluation at torsion points (the route of D158–D176)

Every published computation of a mod-l Galois representation from a
Jacobian evaluates a function at the torsion points, forms the polynomial
at full height and only then reduces it.

- Mascot, *Computing modular Galois representations* (arXiv 1211.1635),
  *Certification of modular Galois representations* (1312.6418),
  *Companion forms...* (1611.01464), *Hensel-lifting torsion points...*
  (1808.03939), *...SL3 from the H^2 of a surface* (1810.05885),
  *Moduli-friendly Eisenstein series...* (2004.14683), *...families of
  curves* (2304.04701). Summing over scalar orbits or over lines lowers
  the degree, not the height ("we are not improving anything on this
  side", 1312.6418). Better functions gain factors of 2 to 4 in digits,
  found by experiment. Largest case: 960 points, about 2500 digits.
- Derickx–van Hoeij–Zeng (1312.6819), Zeng–Yin (1211.1124), Tian
  (1311.0577), Bosman (0710.1237), Couveignes–Edixhoven (book), Bruin
  (thesis): same pipeline; heights bounded polynomially in l by Arakelov
  theory, never small.
- Reduction of polynomials (Cohen–Diaz y Diaz; Gélin–Joux; van Hoeij–
  Klüners–Novocin; Stoll) [snippets]: all start from an exact polynomial.
  No method was found that finds a small generator from approximate
  conjugates of a large one.
- Theta characteristics and multitangent hyperplanes (Lupoian 2205.13017;
  Misme 2610.29449, 2611.35310) [abstracts]: genus at most 5, no height
  statements.

Our case has 65535 points, 68 times the largest published case. This
agrees with D177: closed.

### I.2 Invariants of isogenous quotients (new to this project)

**Sources.**
- N. Elkies, J. Kieffer, *Fast evaluation of Riemann theta functions in
  any dimension* (arXiv 2505.22382), section 6. Checked by me in the
  text: J = Jac(X0(271)/w), dimension 6, real multiplication by an order
  O in a sextic field in which 2 is inert, O/2 = F64. For each of the 65
  O-stable maximal isotropic subgroups K of J[2] the quotient J/K is
  principally polarized with period matrix m*tau. The invariant is a
  ratio of the Siegel Eisenstein series E4 (sum of eighth powers of theta
  constants) at m*tau and tau. The 65 values are the roots of a
  polynomial over Q with conjectural group SL2(F64), field unramified
  outside {2, 271}. Coefficients: about 800 decimal digits, so about 41
  bits per root. Period matrix: Magma `RiemannSurface` at 160 digits (a
  1280-digit run was abandoned after 48 hours), then Newton iteration
  using the RM equations. An example with a non-principal polarization
  was not pursued.
- R. van Bommel, E. Costa, N. Elkies, T. Keller, S. Schiavone, J. Voight,
  *The constructive inverse Galois problem via Hilbert modular forms:
  realizing the transitive group 17T7* (arXiv 2411.07857, v4 June 2026).
  A fourfold with RM attached to a Hilbert form over Q(sqrt 3); mod-2
  image PSL2(F16).2. Period matrix from twisted L-values (Oda's
  conjecture) at 80 digits; the same E4 isogeny polynomial, degree 17,
  coefficients up to 204 digits; proved afterwards through a genus-4
  Shimura curve. Hecke eigenvalues cost "a few CPU years". Remark 4.3.13:
  Mascot ran the torsion method on that genus-4 curve (255 points).
- Heights: Kieffer (2001.04138), Prop. 5.7: Faltings heights of isogenous
  varieties differ by at most (1/2) log(degree). Pazuki (0907.1458),
  Thm 1.1: theta height = Faltings height / 2 up to an explicit term; for
  level 2 and g = 16 the proven term is about 8000 bits (mine, from the
  formula), expected much less.

**Why it avoids the obstacle.** The value of a level-one modular form at
A/K is an invariant of one abelian variety isogenous to A. Its height is
governed by the Faltings height of A, which changes by O(log deg) under
isogeny. The sums of D176 are instead values of functions of high degree
on the quotient, and their heights grow with the size of the subgroup.
This is the "function attached to each line with small height" of D177.

**What it needs.** (a) A principally polarized abelian variety A with RM
carrying the representation in A[2]; (b) its period matrix to the full
output precision at every embedding of the base field; (c) all 2^(2g)
theta constants (E4 sums them), or an equivalent level-one form;
(d) principal polarizations on the quotients.

**Applied to Dembélé's field.**
- The carrier is A_f, attached to the 16-dimensional level-one
  constituent over F = Q(zeta_32)^+. Its coefficient field H_f is the ray
  class field of Q(sqrt 5) of conductor P5 P89 P661 (Dembélé–Greenberg–
  Voight, 0906.4374, section 1). A_f is conjectural: Eichler–Shimura is
  open in even degree at level one (Cunningham–Dembélé, 1705.03054,
  Thm 7.3, conditional).
- A_f does not occur in the Jacobian of any Shimura curve: the form is
  unramified at every finite place and [F:Q] is even (D38). The carrier
  inside Jac(Y) is the 48-dimensional new part (D39), congruent to f
  modulo 2 only.
- 2 splits in H_f into two primes with residue field F256, so
  A_f[2] = V1 + V2 and the maximal isotropic O-stable subgroups are
  L1 + L2: 257^2 of them. One root per line needs either a sum over L2
  (heights add again, about 257 times) or a principal polarization on
  A_f/L1, which exists only if the prime has a totally positive generator
  (Dudeanu–Jetchev–Robert–Vuille, 1710.05147, Thm 1.3). Not checked.
- Periods from L-values: the conductor of f is disc(F)^2 = 2^62. For 80
  digits one needs Hecke eigenvalues at ideals of norm up to about 10^20
  (mine: sqrt(conductor) times (digits * log 10 / 2 pi)^8). The g = 4
  case over a quadratic field took CPU-years. Newton refinement needs a
  starting point of about 100 digits.
- Theta: 2^32 characteristics at g = 16. Elkies–Kieffer report timings up
  to g = 10 only and say that for larger g a 32-bit approximation "is
  already a challenge".

**Verdict.** The right method exists and explains the obstacle, but
Dembélé's field is out of its range by the dimension (16 against 6), the
degree of the base field (8 against 1 or 2) and above all the absence of
a period matrix. It would apply at once to a carrier of dimension at
most about 8 with a curve or cheap L-values; none is known for a field
ramified only at 2.

**Open question that replaces the one in D177.** Is there an algebraic or
p-adic way to evaluate a level-one modular invariant of the quotient of
the new part of Jac(Y) by a line, from data on Y? Published isogeny
algorithms work with theta null points and stop at dimension 4 (Lubicz–
Robert 1001.2016; Dartois, ePrint 2024/1180; Milio 1709.06063;
Couveignes–Ezome 1409.0481). Nothing found for dimension 48.

### I.3 Other fields, other constructions

- Dembélé (0811.4379) and Serre's complement: the field, degree
  2^19 (3*5*17*257)^2, root discriminant at most 55.4; no polynomial,
  curve or uniqueness statement.
- Roberts, *Nonsolvable polynomials with field discriminant 5^A* (IJNT
  2011) [abstract]: the only explicit polynomial of this kind for a small
  prime (degree 25, discriminant 5^69). It exists because an elliptic
  curve over a quintic field happened to carry the representation.
- Dieulefait (1005.4209) for 7: no polynomial.
- Easier targets at 2: none. Moon–Taguchi (0710.1319) exclude Q(sqrt 2)
  and six other quadratic fields; Jones (math/0605649; *Wild
  ramification bounds...*, 2011) excludes degrees 9 to 15 and, under GRH,
  simple groups of order below 10^6; Ghitza–Yamauchi (2509.00635,
  [abstract]) exclude mod-2 representations of G_Q of dimension at most 4
  under GRH. Dembélé's is the only known nonsolvable example.
- Citation trace of Dembélé 2009 (25 citing papers on Semantic Scholar
  through 2025): none gives a model.

## Part II. Proving the curve

### II.1 What the literature offers

- Proved equations of Shimura curves use one of four mechanisms:
  rigidity of a cover of P^1 with three or four branch points (Elkies
  math/0005160; Hallouin 0707.1617), a moduli interpretation, Borcherds
  products with Schofer's CM values over Q (Guo–Yang 1510.06193), or
  hyperelliptic curves with CM Weierstrass points plus Cerednik–Drinfeld
  (Molina 1004.3675). None applies to a genus-16 quotient over a field of
  degree 8. Voight–Willis (1205.0045) and Franc–Masdeu (1201.0356) are
  numerical and say so.
- Dembélé, *An intriguing hyperelliptic Shimura curve quotient of genus
  16* (1906.06772): no equation; Remark 5.14 leaves it open. The paper's
  hyperellipticity claim conflicts with D99; no erratum was found, and
  Qiu (2509.06175) uses the claim.
- Faltings–Serre (Brumer–Pacetti–Poor–Tornaría–Voight–Yuen, 1805.10873)
  needs the residual field explicitly and small permutation degree; here
  the degree is 257 over a field of degree 8. Not usable.
- Modularity lifting at 2 over totally real fields with this local type:
  no applicable theorem found (Kisin, Allen, Snowden read in part).
- Good reduction of covers: tame case is classical (Grothendieck–Murre,
  Fulton, Beckmann); at p = 3 a cubic cover is wild and only the theory
  of degeneration of mu_p-torsors applies (Raynaud, Henrio, Saïdi). No
  software handles a genus-16 canonical curve.
- Large image: Mascot (2205.14030) needs the representation to be
  2-dimensional over the coefficient field already. Guralnick–Penttila–
  Praeger–Saxl (1999) [abstract] classify linear groups containing
  elements of primitive-prime-divisor order; an element of order 257 on a
  16-dimensional F2-space is of this kind.

### II.2 Route A: identify C with the Shimura quotient

The only mechanism with a stated sufficient criterion is the project's
own (D155): exact vanishing of the 91 quadrics on CM jets at precision
P10480, then the marked cover (D88). Cost recorded in D157: 19.7 to 26.5
active days and a 26 GiB storage shortfall, P10480 timing unmeasured.
This proves the statement about Dembélé's field itself.

### II.3 Route B: a self-contained proof

Statement: the field generated by a Galois-stable part of Jac(Y)[2] is
nonsolvable and ramified only at 2. No Shimura curve is used, and the
field is not shown to be Dembélé's.

1. C is smooth over Z[1/2] (or over Z[1/N] with the primes of N handled
   one by one).
2. The branch data are étale away from 6, so Y has good reduction at
   every prime p >= 5. The twist is controlled by the constant of the
   cubic: it must be a unit times a cube locally. Script 36 gives the
   constant 2 in integral bases.
3. The prime 3 (wild for a cubic cover). Hardest geometric step.
4. Néron–Ogg–Shafarevich: Q(Jac(Y)[2]) is unramified outside 2.
5. Nonsolvability from Frobenius polynomials modulo 2 (point counts of Y
   at a few primes), without proven endomorphisms: an argument on the
   composition factors of Jac(Y)[2] using elements of order 257.

Steps 1, 2 and 5 are computations of known type. Step 3 needs an idea or
a model with good reduction at 3. This route is weeks, not days.

### II.4 The integral form of the cubic (script 36)

D178 wrote A (quartic) and P (septic) in monomial bases of the quotient
Q[x]_d / I_d. Those monomials do not span the lattice L_d of integral
forms: at each prime dividing the old constant jj that I tested (3, 7,
13, 19, 23, 173, 14303, 578063) the monomials are dependent modulo p and
both A and P vanish on C modulo p. Script 36 builds L_d for d = 1..7
(L_(d+1) = sum of x_i L_d, in the standard monomials of a Gröbner basis
over Q; index of the standard monomials in L_7: 27437 bits) and finds

- A = N_A F4 with N_A of 5105 bits and F4 primitive in L_4,
- P = N_P F7 with N_P of 11788 bits and F7 primitive in L_7,
- jj N_P^2 / N_A^3 = -2 exactly.

So Y is the curve 2 Z^3 + 3 F4 Z + F7/ell = 0 over C with F4, F7
primitive integral forms. In an LLL-reduced basis of L_4 the coordinates
of F4 have at most 446 bits (5468 in D178). The size for F7 and integer
polynomial representatives are in the D179 entry of DECISIONS.
