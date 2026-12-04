# Alternatives survey (d184): other routes to goals (1) and (2)

**Markers.** **[KNOWN]** = a theorem or fact as recalled or quoted, with the provenance tag given in the ledger (§6). **[OURS]** = our own proposal, inference or estimate, not a known theorem. **[CHECKED]** = recomputed in our runs (small arithmetic only). **[NS]** = not stated in the setting sheet.

**Provenance warning, stated plainly.** The sources used in tasks 2, 3 and 4 (everything cited in §2, §3 and ledger blocks A–G) were **cited from memory (MEMORY)**. No paper was opened for them. Theorem names, numbers and scopes in those sections are recalled and not checked. Only the sources of task 5 were partly opened (READ-PARTIAL), and none of them was read in full. **No verdict below should be treated as final until the MEMORY items it rests on are read.**

**Not covered.** This report does not re-referee the good-reduction proof (GR, d181). Its status is taken from the setting sheet: it has had machine-referee review only.

## 0. Setting in brief (from the setting sheet, task 1)
- $C\subset\mathbf P^{15}_{\mathbf Q}$ is a canonical genus-16 curve (91 integer quadrics). $Y\to C$ is a degree-3 cover of genus 64. $X\to C$ is a double cover of genus 40.
- $F=\mathbf Q(\zeta_{32})^+$, $[F:\mathbf Q]=8$. The quaternion algebra $B/F$ is ramified at 7 of the 8 real places and at $\mathfrak p_2$.
- **Goal (1):** identify $C$ (or $\mathrm{Jac}(C)$) with the Shimura quotient.
- **Goal (2):** prove that $K=\mathbf Q(\mathrm{Jac}(Y)[2])$ is nonsolvable. $\dim_{\mathbf F_2}\mathrm{Jac}(Y)[2]=128$ and $K$ is unramified outside 2.
- **Proved** (machine referee only): good reduction of $\mathrm{Jac}(Y)$ at odd $p$.
- **Numerical only:** $C$ equals the Shimura quotient (91 quadrics recovered from 2-adic data; 17 CM points to order 3). $Y$ carries Dembélé's representation (three point counts).
- **Route A** (d155 criterion): a conditional finite certified check at 2-adic precision $P=10480$. Its margin at order 2 is $0.1693677259$. It is estimated at 20–27 days and has not been started. It does not cover the marking $P_{32}$ versus $B_3$.

## 1. Executive summary

**Bottom line.** None of the alternative approaches we examined proves goal (1) or goal (2) at a cost we can state. Every one either needs a goal-(1)-type input that is the claim itself, or needs data (genus-64 Frobenius polynomials, an upper bound on ramification at 2) that is out of reach. Route A remains the only route with a finite certified criterion. All verdicts rest on MEMORY citations except task 5, which is READ-PARTIAL.

| # | Approach | Goal | Verdict | Main obstruction | Cost |
|---|---|---|---|---|---|
| 1a | Faltings–Serre / Livné | (1) | **Does not work as a proof** | At $\ell=2$ the residual field is the unknown (circular). At odd $\ell$ it needs real multiplication first. The test primes would be $\gtrsim10^{14}$. | Infeasible. Evidence for a few primes $p\lesssim10^2$ is possible only if a low-degree model supports $p$-adic point counts [OURS, untested]. |
| 1b | Modularity lifting / potential modularity (Khare–Wintenberger, Kisin, BLGGT) | (1) | **Does not work now** | It needs a 2-dimensional representation, hence real multiplication of $\mathrm{Jac}(C)$ by a degree-16 field, which is a goal-(1) statement. The residual hypotheses at $\ell=2$ over $F$ (prime above 2 totally ramified of degree 8) are unavailable. | Unbounded, since the inputs are missing. At best it gives an isogeny class, not an equation. |
| 1c-i | CM points | (1) | **Works only as route A** | A sufficient criterion needs a certified height bound plus 2-adic precision $P\ge10480$. | 20–27 days (estimate from d155), not started |
| 1c-ii | Automorphisms | (1) | **Does not work** (necessary condition only) | A group does not determine a genus-16 curve. | Cheap but useless as proof |
| 1c-iii | Stable reduction at 2 / Cerednik–Drinfeld | (1) | **Does not work** | There is no algorithm for the semistable model of a non-hyperelliptic genus-16 curve. Even a matching graph is only a necessary condition. | Research project, cost unclear |
| 1d | Isogeny of Jacobians + Torelli | (1) | **Does not work for the curve** | An isogeny gives neither an isomorphism nor the principal polarization. Torelli needs a polarized isomorphism. | Infeasible at genus 16 with known certified tools |
| 1e | Literature methods (Belyi, Cerednik–Drinfeld, genus-2 CM, Sturm-type) | (1) | **Only the Sturm-type / 2-adic height argument scales** (= route A) | The others need a triangle group, a PEL moduli interpretation, or a semistable model. | See route A |
| 1f | Making route A cheaper | (1) | **Feasible, modest gains only** | The margin at order 2 is thin (0.169). A uniform loss of 4 binary digits kills it. | A few percent on $P$ if run at $P\ge10600$ [OURS] |
| 2a | Stage 5 of route-b-plan-d180 as written | (2) | **Fails as written; not shown impossible in principle** | Step 4 is an unverified assumption on data. Steps 5a, 5b and 7 are gaps. Step 8 is circular. | Not a proof |
| 2b | Weaker target (odd-degree isogeny to a modular factor, or one nonsolvable constituent of $\mathrm{Jac}(Y)[2]^{ss}$) | (2) | **Goal (2) needs less than goal (1), but no method supplies it** | No Hecke structure or modularity theorem is available on $Y$. | No cost available |
| 2c | Certified real multiplication / Hecke correspondence from equations | (2) | **Not feasible** | Certified endomorphism rings are documented at low genus only (scope unverified). Genus 64 is far outside. $\mathrm{End}\,\mathrm{Jac}(C)$ helps only if $V_1,V_2\subset\mathrm{Jac}(C)[2]^{ss}$, which is [NS]. | Infeasible |
| 2d | Faltings–Serre for $\mathrm{Jac}(Y)$, the Prym or a factor | (2) | **Not a proof route** | Circular at $\ell=2$. It needs genus-64 Frobenius polynomials ($k\le64$) and $p\gtrsim10^{14}$. | Infeasible |
| 2e | Group-theoretic shortcuts (Harbater, Jones, Odlyzko, Fontaine/Brumer–Kramer bounds) | (2) | **No shortcut** | There is no root-discriminant bound for $K$. A good-reduction bound at 2 must not be applied. The class-number step is cheap only for $n=1$. | $n=1$: cheap. $n\ge2$: not a finite check. |
| 3 | Moduli interpretation (Viehweg–Zuo / Arakelov equality, BHPS) | (1) | **Does not prove goal (1); not cheaper than route A** | The criterion needs a family of abelian varieties over $C$ or $X$. None exists independently of the Shimura curve, so using it is circular. | Not feasible. The oper/Fuchsian numerical variant gives evidence only (72 accessory parameters). |
| 3 | Moduli interpretation | (2) | **No help** | The fibres have dimension 32 or 256 and are unrelated to $\mathrm{Jac}(Y)$ (dimension 64). | None |

**Recommendation.** Keep route A as the proof route for goal (1). For goal (2) the open input is structural. Either prove goal (1) and show $V_1,V_2\subset\mathrm{Jac}(C)[2]^{ss}$, or find Hecke structure on $Y$. Before the verdicts are final, read the MEMORY sources named in §5.

---
## 2. Goal (1): identifying $C$ or $\mathrm{Jac}(C)$ (task 3)

All references in this section are **MEMORY** (ledger §6). Setting: $V_\ell(\mathrm{Jac}\,C)$ has dimension 32. $\mathrm{Jac}(C)$ is unramified at odd $p$, as an isogeny factor of $\mathrm{Jac}(Y)$ (GR, machine referee). Hecke-field data for $\mathrm{Jac}(C)$ are [NS].

### 2a. Faltings–Serre / Livné — **does not work as a proof**
- **[KNOWN, MEMORY: B1, B2]** Semisimple $\ell$-adic representations unramified outside $S$ with isomorphic residual representations are isomorphic once traces agree on a finite set of primes (Serre–Livné form at $\ell=2$).
- **Hypotheses that fail.** (i) The residual representations must be known to be isomorphic. At $\ell=2$ the residual field $\mathbf Q(\mathrm{Jac}(C)[2])$ is the unknown of goal (2), and the only a priori bound is $|\mathrm{GL}_{32}(\mathbf F_2)|\approx2^{1000}$. (iii) The check set must hit every class of the relevant elementary 2-extension. At odd $\ell$ one first needs $\bar\rho_\ell\cong\bar\rho_{f,\ell}$, which needs real multiplication. That is circular with 2b.
- **Prime-set size [OURS, depends on the recalled form of the criterion].** If the residual field were Dembélé's, $|\mathrm{Gal}|\ge|\mathrm{SL}_2(\mathbf F_{256})|^2\approx2.8\times10^{14}$. The first test prime splitting completely would be $\gtrsim10^{14}$, far beyond any point count on a genus-16 curve.
- **Frobenius polynomials.** The degree-32 polynomial needs $\#C(\mathbf F_{p^k})$ for $k\le16$. Brute force reaches $p=3$ only ($3^{16}\approx4\times10^7$). For $p=31$ it is $\approx7\times10^{23}$. $p$-adic cohomology (E1, E2) might reach $p\sim10^2$ on a smooth low-degree model, which has not been constructed [OURS, untested; scope of E1, E2 unverified].
- **Over $F$ versus over $\mathbf Q$ [OURS].** Over $\mathbf Q$ the trace at $p$ sees only primes of $F$ of degree 1 ($p\equiv\pm1\bmod32$: 31, 97, 127, 191, …). Inert primes ($p=3$) give one $a_{\mathfrak P}$ of norm $3^8$. The count $d_f=2$ for the Hecke-field degree is a guess.
- **Verdict:** does not work as a proof. It is feasible only as a few extra data points.

### 2b. Modularity lifting / potential modularity — **does not work now**
- **[KNOWN, MEMORY: C1, C2, C3, C5]** Khare–Wintenberger (over $\mathbf Q$), Kisin (2-adic Barsotti–Tate), BLGGT (potential automorphy). They apply to odd, geometric 2-dimensional representations with $\bar\rho$ modular and an adequacy or irreducibility condition. The hypotheses at $\ell=2$ over $F$ were not checked.
- **Real multiplication comes first.** A 32-dimensional $V_\ell(\mathrm{Jac}\,C)$ is not a 2-dimensional representation unless $\mathrm{End}^0\mathrm{Jac}(C)$ contains a degree-16 field. Frobenius data bound $\mathrm{End}$ from above only. Certified endomorphism computation (D1) is documented at low genus only (unverified). So this route needs the structure that goal (1) would supply.
- **$\ell=2$.** The prime of $F$ over 2 is totally ramified of degree 8. The recalled theorems cover potentially Barsotti–Tate lifting only for $F=\mathbf Q$. The adequacy of $\mathrm{SL}_2(\mathbf F_{256})$ at $\ell=2$ is plausible but unverified. Serre's conjecture over $F$ at $\ell=2$ is not available.
- **$\ell=3$.** The prime of $F$ over 3 is inert, so $e=1<\ell-1$ and Fontaine–Laffaille applies at weight 2. Residual irreducibility and residual modularity are unknown, and circular with 2a.
- **After modularity [OURS].** The form would be Steinberg at $\mathfrak p_2$, weight 2, level supported at $\mathfrak p_2$, so the comparison is a finite Hecke computation. This gives an isogeny class, not an equation.
- **Verdict:** does not work now. Feasible only after real multiplication and residual modularity are supplied, and then it gives an isogeny-class statement only.

### 2c. CM points, automorphisms, stable reduction
- **CM points.** The 17-point match is numerical. The rigorous criterion is route A (d155): the quadric residuals vanish to certified precision beyond a height bound. This needs actual input data with certified error bounds, not merely reaching $P=10480$. It does not cover the marking of $P_{32}$ versus $B_3$. **Verdict: works, as route A only.**
- **Automorphisms.** $\mathrm{Aut}(C)$ is a necessary condition only. **Verdict: does not work.**
- **Stable reduction at 2 / Cerednik–Drinfeld [KNOWN, MEMORY: G1, G2].** The Shimura curve over $F_{\mathfrak p_2}$ is a Mumford curve $\Gamma\backslash\Omega$. The graph of the definite quaternion algebra is computable on the Shimura side. There is no general algorithm for the stable reduction of a non-hyperelliptic genus-16 curve in $\mathbf P^{15}$ over $\mathbf Q_2$ (cluster pictures cover hyperelliptic and superelliptic cases only). A matching graph would be necessary, not sufficient. **Verdict: does not work.**

### 2d. Isogeny of Jacobians + Torelli — **does not work for the curve**
- **[KNOWN, MEMORY: G3]** A principally polarized isomorphism $(J(C),\theta)\cong(J(C'),\theta')$ gives $C\cong C'$. For non-hyperelliptic curves this holds over the base field.
- **What an isogeny does not give.** (1) It need not be an isomorphism. (2) It need not carry one principal polarization to the other. (3) An unpolarized isomorphism does not give $C\cong X$. (4) The isogeny class contains abelian varieties that are not Jacobians. So isogeny alone does not identify the curve.
- **Input that would.** A certified polarized isomorphism, far beyond the certified-endomorphism algorithms cited (D1).
- **[OURS]** Goal (2) needs only a Galois-module statement, and it must be about $\mathrm{Jac}(Y)$ and not $\mathrm{Jac}(C)$. Whether $V_1,V_2$ lie in the $\mathrm{Jac}(C)$ part or in the 48-dimensional Prym part is [NS].
- **Verdict:** does not work for goal (1).

### 2e. Methods in the literature for proving that equations are Shimura curves (all MEMORY)
| Method | Rigorous step | Scales here? |
|---|---|---|
| Belyi / triangle groups (A1, A2, A4, A9) | Uniqueness of the Belyi map | No: no arithmetic triangle group of degree 8 [OURS, Takeuchi's list from memory] |
| Genus-2 CM points (A5) | QM moduli interpretation | No: $C$ is not a PEL moduli space of this kind |
| Cerednik–Drinfeld / Mumford uniformization (A6, A7, A8) | Equality of Schottky groups or stable-reduction data | No: needs a semistable model at genus 16 |
| Sturm-type bound with archimedean power series (A3) | A section of $\omega^{\otimes4}$ has at most 60 zeros ($2(2g-2)$), so vanishing to order 61 proves a relation | Plausible in principle. Needs a certified fundamental domain for a degree-8 Fuchsian group. No example at this scale known to us [unverified]. |
| 2-adic evaluation at CM points with a height bound (route A) | Precision beats the height bound, so the residual vanishes | Yes. This is route A. |

### 2f. Making route A cheaper or more robust — **feasible, modest gains**
All items here are **[OURS]**, derived from the setting-sheet numbers.
- Margin at order 2 is $0.1693677259$. Each $+8$ in $P$ adds $\log 2$. A uniform loss of 3 binary digits is tolerable and 4 fails. $P=10472$ fails order 2 (margin $-0.5238$).
- Without the finite-content improvement route A needs $P=14408$. Without the tropical gain it needs $P=10608$. These compensating assumptions need an independent human check, because the proof has had machine-referee review only.
- Options: (1) a human check of the height constants ($\hbar_L^+$, $\theta$, $C_n$) in exact rational arithmetic; (2) run at $P\ge10600$ for extra margin, costing a few percent in run time; (3) settle the $P_{32}/B_3$ marking argument early, since the criterion does not cover it; (4) recompute whether dropping to order 1 changes the height bound (the margins are 6.1 at order 1 and 0.17 at order 2).
- **Verdict:** no change makes route A cheap.

---
## 3. Goal (2): nonsolvability of $\mathbf Q(\mathrm{Jac}(Y)[2])$ without identifying $C$ (task 4)

All literature statements are **MEMORY**. A search in task 4 confirmed only that these items exist: Jones 2010, Costa–Mascot–Sijsling–Voight 2019, Dembélé 2009 (with Serre's complement), and a paper titled "Wild ramification bounds and simple group Galois extensions ramified only at 2". No abstract or theorem was read. **[CHECKED]**: $\mathrm{ord}_{257}(2)=16$, $\mathrm{ord}_{17}(2)=8$, $2^{16}-1=3\cdot5\cdot17\cdot257$, $2^{64}+1=274177\cdot67280421310721$ with both primes of order 128.

### 3a. Stage 5 review (route-b-plan-d180), claim by claim
Notation: $G=\mathrm{Gal}(K/\mathbf Q)$, $M=\mathrm{Jac}(Y)[2]$, $n$ the number of 16-dimensional blocks.

| # | Claim in Stage 5 | Verdict | Reason |
|---|---|---|---|
| 1 | Frobenius at $p$ is a class in $G\subset\mathrm{GL}_{128}(\mathbf F_2)$ readable from $Y$ mod $p$ | Correct in principle | Standard. |
| 1′ | "Orders and partial factors can be had" | **Gap** | The characteristic polynomial needs counts over $\mathbf F_{p^k}$, $k\le64$. Explicit 2-torsion of a genus-64 Jacobian mod $p$ has no stated algorithm. The plan does not say which factors are obtainable or at what cost. |
| 2 | Frobenii at different $p$ are comparable only on Galois-stable pieces | Correct, but not a proof of impossibility | It blocks naive matching only. |
| 3 | $V_1,V_2$ need Hecke operators; proved $S_3$ only splits off $\mathrm{Jac}(C)$ | Correct as a description | Where $V_i$ sit (in $\mathrm{Jac}(C)[2]$ or the Prym part) is [NS]. |
| 4 | $\mathrm{Frob}_{31}$ has an irreducible degree-16 factor of root order divisible by 257 | **Unverified assumption on data** | Not stated as computed. 257 is a primitive prime divisor of $2^{16}-1$ [CHECKED]. Without this computation everything below is conditional. |
| 5a | A composition factor is a sum of $n$ blocks of dimension 16 | **Gap** | Needs Clifford theory and a classification of solvable irreducible subgroups of $\mathrm{GL}_d(2)$ containing a primitive prime divisor. A sketch [OURS] is not a proof. |
| 5b | Blocks are permuted by a 2-group (Harbater: no non-2-group of order $<272$ unramified outside 2) | **Gap; wrong tool as stated** | The permutation group on $n\le8$ blocks can have order up to 1152, so an order-$<272$ statement does not cover it. The right statement is about the degree-$n$ block-stabilizer field, where Jones's low-degree classification would apply [KNOWN, MEMORY, UNVERIFIED]. Harbater's statement is itself unverified. |
| 5c | $n\mid8$ and $G$ acts via $\Gamma L_1(2^{16})\wr$(2-group) | Follows only if 5a and 5b close | |
| 6 | $n=1$: contradiction | **Correct; reason imprecise** | $K_1$ is cyclic over $\mathbf Q$ of degree $\le16$ and unramified outside 2, so $K_1\subset\mathbf Q(\zeta_{64})$. The extension $L/K_1$ is cyclic with $257\mid[L:K_1]$. The odd part is unramified at 2, because tame ramification would need $257\mid 2-1$. So $257\mid h(K_1)$ would be needed, but $h\in\{1,17\}$ [KNOWN, MEMORY: Washington's table, unverified]. The plan's phrase "no abelian extension of degree 257" is wrong as stated. Cheap to certify (class numbers of fields of degree $\le16$). |
| 7 | $n=2,4,8$ needs a class-number statement for fields of degree up to 128 | **Gap; under-stated** | The relevant object is a ray class group. Primes over 2 can have residue degree divisible by 16, so tame degree-257 ramification is not excluded. |
| 8 | $n\ge2$ not excluded because every Frobenius has eigenvalue 1 on the 96-dimensional solvable part | **Circular as written** | The 96-dimensional part is on the conclusion side. What is true is weaker: one factor at $p=31$ does not separate $n=1$ from $n\ge2$. |

**Conclusion on Stage 5.** The argument as presented does not prove nonsolvability. The stronger claim, that Frobenius data cannot suffice in principle, is not shown. The accurate statement is that it reduces to a conditional computation of unverified feasibility.

### 3b. Does goal (2) need less than goal (1)? — **yes, but no method supplies it**
- **[KNOWN, MEMORY: Brauer–Nesbitt]** Equality of Frobenius characteristic polynomials mod 2 gives equal semisimplifications. For an isogeny of degree $m$, $A[2]^{ss}$ is preserved when $2\nmid m$.
- **Minimal target [OURS].** (b$^*$) An odd-degree isogeny from a factor of $\mathrm{Jac}(Y)$ onto a Hilbert-modular abelian variety $B$ carrying Dembélé's $\bar\rho$ with image containing $\mathrm{SL}_2(\mathbf F_{256})$. Even weaker: one nonsolvable composition factor of $M^{ss}$. No curve identification, polarization or Torelli is needed.
- **Caveats.** The Hecke-field degree of $B$ is [NS]. There is no map from $Y$ to the Shimura side, and that is the isogeny we cannot produce.
- **Verdict:** the target is weaker than "$C$ is the Shimura quotient", but nothing available delivers it.

### 3c. Certified real multiplication / Hecke correspondence — **not feasible**
- **[KNOWN, MEMORY: D1]** Costa–Mascot–Sijsling–Voight compute $\mathrm{End}(\mathrm{Jac})$ rigorously. The documented range is low genus (unverified). A degree-3 cover of genus 64 given by 91 quadrics is far outside it. Genus 16 for $C$ alone is not credible without a new idea.
- **[OURS]** Certified $\mathrm{End}\,\mathrm{Jac}(C)\supseteq\mathcal O_F$ would help goal (2) only if $\mathrm{Jac}(C)\hookrightarrow\mathrm{Jac}(Y)$ has odd degree and $V_1,V_2\subset\mathrm{Jac}(C)[2]^{ss}$. Neither is established. If the $V_i$ sit in the Prym, it is useless.

### 3d. Faltings–Serre for $\mathrm{Jac}(Y)$, the Prym or a factor — **not a proof route**
- Circular at $\ell=2$ (matching $\bar\rho$ is identifying $K$). It needs counts over $\mathbf F_{31^{64}}$, which are impossible by brute force and out of documented $p$-adic range. It needs $p\gtrsim10^{14}$ (task 3 estimate). At odd $\ell$ it needs real multiplication first, which reduces to 3c.
- Our three point counts are Frobenius traces at three primes. They are consistent with the identification and cannot prove it.

### 3e. Group-theoretic shortcuts — **no shortcut**
- **[PROVED, GR, machine referee]** $K$ is unramified outside 2. Nothing is known about ramification at 2.
- **A good-reduction (Fontaine-type) bound must not be applied at 2.** $\mathrm{Jac}(Y)$ is not known to have good reduction at 2. If $C$ is the Shimura quotient, Cerednik–Drinfeld would give potentially toric reduction at $\mathfrak p_2$, which blocks any universal Fontaine-type constant [OURS, conditional on route-A-type identification].
- Semistable-reduction and conductor bounds (Brumer–Kramer, F6; unverified) do not translate into a root-discriminant bound for $\mathbf Q(J[2])$ without ramification-break data.
- **Result:** no rigorous root-discriminant bound for $K$. Odlyzko-type thresholds (about 22.3 unconditional and 44.7 under GRH, MEMORY) cannot be used without an upper bound for $\mathrm{rd}(K')$. This is the real obstruction.
- **Class-number step.** $n=1$ is verifiable cheaply and unconditionally. For $n=2,4,8$ the field list is not finite without a ramification bound. A ray class group of one degree-128 field is possible only under GRH and at high cost (days).
- **Hybrid proposal [OURS].** Use a prime $r\in\{274177,\,67280421310721\}$ with $\mathrm{ord}_r(2)=128$ [CHECKED]. This forces $n=1$, but the expected block sizes are 16 and 96, so such a factor probably never appears. Not useful for the true object.

---
## 4. Moduli-interpretation approach (Viehweg–Zuo / Arakelov equality), task 5

**Labels.** [THM] = quoted from a source opened in task 5 (READ-PARTIAL, §6 block H). [OURS] = our inference. [CHECKED] = computed in `zeta_check.py`. Quotations are from PDF text extractions with garbled formulas. The Viehweg–Zuo (VZ) text is arXiv v3, and the published JDG version was not opened.

### 4a. What the criterion requires and concludes
- **[THM] VZ Prop 0.3.** Given a family of $g$-dimensional abelian varieties reaching the Arakelov bound, with $g=g_0$ or the largest unitary local subsystem defined over $\mathbf Q$, there is a finite cover $Y'\to Y$, étale over $U$, and a $\mathbf Q$-group $Hg\subset\mathrm{Sp}(2g,\mathbf R)$ such that the pulled-back family is a semistable compactification of the universal family with Mumford–Tate group inside $Hg$. Standing assumption: unipotent monodromy at $S$.
- **[THM] BHPS Thm 4.3.** For $X/\mathbf C$ a proper smooth Deligne–Mumford curve and $f:A\to X$ a non-isotrivial family of principally polarized semi-abelian varieties with equality in $2\deg(e^*\omega)\le g\deg\Omega^1_X(\log S)$, the image of $U\to\mathcal A_g$ is a Shimura curve. BHPS Remark 4.4 records that Moonen shows VZ Thm 0.7 is wrong while Prop 0.3 is correct as written.
- **What must be supplied.** A principally polarized abelian scheme over the proper orbifold curve; an extension at each orbifold point (BHPS Lemma 4.5: potentially good reduction, generic inertia $[-1]$); and the degree equality, which BHPS verify through local Hodge-bundle contributions (their Lemmas 4.8–4.13, Prop 4.14, skimmed only).
- **It does not identify the base.** The criterion shows that a *given* family is a Shimura family. It does not produce a family. For rank 2, [THM] VZ Lemma 2.1 says that a maximal Higgs field is equivalent to $U\simeq\mathbf H/\Gamma_L$. That is the Poincaré uniformization of any hyperbolic orbifold, so the Arakelov equality at rank 2 carries no information about arithmeticity. BHPS identify the quaternion algebra from an already-known monodromy group $\Delta(2,3,n)$, via Takeuchi (quoted inside BHPS, Takeuchi itself not obtained). VZ Remark 2.5 c) says the integral structure on the Hodge-structure decomposition is where the content lies.

### 4b. What our Shimura curve parametrizes
- **[THM] Carayol (twisted unitary problem).** With $D=B\otimes_FE$ and $E$ a CM extension of $F$, the integral problem is abelian schemes of relative dimension $4d$ with $\mathcal O_D$-action. For $d=8$ this is $\dim A=32$ ([OURS] matches Moonen Prop 4.12, case 2; the bookkeeping was not checked).
- **[THM] Mumford corestriction family** (VZ Ex 0.4; Moonen Prop 4.8(3)): dimension $2^8=256$.
- Neither is $\mathrm{Jac}(C)$ (16) nor $\mathrm{Jac}(Y)$ (64). The Jacobian of the Shimura curve is about $H^1$ of the base, not of the fibres.
- **[CHECKED] Area.** $\chi_{orb}(C)=2-2\cdot16-(17\cdot\tfrac12+\tfrac{31}{32}+9\cdot\tfrac23)=-\tfrac{1455}{32}=-45.46875$. The volume formula with $\zeta_F(-1)=5820$, $n=8$, $N\mathfrak p_2=2$ gives $90.9375$ for the norm-one group and $45.46875$ for the index-2 normalizer. The index and the formula $2^{2-n}$ are our derivation from the recalled area formula [OURS]. The exact match is evidence for the setting (nine order-3 points, index-2 normalizer) and for $X\leftrightarrow\Gamma^1\backslash\mathbf H$.
- **[OURS] Descent.** The family lives on $X$ or a cover. It descends to $C$ only if the Atkin–Lehner element lifts to $G'(\mathbf Q)$, a Hasse-norm condition that was **not decided**. The generic stabilizer is $\mu(E)$, not $\pm1$. VZ needs only a finite cover for its *conclusion*, but a construction needs the descent.

### 4c. What would have to be constructed
- An abelian scheme (or integral VHS) of dimension $\ge32$ over $C^{orb}$ with local conditions at the 27 orbifold points.
- **No realistic construction exists [OURS].** (i) The known families live over the Shimura curve, so applying the criterion is circular. (ii) In BHPS the family was found explicitly over a rigid base from CM period matrices, with genus-4 fibres. Here the fibres would have dimension $\ge32$, which is in the Coleman–Oort range (BHPS call that a conjecture, so no theorem rules it out). (iii) Nothing we hold gives a $\mathbf Z$-structure on a rank-64 or rank-512 VHS.
- **Intrinsic oper variant [OURS].** $C^{orb}$ has $3\cdot16-3+27=72$ accessory parameters. The task would be to solve the Fuchsian-monodromy problem in 72 complex unknowns, recognize the traces, and apply Takeuchi-type conditions (not read, so not stated as a theorem). From numerics this is recognition, not proof. A proof would need an exact Schwarzian with certified arithmetic monodromy, with no finite criterion available. The Margulis route (infinite commensurator) is likewise unread, and we have no mechanism to produce correspondences.

### 4d. Why it works for the BHPS triangle bases, and what changes
- The base $X(2,3,n)$ is rigid, the orbifold fundamental group is fixed by the exponents (BHPS §4.3), and the family was explicit.
- For genus 16 with 27 points the group is a point of a 72-dimensional space. What replaces the rigidity is exactly a family of abelian varieties, or route A's 2-adic datum.

### 4e. Verdicts
- **Goal (1): the approach does not work and is not cheaper than route A.** Missing input: an abelian scheme or integral VHS over $C^{orb}$, or an exact certified Schwarzian. No day estimate is given because the certification step is undefined. A route-A identification is what the criterion needs as input, not what it gives.
- **Sound use [OURS].** Once route A proves $C=\Gamma^*\backslash\mathbf H$, Carayol and VZ give the dimension-32 moduli interpretation for free. This helps with CM points, not with goal (1) or (2).
- **Goal (2): no help.** The fibres are unrelated to $\mathrm{Jac}(Y)$.
- **Variant [OURS].** The only concrete outline is: Fuchsian-group algorithms (Voight) for $\Gamma^*$, compare with a numerical uniformization of $C$, and treat agreement as evidence only. It is not cheaper than route A and not a proof.
- **Honest limits.** BHPS Lemmas 4.9–4.13, VZ §3–4 and §5.1–5.7, and Moonen §§2–3 and 6 were not read. Möller–Viehweg–Zuo, Takeuchi 1975, Möller 2011 and Margulis were not obtained, so none of their theorems is stated as known.

---
## 5. Open questions to put to experts
1. (Faltings–Serre) What is the exact finite check set for $\ell=2$ and a nonabelian residual field of order $\sim10^{14}$? Is there any variant that avoids test primes $\gtrsim10^{14}$?
2. (Modularity) Is there a modularity lifting theorem over a totally real $F$ with $\mathfrak p_2$ totally ramified of degree 8 at $\ell=2$ for $\mathrm{SL}_2(\mathbf F_{256})$-type residual image? Is that image adequate?
3. (Structure) Which of $V_1,V_2$ lie in $\mathrm{Jac}(C)[2]^{ss}$ and which in the 48-dimensional Prym? What are the Hecke-field degrees and the splitting of $\mathrm{Jac}(C)$ over $F$?
4. (Stage 5) What is the correct classification of solvable subgroups of $\mathrm{GL}_{128}(\mathbf F_2)$ containing an element of order divisible by 257? Does Jones's classification of fields unramified away from 2 cover degree $\le8$ as recalled? What is Harbater's actual statement?
5. (Ramification at 2) Is there any root-discriminant bound for $\mathbf Q(A[2])$ for an abelian variety with unknown (possibly toric) reduction at 2 and conductor $2^{f}$? Does a Brumer–Kramer exponent bound help?
6. (Data) Can $p$-adic point counting (Tuitman, Castryck–Tuitman) work on a genus-64 degree-3 cover or on the genus-16 curve for $p\sim10^2$? Can $L_p(T)\bmod2$ be obtained from 2-torsion at $p=31$?
7. (Route A) Can an independent human reader check the height constants (margin $0.169$ at order 2 is thin)? How should the marking of $P_{32}$ versus $B_3$ be argued?
8. (Moduli) Does the Atkin–Lehner element lift to $G'(\mathbf Q)$ for some CM extension $E/F$ (Hasse-norm condition)? Is there a certified arithmeticity criterion for a 72-parameter Fuchsian group that avoids Takeuchi-type trace lists?
9. (Certified endomorphisms) What genus does certified endomorphism computation reach in practice, and is a genus-16 curve of gonality about 10 accessible?

---
## 6. Reference ledger with provenance tags

**Tags.** READ-FULL: read in full. READ-PARTIAL: opened, parts read. MEMORY: cited from memory, not opened.
**Plain statement: no reference below is READ-FULL. The sources of tasks 2, 3 and 4 (blocks A–G) were all cited from memory (MEMORY).** Theorem and section numbers there are unchecked. "UNVERIFIED" marks entries whose exact title, year or statement is not confirmed. Task 4's search confirmed existence of Jones 2010, Costa–Mascot–Sijsling–Voight 2019 and Dembélé 2009 only. No abstract or theorem was read, so those entries remain MEMORY.

### A. Explicit Shimura curve equations
| # | Reference | Tag |
|---|---|---|
| A1 | Elkies, "Shimura curve computations", ANTS-III, LNCS 1423 (1998) | MEMORY |
| A2 | Voight, "Shimura curve computations", Clay Math. Proc. (2006); "Computing fundamental domains for Fuchsian groups", J. Théor. Nombres Bordeaux (2009) | MEMORY |
| A3 | Voight–Willis, "Computing power series expansions of modular forms", Math. Comp. (2014); arXiv id UNVERIFIED | MEMORY |
| A4 | Sijsling, "Arithmetic (1;e)-curves and Belyi maps", Math. Comp. (2012) | MEMORY |
| A5 | González–Rotger, "Equations of Shimura curves of genus two", IMRN (2004) | MEMORY |
| A6 | Molina, "Equations of hyperelliptic Shimura curves", Proc. LMS (2018; year UNVERIFIED) | MEMORY |
| A7 | Guo–Yang, "Equations of hyperelliptic Shimura curves", Compos. Math. (2017) | MEMORY |
| A8 | Kurihara, "On some examples of equations defining Shimura curves and the Mumford uniformization", J. Fac. Sci. Univ. Tokyo (1979) | MEMORY |
| A9 | Klug–Musty–Schiavone–Voight, "Numerical calculation of three-point branched covers of the projective line", LMS J. Comput. Math. (2014) | MEMORY |
| A10 | Dembélé, "A non-solvable Galois extension of Q ramified at 2 only", C. R. Acad. Sci. Paris 347 (2009) | MEMORY |
| A11 | Dembélé, genus-16 curve paper (year and title UNVERIFIED) | MEMORY (UNVERIFIED) |

### B. Faltings–Serre, Livné and variants
| # | Reference | Tag |
|---|---|---|
| B1 | Serre, "Abelian l-adic representations and elliptic curves" (1968), and Serre's letter as cited in Livné | MEMORY |
| B2 | Livné, "Cubic exponential sums and Galois representations", Contemp. Math. 67 (1987); "On the conductors of mod l Galois representations coming from modular forms", J. Number Theory 31 (1989) | MEMORY |
| B3 | Dieulefait–Guerberoff–Pacetti, "Proving modularity for a given elliptic curve over an imaginary quadratic field", Math. Comp. (2010) | MEMORY |
| B4 | Brumer–Pacetti–Poor–Tornaría–Voight–Yasaki, paramodular modularity check (title UNVERIFIED) | MEMORY (UNVERIFIED) |
| B5 | Chênevert, Faltings–Serre for abelian surfaces (reference UNVERIFIED) | MEMORY (UNVERIFIED) |
| B6 | Sturm-type bound for Hilbert modular forms (Sturm 1987 for classical forms; Hilbert analogue not confidently recalled) | MEMORY (UNVERIFIED) |

### C. Modularity lifting
| # | Reference | Tag |
|---|---|---|
| C1 | Khare–Wintenberger, Serre's modularity conjecture I and II, Invent. Math. (2009) | MEMORY |
| C2 | Kisin, "Modularity of 2-adic Barsotti–Tate representations", Invent. Math. (2009) | MEMORY |
| C3 | Barnet-Lamb–Gee–Geraghty–Taylor, "Potential automorphy and change of weight", Ann. Math. (2014) | MEMORY |
| C4 | Thorne, "Automorphy lifting for residually reducible l-adic Galois representations" (2015) | MEMORY |
| C5 | Skinner–Wiles, Publ. IHES (1999); Fujiwara; Taylor, "Remarks on a conjecture of Fontaine and Mazur" | MEMORY |

### D. Certified endomorphism rings
| # | Reference | Tag |
|---|---|---|
| D1 | Costa–Mascot–Sijsling–Voight, "Rigorous computation of the endomorphism ring of a Jacobian", Math. Comp. 88 (2019); documented genus range UNVERIFIED | MEMORY |
| D2 | Magma and Sage `RiemannSurfaces` / `EndomorphismRing` packages | MEMORY |

### E. Point counting
| # | Reference | Tag |
|---|---|---|
| E1 | Tuitman, "Counting points on curves using a map to P^1", Math. Comp. (2016), and part II (2017) | MEMORY |
| E2 | Castryck–Tuitman, "Point counting on curves using a gonality preserving lift", Q. J. Math. (2018) | MEMORY |
| E3 | Harvey, "Computing zeta functions of arithmetic schemes", Proc. LMS (2015) | MEMORY |
| E4 | Kedlaya (2001); Abbott–Kedlaya–Roe (superelliptic) | MEMORY |

### F. Discriminant and ramification bounds
| # | Reference | Tag |
|---|---|---|
| F1 | Odlyzko, "Bounds for discriminants and related estimates ...", J. Théor. Nombres Bordeaux 2 (1990) | MEMORY |
| F2 | Harbater, "Galois groups with prescribed ramification", Contemp. Math. 174 (1994); the statement used is UNVERIFIED | MEMORY |
| F3 | Jones, "Number fields unramified away from 2", J. Number Theory 130 (2010); Jones–Roberts, "A database of number fields" (2014) | MEMORY (existence of Jones 2010 confirmed by search; no theorem read) |
| F4 | Moon–Taguchi, "Refinement of Tate's discriminant bound ...", Doc. Math. (2003) | MEMORY |
| F5 | Fontaine, "Il n'y a pas de variété abélienne sur Z", Invent. Math. 81 (1985) | MEMORY |
| F6 | Brumer–Kramer, "The conductor of an abelian variety", Compos. Math. 92 (1994) | MEMORY |
| F7 | "Wild ramification bounds and simple group Galois extensions ramified only at 2" (title seen in a search; authors and content not read) | MEMORY |
| F8 | Washington, class numbers of cyclotomic fields ($h(\mathbf Q(\zeta_{64}))=17$ as recalled; table not opened) | MEMORY |

### G. Torelli and Cerednik–Drinfeld; other recalled items
| # | Reference | Tag |
|---|---|---|
| G1 | Cerednik, Dokl. Akad. Nauk SSSR (1976); Drinfeld, Funct. Anal. Appl. (1976) | MEMORY |
| G2 | Boutot–Carayol, "Uniformisation p-adique des courbes de Shimura", Astérisque 196–197 (1991) | MEMORY |
| G3 | Torelli theorem: Andreotti (1958), or Milne's notes in Cornell–Silverman | MEMORY |
| G4 | Obus–Wewers, cluster pictures (mentioned as a possible tool, not in the task 2 ledger) | MEMORY |
| G5 | Brauer–Nesbitt theorem (standard; used for semisimplifications) | MEMORY |
| G6 | Kronecker–Weber theorem (standard) | MEMORY |

### H. Sources of task 5 (opened)
| # | Reference | Tag | What was read |
|---|---|---|---|
| H1 | Bouchet–Hanselman–Pieper–Schiavone (BHPS), arXiv:2510.00093 | READ-PARTIAL | §1 (Thm 1.2), parts of §2.2–2.3, §3, all of §4.1–4.3 (Def 4.1, Lemma 4.2, Thm 4.3 and proof, Remark 4.4, Lemma 4.5 and proof, Lemma 4.8, Prop 4.14, Thm 4.15), start of Remark 4.17. Lemmas 4.9–4.13 and the appendix were skimmed only. |
| H2 | Viehweg–Zuo, "A characterization of certain Shimura curves in the moduli stack of abelian varieties", arXiv:math/0207228v3 (published JDG text not opened) | READ-PARTIAL | §0, §1, Lemma 2.1, proof of Prop 0.3 and Remarks 2.5, statements in §5.8–5.10, parts of §6. §3, §4, §5.1–5.7 and §7 not read. |
| H3 | Carayol, "Sur la mauvaise réduction des courbes de Shimura", Compositio 59 (1986), OCR text | READ-PARTIAL | §0.1–0.4, §2.1–2.3, start of §2.6, §5.2.2. Group formulas garbled by OCR. Reduction theory not read. |
| H4 | Deligne, "Travaux de Shimura", Sém. Bourbaki 389 (1971) | READ-PARTIAL | Glimpsed only: the Hasse-principle statement (0.1) and the quaternion setup. No theorem used beyond what Carayol cites. |
| H5 | Moonen, "A classification of Shimura curves in $\mathcal A_g$", arXiv:2405.20673 | READ-PARTIAL | Introduction, Prop 4.8, Prop 4.12, Thm 5.7, Remarks 5.8–5.9. §§2–3 and §6 not read. |
| H6 | Möller–Viehweg–Zuo | MEMORY | Not obtained. No statement used. |
| H7 | Takeuchi (1975), arithmetic Fuchsian groups (as quoted in BHPS [Tak75]) | MEMORY | Not obtained. Used only as quoted inside BHPS. |
| H8 | Möller, *Shimura and Teichmüller curves* (as cited by Moonen) | MEMORY | Not obtained. Cited "per Moonen". |
| H9 | Margulis, commensurator criterion for arithmeticity | MEMORY | Not obtained. No theorem stated as known. |
| H10 | Deligne's Arakelov inequality [Del87, Lemme 3.2] and Behrend–Noohi (as cited inside BHPS) | MEMORY | Cited only through BHPS. |
| H11 | Coleman–Oort conjecture (as stated in BHPS Conj. 1.1) | READ-PARTIAL | Only BHPS's statement of it. |

### Internal documents (not literature)
Setting sheet (task 1), route-b-plan-d180, reader-summary-d183, proof-criterion-review-d155 (the route A criterion), good-reduction-proof-d181 (not re-refereed here), and the check script `zeta_check.py` (task 5).

**Ledger summary.** No entry is READ-FULL. Blocks A–G and H6–H10 are MEMORY. H1–H5 and H11 are READ-PARTIAL. Entries A11, B4, B5, B6 and F7 are especially doubtful. The exact content of F2 and D1 is not confirmed.
