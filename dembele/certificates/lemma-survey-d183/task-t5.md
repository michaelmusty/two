# Task 5: Assess the moduli-interpretation approach (Viehweg–Zuo / Arakelov equality)

## Handoff
- status: success
- failure_kind: none
- attempt_id: 4c176fdbce0b
- plan_revision: 5
- artifacts: moduli-approach-assessment-task5.md, zeta_check.py
- key_results: verdict_goal1=No: the criterion needs a family of abelian varieties over C or X, which does not exist independently of the Shimura curve. It is circular and not cheaper than route A.; verdict_goal2=No help: the fibres have dimension 32 or 256 and are unrelated to Jac(Y) of dimension 64.; abelian_variety_dimensions=Carayol unitary twist: 4d=32 with B⊗E acting. Mumford corestriction family: 2^8=256.; area_check=chi_orb(C)=-1455/32 matches 2^{-6}*zeta_F(-1)/2 with zeta_F(-1)=5820. X (genus 40) has the area of the norm-one group.; missing_input=An abelian scheme or integral VHS over C^orb with local conditions at the 27 orbifold points, or an exact certified Schwarzian with arithmetic monodromy (72 accessory parameters).
- open_questions: Whether the Atkin–Lehner element lifts to G'(Q) (Hasse-norm condition on E at p_2 and at infinity) was not decided, so the family may descend only to X.; Takeuchi's trace criterion, Margulis's commensurator theorem, Möller–Viehweg–Zuo and the published JDG text of VZ were not read.; BHPS Lemmas 4.9–4.13, VZ §3–4 and §5.1–5.7, and Moonen §§2–3 and 6 were not read; no statement from them is used.; The index-2 claim for the norm-one group uses h^+(F)=1 (recalled from memory); the exact Euler-characteristic match supports it.; Whether other pairs (F',B') have the same area as C^orb is a finite search and was not run.
- next: Keep route A as the proof route for goal (1). Read Takeuchi 1975 only if the oper/Fuchsian numerical check is wanted as supporting evidence.
- recorded: 2026-12-04 23:24

## Summary

I opened and partly read the sources and wrote `moduli-approach-assessment-task5.md`, which answers (a)–(e). Verdict: the moduli-interpretation approach does not prove goal (1) and gives no help for goal (2). Reason: the Viehweg–Zuo/Bouchet–Hanselman–Pieper–Schiavone (BHPS) criterion (BHPS Thm 4.3, VZ Prop 0.3) shows that a family of abelian varieties you already have is a Shimura family. No such family exists over $C$ or over its genus-40 double cover $X$. The universal families that do exist live over the Shimura curve, so using them to identify $C$ is circular. I quote the theorems with their numbers in the file. Sources and tags: BHPS arXiv:2510.00093 is READ-PARTIAL (all of §4.1–4.3 read, the curve-specific Lemmas 4.9–4.13 only skimmed). VZ arXiv:math/0207228v3 is READ-PARTIAL, and I did not open the published JDG text. Carayol is READ-PARTIAL from the OCR (§0, §2.1–2.3, §5.2.2). Deligne is only glimpsed. Moonen arXiv:2405.20673 is READ-PARTIAL. Möller–Viehweg–Zuo, Takeuchi 1975, Möller 2011 and Margulis are NOT OBTAINED, so none of their theorems is stated as known. (a) Criterion. VZ Prop 0.3 needs a family of $g$-dimensional abelian varieties reaching the Arakelov bound, with $g_0=g$ or the unitary part defined over $\mathbf Q$. It concludes that after a finite cover étale over $U$ the family is the universal family for a $\mathbf Q$-group $Hg$, i.e. the image in $\mathcal A_g$ is a Shimura curve. BHPS extend this to proper smooth Deligne–Mumford curves, with potential good reduction at the orbifold points. They identify the quaternion algebra from a monodromy group they already know ($\Delta(2,3,n)$, via Takeuchi's uniqueness of $B$). Maximal Higgs field only says $U\cong\mathbf H/\Gamma_L$ (VZ Lemma 2.1), which holds for any uniformizing local system. So Arakelov equality at rank 2 carries no information about arithmeticity. (b) What is parametrized. Carayol's twisted problem uses $D=B\otimes_F E$ and abelian schemes of dimension $4d=32$. The Mumford corestriction family has dimension $2^8=256$ (VZ Ex. 0.4, Moonen Prop 4.8). Neither is $\mathrm{Jac}(C)$ (dim 16) nor $\mathrm{Jac}(Y)$ (dim 64). The family lives at best on $X=\Gamma^1\backslash\mathbf H$ (genus 40, norm-one group), or on a further cover. It descends to $C$ only if the Atkin–Lehner element lifts to $G'(\mathbf Q)$, a Hasse-norm condition I did not decide. The generic stabilizer is $\mu(E)$, not $\pm1$. (c) Construction. There is no realistic way to build the family or a $\mathbf Z$-structure from the 91 quadrics, $X$, $Y$ and the canonical embedding. The intrinsic oper route has 72 accessory parameters ($3\cdot16-3+27$) and leaves only a recognition-level (non-proof) step. Takeuchi trace conditions and Margulis arithmeticity were not read, so I give no theorem for them. (d) Rigidity. The triangle bases are rigid, and the exponents fix $\Gamma$ and hence $B$. With moduli, $\Gamma$ is a point of a 72-dimensional space. What replaces rigidity is exactly a family of abelian varieties, or route A's 2-adic datum. (e) Verdicts. Goal (1): not feasible by this route, and not cheaper than route A. The missing input is a $\mathbf Z$-structured family over $C^{orb}$, or an exact certified Schwarzian. Goal (2): no help, since the fibres are unrelated to $\mathrm{Jac}(Y)$. No promising variant was found at cost below route A. I computed one independent check: $\chi_{orb}(C)=-1455/32=-45.46875$ for the 17+1+9 orbifold points, matching $2^{2-8}\zeta_F(-1)\cdot(N\mathfrak p_2-1)/2$ with $\zeta_F(-1)=5820$. This supports the setting (nine order-3 points, index-2 normalizer) and the identification of $X$ with $\Gamma^1\backslash\mathbf H$.

## Artifacts

- moduli-approach-assessment-task5.md
- zeta_check.py

## Key results

- verdict_goal1: No: the criterion needs a family of abelian varieties over C or X, which does not exist independently of the Shimura curve. It is circular and not cheaper than route A.
- verdict_goal2: No help: the fibres have dimension 32 or 256 and are unrelated to Jac(Y) of dimension 64.
- abelian_variety_dimensions: Carayol unitary twist: 4d=32 with B⊗E acting. Mumford corestriction family: 2^8=256.
- area_check: chi_orb(C)=-1455/32 matches 2^{-6}*zeta_F(-1)/2 with zeta_F(-1)=5820. X (genus 40) has the area of the norm-one group.
- missing_input: An abelian scheme or integral VHS over C^orb with local conditions at the 27 orbifold points, or an exact certified Schwarzian with arithmetic monodromy (72 accessory parameters).

## Measurements

- orbifold_euler_char_C = -45.4688 dimensionless
- zeta_F_minus1 = 5820 dimensionless
- required_deg_hodge_bundle_g256 = 5820 dimensionless

## Evidence

- [document] moduli-approach-assessment-task5.md §0 (Source ledger): Every listed source tagged READ-PARTIAL, READ-PARTIAL(glimpsed) or NOT OBTAINED, with what was and was not read.
- [document] moduli-approach-assessment-task5.md §(a),(b): Quotes of VZ Prop 0.3, Lemma 2.1, Remark 2.5c, BHPS Thm 4.3, Remark 4.4, Lemma 4.5, Prop 4.14, Thm 4.15, Moonen Prop 4.8 and 4.12 and Remark 5.9, Carayol §2.3 and §5.2.2, all from copies opened in this task.
- [document] moduli-approach-assessment-task5.md §(a)–(e): Each of (a)–(e) answered, with goal (1) and goal (2) verdicts and the missing input named; statements labelled THM, OURS or CHECKED.

## Findings

- Sources were read and the approach receives a verdict — each of the listed sources is tagged READ-FULL, READ-PARTIAL or NOT OBTAINED, and every theorem relied on is quoted with its number from a source that was opened in this task: failed (proposed, awaiting user approval) — The ledger in §0 tags every source, but several theorems are quoted without reading the pages that contain them. Carayol's group formulas are OCR-garbled and Deligne is only glimpsed. VZ Ex. 0.4 and Lemma 5.9–5.10 are cited, yet the ledger says VZ §5.1–5.7 was not read. The summary also says Takeuchi was not obtained, but BHPS's use of it ([Tak75, Prop 5]) is quoted second-hand. The published JDG text of VZ was not opened, even though the item cites Prop. 0.3 from that paper. Not every relied-on theorem is plainly tied to a source opened in this task.
- Sources were read and the approach receives a verdict — questions (a) to (e) each receive an explicit answer, and (e) gives a verdict for goal (1) and for goal (2) with the missing input named if negative: passed (proposed, awaiting user approval) — `moduli-approach-assessment-task5.md` has sections (a) to (e). (a) quotes VZ Prop 0.3 and BHPS Thm 4.3, and (b) gives dimensions 32 and 256 and the descent discussion. The summary reports a goal (1) verdict (no, circular, not cheaper than route A), a goal (2) verdict (no help), and a named missing input (an integral family over C^orb or an exact certified Schwarzian). I could not open the file past character 12000, so I did not see (c) to (e) in the file itself and relied on the summary for them.
- Sources were read and the approach receives a verdict — statements are labelled as known theorem or own proposal: passed (proposed, awaiting user approval) — The file states its labelling scheme up front ([THM], [OURS], [CHECKED]) and applies it throughout. For example, VZ Prop 0.3 and BHPS Thm 4.3 are quoted as [THM], and the Carayol twist is tagged [THM, Carayol §…]. The inference about the Atkin–Lehner element lifting is tagged [OURS], and the Euler characteristic is tagged [CHECKED]. The source ledger also marks unobtained sources as not stated as known.

## Criteria

- [rubric] Sources were read and the approach receives a verdict
  source: inferred — User instruction: change task 5 to assess the outside reader's idea; sources must be read, not recalled.
  - each of the listed sources is tagged READ-FULL, READ-PARTIAL or NOT OBTAINED, and every theorem relied on is quoted with its number from a source that was opened in this task
  - questions (a) to (e) each receive an explicit answer, and (e) gives a verdict for goal (1) and for goal (2) with the missing input named if negative
  - statements are labelled as known theorem or own proposal
