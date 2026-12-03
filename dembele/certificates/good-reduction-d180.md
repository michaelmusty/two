# Y has good reduction at every odd prime (D180)

**Superseded as a proof by `good-reduction-proof-d181.md` (2026-12-03),
which writes every argument out, closes a gap in Lemma 2 (script 46) and
replaces the truncated computation at 3 (script 47). Kept as the D180
record.**

Date: 2026-12-02. Status: every step below is computed and logged
(`dembele/pivot/results/route_b_log.txt`), including the exact
verification of identity (S) by script 42 (true on all 19 sections). Lemmas and proofs are in
`route-b-plan-d180.md`. This is a computer-assisted argument written by
me; it has not been checked by anyone else.

## Statement

Let C be the curve in P^15 over Q cut out by the 91 quadrics of
`dembele/pivot/exact_lists.m`, and Y the smooth projective curve with
function field Q(C)[Z] / (2 Z^3 + 3 F4 Z + F7/ell), where F4 = A/N_A and
F7 = P/N_P for the forms A, P of
`dembele/pivot/results/canonical_cubic_exact.m` and the integers N_A,
N_P of script 36 (D179), and ell is the first linear form through B3.

**Claim.** g(Y) = 64 and Jac(Y) has good reduction at every odd prime.
Consequently Q(Jac(Y)[2]) is unramified outside 2 (Néron-Ogg-
Shafarevich).

The claim does not say that Y is the Shimura cover, that the field is
Dembélé's, or that its Galois group is nonsolvable. It uses no Hecke
data and nothing from the p-adic computations except the exact cubic.

## 1. C

- Integral coordinate ring, Gaussian cubics W_ab, Lemma 1 (plan): if
  E_abc = 0 in Omega'_5 tensor Z_(p) and the W_ab have no common zero
  modulo p, then C mod p is smooth.
- Original model: smooth modulo p for p outside
  {2, 5, 13, 17, 139, 311, 137126333} (scripts 37, 38b, 38c, 38d).
- At those six odd primes the model is a cone over a hyperplane section;
  one change of lattice per prime (script 44) gives a model C', the same
  curve over Q. C' is smooth modulo every odd prime: index of the span
  of the W_ab in L_3 equal to 2^331; Rel of full rank modulo every odd
  prime (gcd of three determinants 2^a 7^b, rank 1380 modulo 7);
  evaluation rank 300 at 673.

## 2. The cover over Q

- (T) Totally ramified points = B3 (9 points). Scripts 39 and 40:
  exact memberships E1, E2, E3 over Q and the orders modulo 31.
- (S) -3 Delta n d = S^2 with S a form of degree 9 (script 41 finds S
  31-adically; script 42 verifies the identity exactly on 19 hyperplane
  sections). With D76 (the odd part of div(n/d) is D17 + P32) and M4 of
  script 39 this gives: the simply ramified points are D17 + P32, the
  quadratic resolvent of the cubic is the double cover X: w^2 = n/d.
- Hence the ramification divisor has degree 18 + 2*9 = 36 and
  g(Y) = 46 + 18 = 64. The Galois closure Z -> C has group S3 and
  branch divisor D17 + P32 + B3.

## 3. Primes p >= 5

Lemma 2 (plan): C' smooth modulo p and the 27 branch points distinct
modulo p imply good reduction of Z and Y at p. Script 43b on C':
G27 = 2^164 3^18. So Y has good reduction at every p >= 5.

## 4. The prime 3

- Script 45: a quadric B with Z = B + 3z turns the cubic into
  2 z^3 + 2 B z^2 + A1 z + A0/ell with A1, A0 integral at 3; modulo 3
  it is separable.
- Criterion: the order defined by this cubic is contained in the
  normalization N of the model of C in Q(Y); N is finite flat over the
  smooth model, étale over the generic point of C mod 3, so its special
  fibre is reduced, of arithmetic genus g(Y) = 64, and birational to the
  curve Y_3 defined by the cubic over F_3(C). If g(Y_3) = 64, the
  special fibre is smooth.
- g(Y_3): N is étale over C outside the 27 branch sections (purity of
  the branch locus), so Y_3 -> C mod 3 is unramified outside their
  reductions, 22 geometric points. Script 45c computes the local
  different there: 1 at P32, 1 at each of 16 points of D17, 4 at each of
  4 points of B3 (wild, e = 3), 3 at the point where one point of D17
  and the remaining points of B3 meet (e = 3). Total 36, so
  g(Y_3) = 46 + 18 = 64.
- The local different is computed from the Laurent expansions of the
  coefficients truncated at two orders (48 and 56 terms), with the same
  result. I have not proved a bound that makes the truncation rigorous.

## 5. What is used from outside

- D76: w^2 = n/d defines X with odd branch divisor D17 + P32 (exact).
- Harbater is not used here. Abhyankar's lemma and the theory of tame
  covers (Grothendieck-Murre), purity of the branch locus, Néron-Ogg-
  Shafarevich, Noether's theorem on canonical curves.
- Magma V2.30-1 on Chatelet for all computations: Gröbner bases over Q
  and finite fields, integer linear algebra, LLL, function fields over
  finite fields.

## 6. Weak points to review

1. Lemma 1 and Lemma 2 are my own formulations; the proofs are short
   but have not been read by a second person.
2. The truncation in section 4.
3. Script 38b excludes torsion at large primes through a gcd of
   determinants; for the original model the gcd was computed twice
   (four and two determinants) with the same result, for C' once (three
   determinants).
4. The specialization arguments of section 2 are stated in the plan and
   in the headers of scripts 39 and 40, not written out in full.
