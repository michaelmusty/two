# Summary for an outside reader (D183)

Date: 2026-12-04. This is a cover note for
[`good-reduction-proof-d181.md`](good-reduction-proof-d181.md). It says
what is claimed, what is assumed, what is only numerical evidence, and
what we would like a reader to tell us. It contains no new mathematics.

## 1. Background

Dembélé (2009) proved that there is a nonsolvable Galois extension
$K/\mathbf Q$ ramified only at 2, with
$`1 \to \mathrm{SL}_2(\mathbf F_{256})^2 \to \mathrm{Gal}(K/\mathbf Q) \to C_8 \to 1`$.
The field comes from a Hilbert modular form of level one over
$F = \mathbf Q(\zeta_{32})^+$ and is not given by a polynomial. Dembélé's
2020 paper realizes the form in the Jacobian of a Shimura curve for the
quaternion algebra over $F$ ramified at seven of the eight real places and
at the prime above 2. Its quotient by the normalizer has genus 16.

This project tries to make that picture explicit: equations for the
genus-16 quotient $C$, for a genus-64 cover $Y \to C$ whose Jacobian
carries the residual representation in its 2-torsion, and in the end a
polynomial for $K$.

## 2. What is proved

**Data (exact, in the repository).** A curve
$C \subset \mathbf P^{15}_{\mathbf Q}$ cut out by 91 integer quadrics,
smooth and geometrically irreducible of genus 16; forms $F_4$, $F_7$,
$\ell$ of degrees 4, 7, 1 on it; and the curve $Y$ with function field
$\mathbf Q(C)[Z]/(2Z^3 + 3F_4 Z + F_7/\ell)$.

**Theorem.** $Y$ is geometrically irreducible of genus 64 and has good
reduction at every odd prime. Hence $\mathrm{Jac}(Y)$ has good reduction at
every odd prime, and $\mathbf Q(\mathrm{Jac}(Y)[2])$ is unramified
outside 2.

The proof uses no Shimura curve and no modular form. It is commutative
algebra and ramification theory on the explicit model, plus exact Magma
computations. The note lists each computation with the statement it
certifies (section 8).

**Status of the proof.**

- It was read by one machine referee (Axiomatic's Lemma agent). The
  referee found no error and about thirty places where a hypothesis or a
  short argument was missing. All are repaired; section 10 of the note
  lists the changes. The repairs were written by the author of the note
  (an AI system, Claude) and have not been read by anyone else.
- A few small steps (a group-theoretic step, discriminant and substitution
  identities, Newton-polygon case analyses) are formalized in Lean. No
  step of the proof is formalized as a whole.
- No human other than the project owner has read the note. No citation
  has been compared with the printed source.
- Each Magma script was run once, in one system.
- Inherited inputs, not re-proved in the note: smoothness and genus of $C$
  (exact computation), the divisor of the function defining the
  intermediate double cover (exact), and the forms $F_4$, $F_7$ (obtained
  $p$-adically, then verified exactly through the identity
  $-3\Delta n d = S^2$).

## 3. What is not proved

1. **$C$ is the Shimura quotient.** $C$ was found numerically. Its 91
   quadrics were recovered from 2-adic analytic data on the Shimura curve
   (moment precision 1600), in two runs that used 96 and 160 binary
   digits and did not read the earlier candidate equations, and they are
   compatible with the data at 17 CM points through order 3. This is
   recognition, not proof.
2. **$Y$ is the cover that carries Dembélé's representation.** The
   evidence is three point counts: $`\#Y(\mathbf F_{31})`$,
   $`\#Y(\mathbf F_{31^2})`$ and a count at a prime of norm 673 agree with
   the Hecke eigenvalues.
3. **$\mathbf Q(\mathrm{Jac}(Y)[2])$ is nonsolvable.** We could not prove
   this from the curve alone. Frobenius elements at different primes can
   only be compared on Galois-stable pieces of $\mathrm{Jac}(Y)[2]$, and
   the 16-dimensional pieces with $\mathbf F_{256}$-structure are cut out
   by Hecke operators, which we do not have on $Y$ without item 1. A
   purely group-theoretic argument reduces to a statement about 257-parts
   of class groups of fields of degree up to 128, which we cannot verify.
4. **A polynomial for $K$.** A degree-257 polynomial was attempted by
   $p$-adic torsion at a prime of norm 673. The quantities that would give
   its coefficients have heights far beyond what can be recognized
   (the height of an evaluation map grows with the square of the pole
   order and adds over 65535 torsion points).

If item 1 held, with the markings of the branch points, the rest of the
identification is short: the cover $Y$ is one of nine candidates, and the
point count over $\mathbf F_{31}$ selects it.

## 4. The only route we have to item 1

We have a conditional criterion (internal label D155). The canonical
image of the true Shimura quotient is cut out by quadrics; a rank
computation on the actual 2-adic data shows that jets of order 0, 1, 2 at
one CM point determine them; an arithmetic height bound (Faltings height
of the curve, CM heights after Zhao, Bost's lower bound) turns
"vanishes to precision $P$" into "vanishes exactly" once $P \ge 10480$
digits. The margin in the last inequality is small (0.17 in a normalized
degree). Reaching that precision for all sixteen differentials is
estimated at 20 to 27 days of computation and has not been started. It
would identify $C$ only; the branch-point markings still need an argument.

## 5. What we would like to know

1. Is the good-reduction proof correct? Section 8 of the note says where
   to look first: Lemma 3 (tame inertia in an $S_3$ cover over a discrete
   valuation ring with imperfect residue field) and section 6 (the
   prime 3).
2. Is there a cheaper way to prove that an explicit curve is a given
   Shimura curve quotient than the precision-and-height argument of
   section 4? For example: a characterization by good reduction outside 2
   together with finitely many Frobenius traces (Faltings–Serre applied to
   $`\mathrm{Jac}(C)`$), by the CM point and automorphisms, or by a
   modularity lifting argument for $\mathrm{Jac}(C)$.
3. Is the unconditional statement of section 2 of interest on its own, as
   an explicit curve whose Jacobian is good outside 2 and conjecturally
   carries Dembélé's field?

## 6. Files

| File | Content |
| --- | --- |
| `dembele/certificates/good-reduction-proof-d181.md` | the proof |
| `dembele/certificates/lemma-review-d181/` | referee report and Lean files |
| `dembele/pivot/exact_lists.m` | the 91 quadrics and the points |
| `dembele/pivot/results/C_model_good_at_odd_primes.m` | model of $C$ smooth at every odd prime |
| `dembele/pivot/results/canonical_cubic_exact.m`, `cubic_contents.m` | the cubic of $Y$ |
| `dembele/pivot/results/route_b_log.txt` | outputs of all scripts cited in the proof |
| `dembele/certificates/proof-criterion-review-d155.md` | the conditional criterion of section 4 |
