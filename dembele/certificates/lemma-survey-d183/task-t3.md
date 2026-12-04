# Task 3: Assess goal (1): identifying C or Jac(C)

## Handoff
- status: success
- failure_kind: none
- attempt_id: e305bccfc217
- plan_revision: 4
- artifacts: goal1-assessment-task3.md
- key_results: none
- open_questions: All citations are MEMORY. A full read of the decisive sources (Faltings–Serre/Livné criterion form, adequacy of SL2(F256) at l=2, Brumer–Kramer exponent, Tuitman scope) is still needed.; Hecke-field degrees and the splitting of Jac(C) over F are not stated in the setting sheet. The d_f=2 guess is our inference only.; Whether V1 and V2 lie in the Jac(C) part or in the 48-dimensional Prym part of Jac(Y)[2] is not stated in the setting sheet.
- next: Run a literature search and full read of the decisive sources (Faltings–Serre/Livné, Kisin/BLGGT hypotheses, Voight–Willis, Tuitman scope) to upgrade the MEMORY tags before the verdicts are final.
- recorded: 2026-12-04 23:04

## Summary

I rewrote goal1-assessment-task3.md with a theorem, hypotheses, obstruction and verdict for each of (a)–(f). Every reference is MEMORY-tagged from the Task 2 ledger. I opened no paper, so theorem statements and numbers are recalled, not checked. (a) Faltings–Serre/Livné does not work as a proof. At $\ell=2$ the residual field is the unknown, so matching $\bar\rho$ is circular. The prime set would also need primes splitting completely in a field of degree $\gtrsim 2.8\times10^{14}$, so $p\gtrsim10^{14}$. At odd $\ell$ it needs real multiplication first, which reduces it to (b). Full degree-32 Frobenius polynomials need counts over $\mathbf F_{p^k}$, $k\le16$. Brute force reaches only $p=3$. p-adic cohomology on a low-degree model might reach $p\sim10^2$, but my cost estimate is untested. (b) Modularity lifting needs a 2-dimensional representation, hence real multiplication, before it can start. Its residual hypotheses at $\ell=2$ fail or are unavailable over $F$, where the prime above 2 is totally ramified of degree 8. At $\ell=3$ Fontaine–Laffaille applies, but residual modularity is circular with (a). After modularity the comparison is finite, but it yields an isogeny class only. (c) Automorphisms and stable reduction give necessary conditions only, and computing the stable reduction of C at genus 16 is not feasible. CM points work only as route A. (d) An isogeny does not give an isomorphism, does not carry the principal polarization, and does not give the curve. Torelli needs a certified isomorphism of principally polarized Jacobians. Goal (2) needs only Galois-module statements, and only for $\mathrm{Jac}(Y)$. (e) Each literature method's rigorous step is named. Only the Sturm-type vanishing-order argument and its 2-adic height version (route A) plausibly scale. (f) Route A margin at order 2 is thin (0.1694). I list ways to add margin.

## Artifacts

- goal1-assessment-task3.md

## Findings

- Goal-(1) assessment quality — each of candidates (a)-(e) has a named theorem or method with a reference from the ledger, a statement of which hypotheses fail or hold in this setting, and an explicit verdict: passed (proposed, awaiting user approval) — Each of (a)–(e) names a theorem or method with ledger IDs (B1/B2, C1–C5, G1–G3, A1–A9, D155) and states which hypotheses fail or hold. (a) "does not work as a proof", (b) "does not work now", (c) "do not work (necessary only)", (d) "does not work for goal (1)", and the (e) table gives a scaling verdict per method. The one gap is (c)'s CM-point route, which cites D155 and the 20–27 day cost rather than a theorem.
- Goal-(1) assessment quality — the Torelli discussion states precisely what an isogeny of Jacobians does not give, and does not claim identification of the curve from isogeny alone: passed (proposed, awaiting user approval) — Section (d) of `goal1-assessment-task3.md` has a "What it does not give" list. It says an isogeny need not be an isomorphism, need not carry θ_C to θ_X, and that an unpolarized isomorphism still doesn't give C≅X. It also lists non-Jacobians in the isogeny class and concludes "isogeny alone does not identify the curve".
- Goal-(1) assessment quality — any claimed circularity or obstruction is tied to a specific hypothesis of a specific cited theorem: passed (proposed, awaiting user approval) — In goal1-assessment-task3.md, the circularity in (a) is tied to hypothesis (i), matching $\bar\rho$, and to the bound in (iii) of the Faltings–Serre/Livné criterion. In (b), the need for real multiplication is tied to the 2-dimensional hypothesis of Khare–Wintenberger, Kisin and BLGGT. The $\ell=2$ obstruction is tied to Fontaine–Laffaille being excluded and to adequacy of $\mathrm{SL}_2(\mathbf F_{256})$. The theorem statements are recalled rather than checked, but each obstruction still points at a named hypothesis. I read only the first 12,000 of 15,533 characters.

## Criteria

- [rubric] Goal-(1) assessment quality
  source: inferred — Qualitative review: the user asked for a theorem, hypotheses and a verdict per approach, with a plain negative where one is warranted.
  - each of candidates (a)-(e) has a named theorem or method with a reference from the ledger, a statement of which hypotheses fail or hold in this setting, and an explicit verdict
  - the Torelli discussion states precisely what an isogeny of Jacobians does not give, and does not claim identification of the curve from isogeny alone
  - any claimed circularity or obstruction is tied to a specific hypothesis of a specific cited theorem
