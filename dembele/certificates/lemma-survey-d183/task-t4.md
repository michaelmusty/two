# Task 4: Assess goal (2): nonsolvability without identifying C

## Handoff
- status: success
- failure_kind: none
- attempt_id: 0051e5774b30
- plan_revision: 4
- artifacts: goal2-assessment-task4.md
- key_results: stage5_verdict=Steps 1-3 and 6 correct; 4 unverified assumption; 5a/5b/7 gaps (Harbater order bound is the wrong tool, Jones low-degree classification needed; n>=2 needs ray class groups); 8 circular. The argument fails as written. 'Insufficient in principle' is not shown.; minimal_goal2_statement=Odd-degree isogeny from a factor of Jac(Y) onto a Hilbert-modular abelian variety, or one nonsolvable constituent (containing SL2(F_256)) in Jac(Y)[2]^ss. No method supplies it.; discriminant_bound_at_2=None available. Fontaine's good-reduction bound must not be used at 2. Possible toric reduction at 2 (Cerednik–Drinfeld) rules out a Fontaine-type bound.; arithmetic_checks=ord_257(2)=16, ord_17(2)=8, 2^16-1=3*5*17*257, 2^64+1=274177*67280421310721 (both primes of order 128).
- open_questions: All theorem statements are recalled, not read. These need checking: Harbater (extensions unramified outside 2), Jones (low-degree 2-fields), Washington's class number table for Q(zeta_64), the Brumer–Kramer conductor bound, Fontaine's bound, and the CMSV genus range.; Do V1 and V2 lie in Jac(C)[2]^ss or in the Prym part? The files do not say.; Is there an algorithm for the Frobenius factorization mod 2 on Jac(Y) at genus 64? None is shown.; Assumption made: a Hecke-field and descent description of Dembélé's representation as a Q-abelian variety is not in the files, so I treated it as unknown.
- next: Read Jones 2010 and Harbater 1994 to fix the Stage 5 group-theoretic steps, and decide whether V1 and V2 sit in Jac(C)[2]^ss.
- recorded: 2026-12-04 23:11

## Summary

I assessed each of (a)–(e) in goal2-assessment-task4.md, labelling statements as known, our own proposal, or checked. All literature is still MEMORY-tagged. A search this run only confirmed that the Jones, Costa–Mascot–Sijsling–Voight and Dembélé papers exist. No theorem was read. (a) Stage 5 verdicts. Steps 1–3 are correct. Step 4, a degree-16 factor of Frobenius at 31 with order divisible by 257, is an unverified assumption on data. The solvable-subgroup structure (blocks and $\Gamma L_1\wr$) is a gap that needs a citation. Harbater's order-below-272 bound is the wrong tool for the block-permutation group, which can have order up to 1152. Jones's low-degree classification is the right one, but I recalled it from memory and it is unverified. The case $n=1$ is correct, but it is a cyclic extension of $K_1\subset\mathbf Q(\zeta_{64})$ with $257\mid h(K_1)$, not an abelian degree-257 extension of $\mathbf Q$. The case $n\ge2$ is under-stated: it needs ray class groups, because primes over 2 can have residue degree divisible by 16. The claim about a 96-dimensional solvable part is circular. The conclusion that the argument fails as written holds. The stronger claim that Frobenius data cannot suffice in principle is not shown. (b) Goal (2) is weaker than goal (1). A minimal target is an odd-degree isogeny from a factor of $\mathrm{Jac}(Y)$ onto a modular abelian variety, or just one nonsolvable constituent of $\mathrm{Jac}(Y)[2]^{ss}$ via Brauer–Nesbitt. No available method gives it. (c) Certifying endomorphisms is not feasible at genus 64, and not credibly at genus 16. Endomorphisms of $\mathrm{Jac}(C)$ help only if $V_1,V_2$ lie in $\mathrm{Jac}(C)[2]^{ss}$, which is not stated anywhere. (d) Faltings–Serre is circular at $\ell=2$. It needs genus-64 Frobenius polynomials and primes $p\gtrsim10^{14}$, so it is not a proof route. (e) No root-discriminant bound for $\mathbf Q(\mathrm{Jac}(Y)[2])$ is available. A good-reduction bound at 2 must not be applied. If $C$ is the Shimura quotient, Cerednik–Drinfeld would give potentially toric reduction at 2, which blocks any Fontaine-type bound. Semistable-reduction and conductor bounds do not translate into a discriminant bound. The class-number statement is cheap only for $n=1$. For $n\ge2$ it is not a finite check without a ramification bound at 2. Under GRH it could be checked field by field at high cost.

## Artifacts

- goal2-assessment-task4.md

## Key results

- stage5_verdict: Steps 1-3 and 6 correct; 4 unverified assumption; 5a/5b/7 gaps (Harbater order bound is the wrong tool, Jones low-degree classification needed; n>=2 needs ray class groups); 8 circular. The argument fails as written. 'Insufficient in principle' is not shown.
- minimal_goal2_statement: Odd-degree isogeny from a factor of Jac(Y) onto a Hilbert-modular abelian variety, or one nonsolvable constituent (containing SL2(F_256)) in Jac(Y)[2]^ss. No method supplies it.
- discriminant_bound_at_2: None available. Fontaine's good-reduction bound must not be used at 2. Possible toric reduction at 2 (Cerednik–Drinfeld) rules out a Fontaine-type bound.
- arithmetic_checks: ord_257(2)=16, ord_17(2)=8, 2^16-1=3*5*17*257, 2^64+1=274177*67280421310721 (both primes of order 128).

## Findings

- Goal-(2) assessment quality — the Stage 5 review gives a per-step verdict (correct / gap / wrong) rather than a blanket agreement: passed (proposed, awaiting user approval) — The (a) table in goal2-assessment-task4.md labels each Stage 5 claim separately. Claims 1, 2, 3 and 6 are marked correct, 4 is an unverified assumption, 5a, 5b, 7 and 1' are gaps, and 8 is wrong or circular. The conclusion is also split: the argument fails as written, but "insufficient in principle" is not shown.
- Goal-(2) assessment quality — each of (b)-(e) ends in an explicit verdict tied to named theorems from the ledger and to the data actually available (point counts, Hecke eigenvalues, Magma): passed (proposed, awaiting user approval) — Each of (b)–(e) closes with an explicit verdict in the final summary. Each verdict is tied to named theorems (isogeny invariance, Brauer–Nesbitt, CMSV, Faltings–Serre, Fontaine, Cerednik–Drinfeld, Brumer–Kramer, Odlyzko, Jones) and to the data on hand (three point counts, the genus-64 L-polynomial cost, Magma/PARI). The theorem statements are labelled MEMORY/UNVERIFIED, but the verdicts are still anchored to them.
- Goal-(2) assessment quality — the discussion of discriminant bounds states what is known about ramification at 2 for this field and does not apply a good-reduction bound at 2 without justification: passed (proposed, awaiting user approval) — Section (e) says the only thing proved about ramification at 2 is that K is unramified outside 2, and that nothing is established at 2. It says Fontaine's good-reduction bound "does not apply" and "must not be applied at 2" because good reduction of Jac(Y) is unknown. It also notes that Cerednik–Drinfeld would give toric reduction if C is the Shimura quotient, and it treats semistable and conductor bounds as not yielding a root-discriminant bound.

## Criteria

- [rubric] Goal-(2) assessment quality
  source: inferred — Qualitative review: the user asked whether the Stage 5 analysis is right and for a verdict per candidate.
  - the Stage 5 review gives a per-step verdict (correct / gap / wrong) rather than a blanket agreement
  - each of (b)-(e) ends in an explicit verdict tied to named theorems from the ledger and to the data actually available (point counts, Hecke eigenvalues, Magma)
  - the discussion of discriminant bounds states what is known about ramification at 2 for this field and does not apply a good-reduction bound at 2 without justification
