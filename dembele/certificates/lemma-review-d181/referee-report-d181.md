# Referee report on `good-reduction-proof-d181.md` (D181)

This report combines four reading reports and two Lean formalizations:
- `referee_sections1-2.md` (Prop. 1, Lemmas 1a/1, certificates 38b/38c/38d/46)
- `referee_sections3-4.md` (Lemma 2, 4.1–4.4, scripts 39/40/42)
- `referee_section5_lemma3.md` (Lemma 3, script 43b)
- `referee_sections6-7.md` (6.1–6.3, section 7, scripts 45/47) with `check_s6.py` (sympy)
- `files/lean/D181/S3Inertia.lean`, `files/lean/D181/NewtonPolygon.lean`, `files/lean/D181Identities.lean`

The note is not summarized here. Each step is named only by its label in the note. Gap labels (P1, G4, M6.3a, …) refer to the detailed reports, where every gap has its repair written out.

**Basis of every verdict.** All Magma outputs are taken as stated in the note (section 8 table). No primary text (Serre, SGA, EGA, Liu, Serre–Tate) was opened. Every citation was checked from memory only (section iii).

**Overall.** No mathematical error was found. Every gap has a short repair. Three gaps are in *what a script must certify*, and could not be closed by reading:
- **P1:** script 46 must also certify $\mathrm{rank}_{\mathbf Z}T_4=0$.
- **G7:** script 43b must have been run on the $y=Mx$ coordinates, with integral data.
- **D1 / B1 / C31 / C6.1 / C6.3:** scope statements.

Until P1 is confirmed, Proposition 1, and everything downstream of it at small primes, rests on an unstated certificate.

Legend for the "Lean" column:
- **FV** means formally verified: a named theorem, compiled without `sorry` (section v), states exactly the cited sub-step. Only that sub-step is covered, never the whole item.
- **—** means no formal check.

---

## (i) Verdicts on the five risk items (in the user's order)

| # | Item | Verdict | Gap (missing hypothesis / argument) and repair | Lean |
|---|---|---|---|---|
| 1 | **Lemma 3(b)** | **Conclusion correct; specific gaps G1, G2, G3** | **G1:** "$\kappa=\mathbf F_p(X_p)$" is asserted without proof. Repair: $e'f'_{\rm insep}=3$, $f'_{\rm insep}$ is a power of $p\ne3$, so $e'=3$ and $\kappa=\mathbf F_p(X_p)$; this also makes $\kappa/k_v$ separable. **G2:** the equivariance $\vartheta(\sigma\tau\sigma^{-1})=\bar\sigma(\vartheta(\tau))$ for $\sigma\in D$ is not stated in *Corps locaux* IV §2 as cited (from memory: Prop. 7 gives the injection $\theta_0$, Prop. 9 gives the formula only for $s\in G_0$). Repair: a three-line proof from $\theta_0(t)=t(\pi)/\pi \bmod \mathfrak m$. **G3:** ch. IV needs a complete field and a separable residue extension. Repair: state that one completes at $v,w$ ($D,I$ unchanged), and cite G1 for separability. The final contradiction, the step $\mu_3\subseteq\kappa\Rightarrow\mu_3\subseteq\mathbf F_p$, and $I\subseteq A_3$ are correct as written. | **FV (core only):** `S3Inertia.lean` › `D181.lemma3b_core` (an $A_3\to\kappa^\times$ hom invariant under conjugation by a transposition is not injective); `D181.lemma3b_core_galois` (the same with $\bar\sigma$ a ring automorphism fixing cube roots of unity; $\vartheta(\tau)^3=1$ is proved); `D181.mu3_in_base`, `D181.algEquiv_fixes_mu3` (step "$\mu_3\subseteq\kappa\Rightarrow\mu_3\subseteq F$, fixed by $\bar\sigma$"). The existence, injectivity and equivariance of $\vartheta$ are **hypotheses** in Lean, not proved. |
| 2a | **Lemma 1a** (identities 1–3 ⇒ $E_{abc}=0$ at a point) | **Correct as written** | Notational only: the fixed chart index $b$ clashes with the free index $b$ of $E_{abc}$. Rename it $b_0$. | **FV (algebra):** `D181Identities.lean` › `D181.W_eq_of_cocycle`, `D181.euler_quadric`, `D181.grad_identity`, `D181.u_tangent`, `D181.W_eq_beta_pi`, `D181.E_vanishes`. Not formalized, and checked by reading only: the tangent cone at $x$ is 2-dimensional (smoothness of $C$), so $u=\alpha x+\beta\tau$; and $\theta_{ae}=\pi_{ae}\tau^*$ in the fibre of $\Omega$. These are hypotheses `hW`, `hθ` of `E_vanishes`. |
| 2b | **Lemma 1** (passage to $E_{abc}=0$ in $\Omega'_5\otimes\mathbf Q$, then $\otimes R$ using (ii); use of (iii); the 673 argument) | **Correct; minor gap L1. The certificate logic is correct, with gaps B1 and D1** | **L1:** "every component of $C_p$ has dimension 1" needs a reason. Repair: Prop. 1 gives $L/pL$ CM of dimension 2, hence equidimensional. **(ii)/38b, B1:** state that $\mathrm{rank}_{\mathbf Q}\mathrm{Rel}=1380$ is certified exactly (rank 1380 mod 7 gives only $\ge$) and that the basis changes are integer matrices. Cauchy–Binet then gives the torsion bound. **(iii)/38d (673 argument), D1:** state that the 670 points lie on $\mathrm{Proj}(L/673L)$ and that the 91 quadrics present $L$ locally there. Repair: a Nakayama argument (3 lines, in `referee_sections1-2.md`). Given these, the evaluation-rank-300 argument is correct. Independent check: $h^0(\mathcal E(5))=165+135=300=1680-1380$. | **FV (arithmetic only):** `D181.dims` ($16\cdot105=1680$, $91\cdot75=6825$, $1680-1380=300$); `D181.six73_not_dvd_detM`. The scheme-theoretic argument is not formalized. |
| 3a | **6.2** | **Correct; gaps M6.2a, M6.2b (one line each)** | **M6.2a:** state that every generic point of $N$ lies over $\eta$. Every component has dimension 1, and a finite map sends it onto the irreducible $C_3$. Without this, reducedness at the generic points does not follow from the computation at $\eta$. **M6.2b:** cite miracle flatness with the equal-dimension hypothesis (going-down), and note that only $R$-flatness is used; that holds because $\mathcal N$ is integral and dominant over $R$. The base change $\mathbf F_3\to k$ is fine because $\mathbf F_3$ is perfect; say so. | — |
| 3b | **6.3** (R–H, (P), (N), table, separability) | **Conclusion correct. (P) is incomplete (M6.3a–c). (N) is correct (cite Dedekind). The table is correct (C6.3). The separability/irreducibility order is reversed (M6.3d)** | **M6.3a:** integrality of $(S/9)^2$ is unjustified. Repair: $(S/9)^2=\tfrac14\,nd\,\ell^2\mathrm{disc}(g)$, where $\ell^2\mathrm{disc}(g)$ is an integer polynomial in $2B,A_1,A_0,\ell$. **M6.3b:** "even difference" needs the change-of-basis $\det^2$ argument on the étale algebra, which also covers a pole of $\bar A_0/\bar\ell$. **M6.3c:** $\overline{S/9}\neq0$ because $\bar n\bar d\,\mathrm{disc}\,\bar g\neq0$. **(N):** cite Dedekind's different theorem ($d_P\ge e_P$ when $p\mid e_P$). **C6.3:** orders must be taken in a uniformizer at each point, and $\bar A_0,\bar A_1$ must be the reductions of the exact quotients in $L\otimes R$. **M6.3d:** prove irreducibility of $\bar g$ first, by the Newton polygon at a $\bar B_3$-only point, and only then deduce separability from $\bar B\ne0$. Table: 22 distinct points; rows give $1+16+4\cdot4+3=36$. | **FV (sub-steps):** `D181.disc_g`, `D181.disc_g_Delta`, `D181.disc_g_nd_square` (identity $\mathrm{disc}(g)\,nd=(2S/(9\ell))^2$ in a field with $3\neq0$); `NewtonPolygon.lean` › `D181.nf63_N` (single segment $(0,c_0)$–$(3,0)$), `D181.three_dvd_ramification`; `D181.table_sum`, `D181.RH_genus_ge`. The integrality identity for M6.3a was checked in sympy (`check_s6.py`), **not** in Lean. Wildness, $d_P\ge3$, and the parity argument are not formalized. |
| 4 | **Proposition 1** (Serre's criterion in the graded setting; (a), (b), Corollary) | **Main argument correct; specific certificate gap P1; expository gap P2; citation P3. (a), (b) and the Corollary are correct as written** | **P1 (substantive):** no $p$-torsion in $T_d$ gives $\dim A_d=\mathrm{rank}_{\mathbf Z}T_d$, but not that this rank equals 1, 14, 14, 1, 0. Repair: script 46 must also certify $\mathrm{rank}_{\mathbf Z}T_4=0$ (the $150\times105$ matrix has rank 105) for each of the 24 pairs. Since $L_{\mathbf Q}$ is CM, this suffices. **P2:** write out the graded-to-local passage: $\dim B_{\mathfrak m}=2$; $e(\mathfrak m)=30$ via $\mathrm{gr}_{\mathfrak m}B_{\mathfrak m}\cong B$; $(\lambda)$ is a reduction of $\mathfrak m$; regular on $B_{\mathfrak m}$ ⇒ regular on $B$ (graded). **P3:** see the citation audit. **(b):** the "power of $\mathfrak m$" claim should be written out (integral-scheme argument), and "$\mathfrak m$" there is the ideal generated by $L_1$. | **FV (arithmetic only):** `D181.h_vector` ($1+14+14+1=30$), `D181.hilbert` ($30d-15$ for $d=2,3,4$, and $\binom{17}{2}-45=91$). |
| 5a | **Lemma 2** | **Correct; gaps L2a, L2b, L2c. Form (a) correct, but its local form (a′) is used and not stated (L2d). Form (b) correct as written. Form (c): hypothesis misstated (L2e)** | **L2c:** no vertical component, because $C_p$ is irreducible and reduced and $\bar F\not\equiv0$. This is the only use of irreducible fibres. **L2a:** finiteness: proper plus quasi-finite. **L2b:** identify the rank with $\mathrm{ord}_{\bar Q}\bar F$ and with $\sum_{Q\mapsto\bar Q}\mathrm{ord}_QF$. **L2d:** state (a′): $\mathrm{ord}_{\bar Q}\bar F=1$ ⇒ exactly one zero specializes, and it is simple. **L2e:** "the only point specializing to $\bar Q$" can never hold (residue discs are infinite) and is unnecessary. Replace with (c′), which also concludes that no *other* zero of $F$ specializes to $\bar Q$; 4.2(3) needs this. | — |
| 5b | **4.2** (inputs at 31; deductions (1), (2), (3); coverage) | **(1), (2) correct as written. (3) correct with gaps D3a, D3b. Inputs: gaps P31, C31. Coverage complete** | **P31:** smoothness at 31 is currently taken from the uncertified "How $C'$ was found" paragraph. Repair: $C'$ is smooth at 31 (section 2) and $31\nmid\det M$. **C31:** the forms must be 31-integral and the schemes computed on $\mathrm{Proj}(L/31L)$; state both. **D3a:** the degree count $60-40=20=\deg(D_{17}+3P_{32})$ shows that no point of $G_{\rm res}$ specializes onto $\bar D_{17},\bar P_{32}$. **D3b:** state both exclusions for $\bar T$ = the M6 scheme ($120-40=80=2\cdot40$, and (c′)). | **FV (sub-steps):** `D181.nf42_2` (single segment $(0,-1)$–$(3,0)$ for $v(a)\ge0$); `D181.thirtyone_not_dvd_detM`; `D181.aux_counts` ($60-17-3=40$, $120-40=80=2\cdot40$, …). |
| 5c | **Lemma 3(a)** | **Correct as written** | Three routine justifications are unstated: Zariski connectedness (giving geometric irreducibility of $X_p$); $ut$ is not a square; $\bar t$ is a uniformizer of $C_p$ in the $\epsilon=1$ smoothness check. | — |
| 5d | **Lemma 3(c)** | **Conclusion correct; gaps G4, G5, G6** | **G4:** "degree 3, prime to $p$, so tame" is not the hypothesis Abhyankar needs along a horizontal divisor; tameness at its generic point is vacuous (compare $y^p-y=1/t$). What is needed is that the ramification indices are invertible on $\mathcal X$, i.e. $3\in R^\times$. Self-contained repair: Kummer theory on the strict henselization. **G5:** smoothness of $\mathcal Z/\langle\sigma\rangle$ is unargued. Repair: invariants commute with base change ($|G|$ invertible), the normal quotient curve is smooth, and flatness gives smoothness. **G6:** smoothness of $\mathcal O[T]/(T^e-t)$ comes from $t$ being a relative coordinate, not from $p\nmid3$. Zariski–Nagata purity applies as stated. | — |

### Reading verdicts versus Lean results

There is no contradiction. The scope of each Lean result is as follows.

1. **Lemma 3(b).** Lean proves the final group-theoretic contradiction: a hom from $A_3$ invariant under conjugation by a transposition cannot be injective. It also shows the contradiction needs no field structure, consistent with the reading remark that the closing comment is about geometric irreducibility, not a "specific twist". Gaps G1–G3 concern how the tame character $\vartheta$ and its equivariance are *obtained*. In Lean these enter as hypotheses `ϑ`, `hequiv`, `hfix`. So the reading verdict "conclusion correct, gaps G1–G3" stands. The step is formally verified **only** from "given an injective equivariant $\vartheta$" onward.
2. **Lemma 1a.** Both agree that it is correct as written. Lean also covers the identity steps. The two geometric inputs (2-dimensional tangent plane; fibre of $\Omega$) are verified by reading only.
3. **6.3(P).** The Lean task reported "every identity holds as stated, no findings". The reading report flags M6.3a (integrality of $(S/9)^2$). These do not conflict. Lean proves the field identity $\mathrm{disc}(g)\,nd=(2S/(9\ell))^2$, which says nothing about integrality over $L\otimes R$. The gap stands. Its repair identity was checked by sympy, not by Lean.
4. **4.1.** The Lean case analysis (`nf41_*`) agrees with the reading verdict. Lean does not formalize "no place with $e=3$ in cases 1–3"; that is exactly gap N1, which remains a reading-only item.
5. **det M.** The reading (sympy) and Lean (`big_prime`, `detM_value`, the `*_not_dvd_detM` theorems) agree on the factorization's product, its residues and the primality of 137126333. Neither checked that the note's factorization *is* $\det M$, because $M$ is not in the note. This is listed under (iv-c).

---

## (ii) Verdicts for the remaining steps

| Item | Verdict | Gap / repair | Lean |
|---|---|---|---|
| 4.1 | **Correct** | **N1 (minor):** say why two slopes, or a residue polynomial that is not a cube, rule out $e=3$: conjugate roots have equal valuation and congruent residues (or Hensel). The case split is exhaustive, including $a=0$; regularity gives $m\ge0$. | **FV (valuation combinatorics):** `D181.nf41_case_lt`, `D181.nf41_case_eq`, `D181.nf41_case_gt_dvd`, `D181.nf41_conclusion`, `D181.nf41_final`. Non-cube, separability, and the passage to ramification are not formalized. |
| 4.3 (identity (S), resolvent $X$, $S_3$, $Z$) | **Correct** | **S1 (remark):** the 30-dimensional affine algebra already certifies that there is no base point; say so. **Z1:** write the geometric $S_3$ argument over $\overline{\mathbf Q}(C)$ for geometric irreducibility of $Z$. The degree count $570>540$, the disjointness of the sections and the dehomogenization all check. | **FV (sub-steps):** `D181.disc_f`, `D181.disc_f_polynomial`, `D181.disc_f_Delta` ($\mathrm{disc} f=-108\Delta/\ell^2$); `D181.aux_counts` ($18\cdot30<19\cdot30=570$). |
| 4.4 | **Correct; $g(Y)=64$** | **G1:** state $B_3\cap(D_{17}+P_{32})=\emptyset$ (distinct degrees 9, 17, 1, or parity). **G2:** the parity claim needs "$\mathrm{disc}(f)$ equals the local discriminant up to a square"; on $B_3$, $v(\mathrm{disc})=-2$. Independent check: $g(X)=40$, $g(Z)=136$, and $g(Z)+2g(C)=g(X)+2g(Y)$ ($168=168$). | **FV (arithmetic):** `D181.different_deg`, `D181.RH_genus`, `D181.deg_C`. |
| 6.1 | **Correct** | **C6.1:** the parameter $t$ must be a uniformizer of $C_3$ at $\bar P_{32}$, and the coefficients must be $\mathbf Z_3$-integral. Otherwise "order 240 in $t$" need not give order $>210$ on $C_3$. Precision $3^{11}$ suffices for three divisions. | **FV:** `D181.subst_identity`, `D181.subst_identity_poly`, `D181.subst_identity_field` ($f(B+3z)=27g(z)$). |
| Original model valid at 3 | **Correct as written** | $\det M\equiv1 \pmod 3$. | **FV:** `D181.three_not_dvd_detM`, `D181.big_prime`. |
| Section 7 | **Correct** | **M7:** state the geometric connectedness of the fibres of the section-5 model (Zariski/Stein). Only the easy direction of Serre–Tate is used. | — |
| Prop. 1 Corollary | **Correct as written** | Wording: "is a nonzero section". | — |
| "Two models agree over $\mathbf Z_{(p)}$ for $p\nmid\det M$" | **Correct** | **G0:** one line is needed: $L$ is the saturation $I\cap\mathbf Z[x]$ in both models. | — |
| Conclusion of section 2 (smooth at every odd $p$) | **Correct**, given Lemma 1 and certificates 38b/c/d (with B1, D1) | — | — |

### Certificates (logic of each, outputs taken as given)

| Certificate | Used for | Verdict on the logic | Gap |
|---|---|---|---|
| 37 | $L_d$, $d\le4$; ranks $30d-15$; Petri generation | **Correct use.** The ranks agree with Riemann–Roch and projective normality; ranks for $d\ge5$ follow from mathematics, not from the script. | None in the logic. The script's correctness is not assessed. |
| 46 | Prop. 1; 5(i) | **gcd logic correct; certificate insufficient as described** | **P1:** must certify $\mathrm{rank}_{\mathbf Z}T_4=0$ for all 24 pairs. Primitivity of $n,d$ in $L_2$ is fine. |
| 38c | Lemma 1(i) | **Correct as written** | — |
| 38b | Lemma 1(ii) | **Correct (Cauchy–Binet)** | **B1:** exact $\mathrm{rank}_{\mathbf Q}=1380$; integer transforms. |
| 38d | Lemma 1(iii) | **Correct** | **D1:** points on $\mathrm{Proj}(L/673L)$; the quadrics present $L$ locally (Nakayama). |
| 39, 40 | 4.2 (E2, E3, M2, M3, M5, M6) | **Correct** | **C31:** 31-integrality; computed on $\mathrm{Proj}(L/31L)$. |
| 42 | 4.3, 6.3 (identity (S)) | **Correct** (19 sections, $570>540$) | S1 (remark). |
| 43b | 5(ii) | **gcd logic correct** ($p\nmid 2^{164}3^{18}$ ⇒ a good choice exists for every $p\ge5$) | **G7:** $g$ monic and $p$-integral; point coordinates $p$-integral; the script must have been run on the $y=Mx$ coordinates of $C'$. **Not verifiable** without the script. |
| 5(i) (Prop. 1(a) + primitivity) | Lemma 3 hyp. (i) | **Correct as written** | — |
| 45 | 6.1 | **Correct** (three divisions within precision $3^{11}$) | **C6.1** |
| 47 | 6.3 table | **Correct** (22 distinct points, sum 36) | **C6.3** |
| 41, 44 | — | Not part of the proof, as the note itself says. No verdict needed. | 44 must not be relied on for smoothness at 31 (P31). |

---

## (iii) Citation audit

**None of these was checked against the text. Every entry is from memory.** "Location" is the referee's recollection and should be confirmed by someone with the books.

| Reference as cited in note | Where used | Statement used | Actual statement / location (from memory) | Status |
|---|---|---|---|---|
| Serre, *Algèbre locale. Multiplicités* (LNM 11), "IV, Thm 3"; reference list says "ch. IV (multiplicity and CM modules)" | Prop. 1 | For a system of parameters $x$ of a finite module $E$ over a Noetherian **local** ring: $\ell(E/xE)\ge e_x(E)$, with equality iff $E$ is CM | This statement is in the book, but the location is **suspect**: ch. IV is "Dimension homologique et codimension" and ch. V is "Multiplicités". It is local, so it applies only after P2. Safer: Matsumura, *CRT*, Thm 14.10 and 17.11; or Bruns–Herzog Cor. 4.7.11. | memory; location doubtful |
| Petri | Conventions (91 quadrics generate $I$) | The ideal of a non-trigonal, non-plane-quintic canonical curve is generated by quadrics | Standard (Petri's theorem; Saint-Donat). The note supports it by the Hilbert function in script 37. | memory; not separately audited |
| Noether | Prop. 1(b) | A canonical curve of a non-hyperelliptic curve is projectively normal | Max Noether's theorem; standard | memory |
| Zariski (connectedness) / Liu | Lemma 1, Lemma 3(a), section 7 (M7) | Proper, normal over $R$ with $H^0(\mathcal O)=R$ ⇒ fibres geometrically connected | EGA III 4.3.1–4.3.4, 4.3.12; Liu Cor. 5.3.17, 8.3.6 | memory |
| Liu (normalization; flatness over a regular 2-dim base) | 6.2 | Normalization of an excellent scheme is finite; miracle flatness | Liu 8.2.39 / EGA IV 7.8.3; Matsumura Thm 23.1 with going-down 9.4(ii) | memory |
| Serre, *Corps locaux*, IV §2, "Prop. 7 and its corollary" | Lemma 3(b) | Injective tame character $\vartheta\colon I\to\mu(\kappa)$ with $\vartheta(\sigma\tau\sigma^{-1})=\bar\sigma(\vartheta(\tau))$ for $\sigma\in D$ | Prop. 7: injection $\theta_0\colon G_0/G_1\to\bar L^\times$, independent of the uniformizer; Cor. 1: cyclic of order prime to $p$. Prop. 9: $\theta_i(sts^{-1})=\theta_0(s)^i\theta_i(t)$ for $s\in G_0$ only. The $D$-equivariance as used is **not stated there** (G2). Hypotheses: complete field, separable residue extension (G3). | memory; statement mismatch |
| SGA 1, exp. X (purity) | Lemma 3(c) | Zariski–Nagata: branch locus of a finite, normal, generically étale cover of a regular scheme is pure of codimension 1 | SGA 1 X 3.1 | memory; hypotheses satisfied |
| SGA 1, XIII 5.2 (Abhyankar) | Lemma 3(c) | Tame cover along a normal-crossings divisor is étale-locally Kummer | Requires ramification indices invertible on the base. Tameness at a horizontal generic point is vacuous (G4). | memory; hypothesis misapplied |
| Grothendieck–Murre, LNM 208, Thm 2.3.2 | Lemma 3(c) | as above | Structure of the tame fundamental group of a strictly local regular scheme minus an NC divisor; same invertibility caveat | memory; numbering unchecked |
| Serre–Tate, Ann. Math. 88 (1968), Thm 1 | Section 7 | Good reduction ⇒ $T_\ell$ (hence $A[2]$) unramified for $\ell\ne p$ | §1 Thm 1 (Néron–Ogg–Shafarevich); only the easy direction is used | memory; matches |
| (uncited) relative Jacobian | Section 7 | $\mathrm{Pic}^0$ of a smooth proper curve with geometrically connected fibres is an abelian scheme | BLR *Néron Models* §9.4 Prop. 4; abelian scheme = Néron model, BLR §1.2 Prop. 8 | memory; add citation |
| (uncited) Dedekind different theorem | 6.3(N) | $d_P\ge e_P$ when $p\mid e_P$ | Serre *CL* III §6 Prop. 13; Stichtenoth Thm 3.5.1 | memory; add citation |
| (uncited) EGA IV 8.11.1, 18.5.11 | Lemma 2 (repairs L2a, L2b) | proper + quasi-finite ⇒ finite; finite algebras over henselian rings split | as stated | memory |
| Internal inputs D45, D46, D70, D76, D179 | Data | $C$ smooth canonical of genus 16; $\mathrm{div}(n/d)$; $F_4,F_7$ | Not available to the referees | not assessed |

---

## (iv) Verification status lists

### (iv-a) Formally verified in Lean

Each entry is a theorem in a file that compiled with no `sorry` (section v). It is formally verified **only** as the Lean statement reads, and the mapped note sentence is covered only to that extent.

- **Lemma 3(b), final contradiction**, given an injective $\vartheta$ with the equivariance hypothesis: `S3Inertia.lean` › `lemma3b_core`, `lemma3b_core_galois`, `mu3_in_base`, `algEquiv_fixes_mu3` (helpers `odd_conj_inv`, `even_cube`, `τ₀_ne_one`).
- **Lemma 1a, all algebraic identities** ($W_{ae}=x_eu_a-x_au_e$, Euler, gradient identity, tangency of $u$, $W=\beta\pi$, $E_{abc}=0$): `D181Identities.lean` › `W_eq_of_cocycle`, `euler_quadric`, `grad_identity`, `u_tangent`, `W_eq_beta_pi`, `E_vanishes`.
- **4.1, valuation case analysis**: `NewtonPolygon.lean` › `nf41_case_lt`, `nf41_case_eq`, `nf41_case_gt_dvd`, `nf41_conclusion`, `nf41_final`.
- **4.2(2), single Newton segment**: `nf42_2`. **6.3(N), single segment**: `nf63_N`. **Combinatorial $e=3$**: `three_dvd_ramification`.
- **Discriminants and substitution** (sections 4, 4.3, 6.1, 6.3(P)): `disc_f`, `disc_f_polynomial`, `disc_f_Delta`, `subst_identity`, `subst_identity_poly`, `subst_identity_field`, `disc_g`, `disc_g_Delta`, `disc_g_nd_square`.
- **Integer arithmetic**:
  - $\deg C=30$: `deg_C`
  - $36$: `different_deg`
  - $g=64$: `RH_genus`
  - $g\ge64$: `RH_genus_ge`
  - table sum 36: `table_sum`
  - product of the stated factors of $\det M$: `detM_value`
  - $3,31,673\nmid$ that product: `three_not_dvd_detM`, `thirtyone_not_dvd_detM`, `six73_not_dvd_detM`
  - 137126333 prime: `big_prime`
  - 1680, 6825, 300: `dims`
  - $30d-15$ and 91: `hilbert`
  - h-vector sum 30: `h_vector`
  - 40, 80, 570: `aux_counts`

**No risk item is formally verified as a whole.**

### (iv-b) Checked by reading only (plus computer algebra where stated)

- Prop. 1 (main argument, (a), (b), Corollary), including the graded/local passage (P2).
- Lemma 1, apart from the identities above: torsion, chart computation, equidimensionality, regular ⇒ smooth, Zariski connectedness, constancy of genus.
- The geometric inputs of Lemma 1a (2-dimensional tangent plane; fibre of $\Omega$).
- Lemma 2 and its forms (a)/(a′)/(b)/(c)/(c′).
- 4.1: the passage from valuations to "no $e=3$" (N1).
- 4.2 (1)–(3) and coverage: degree bookkeeping D3a, D3b, and P31.
- 4.3 (S)-verification logic, $S_3$, geometric irreducibility of $Z$.
- 4.4 parity and fibre types; the genus checks $g(X)=40$, $g(Z)=136$ (by hand).
- Lemma 3(a), (c), and the parts of (b) before the final contradiction (G1–G3).
- 6.1 divisibility argument and precision; 6.2 entirely; 6.3 (P) parity argument, wild bound, table row logic, separability order.
- Section 7.
- The logic of every certificate in section (ii).
- **sympy (`check_s6.py`), not Lean:** the expansion in 6.1; $\ell^2\mathrm{disc}(g)$ as an integer polynomial and $(S/9)^2=\tfrac14 nd\,\ell^2\mathrm{disc}(g)$ (repair M6.3a); the table arithmetic.
- All citations (from memory; section iii).

### (iv-c) Could not be assessed

- **Correctness of any Magma script** (37, 38b, 38c, 38d, 39, 40, 42, 43b, 45, 46, 47) beyond its stated output. Their outputs were taken as given. The source and log (`dembele/pivot/…`, `route_b_log.txt`) were not available.
- **Whether script 46 computes ranks** of $T_1,\dots,T_4$ (P1). This is the most important open item.
- **Whether script 43b was run on the $y=Mx$ coordinates of $C'$** with monic, $p$-integral $g$ and $p$-integral coordinates (G7).
- Whether script 38b certifies $\mathrm{rank}_{\mathbf Q}=1380$ exactly, with integer transforms (B1).
- Whether script 38d works on $\mathrm{Proj}(L/673L)$ (D1).
- Whether scripts 39/40 work on $\mathrm{Proj}(L/31L)$ with 31-integral forms (C31).
- Whether the parametrizations in scripts 45/47 use uniformizers, and whether $\bar A_0,\bar A_1$ are reductions of the exact quotients (C6.1, C6.3).
- That the factorization of $\det M$ stated in the note is the determinant of the actual matrix $M$. $M$ is not in the note; only the product of the stated factors was checked.
- Inherited inputs D45, D46, D70 ($C$ smooth canonical of genus 16), D76 ($\mathrm{div}(n/d)$), D179 ($F_4,F_7$).
- Petri generation by the 91 quadrics, beyond the script-37 Hilbert-function check.
- Citation locations and numbering against the primary texts.
- The paragraph "How $C'$ was found" (not part of the proof) and section 9 (out of scope).

---

## (v) Lean appendix

**Toolchain:** Lean 4.33.0 (`leanprover/lean4:v4.33.0`), Mathlib commit `db584cd6d46c92f209a44c0f1c829460d327499d` (2026-08-10).

**Check command:** `cd /opt/mathlib4 && lake env lean <file>`. All three files were recompiled while assembling this report (2026-12-03), each with an appended `#print axioms` line for every theorem.

| File | Compile | `sorry` | Theorems | Axioms |
|---|---|---|---|---|
| `files/lean/D181/S3Inertia.lean` | exit 0, no errors, no warnings | 0 | `odd_conj_inv`, `even_cube`, `τ₀_ne_one`, `lemma3b_core`, `lemma3b_core_galois`, `mu3_in_base`, `algEquiv_fixes_mu3` | all: `propext`, `Classical.choice`, `Quot.sound` |
| `files/lean/D181/NewtonPolygon.lean` | exit 0, no errors, no warnings | 0 | `three_dvd_ramification`, `nf41_case_lt`, `nf41_case_eq`, `nf41_case_gt_dvd`, `nf41_conclusion`, `nf41_final`, `nf42_2`, `nf63_N` (defs `SingleSegment`, `cubicVals`, `gVals`) | `nf41_case_eq`, `nf41_case_gt_dvd`: `propext`, `Quot.sound`; the others: `propext`, `Classical.choice`, `Quot.sound` |
| `files/lean/D181Identities.lean` | exit 0, no errors, no warnings | 0 | `disc_f`, `disc_f_polynomial`, `disc_f_Delta`, `subst_identity`, `subst_identity_poly`, `subst_identity_field`, `disc_g`, `disc_g_Delta`, `disc_g_nd_square`, `W_eq_of_cocycle`, `euler_quadric`, `grad_identity`, `u_tangent`, `W_eq_beta_pi`, `E_vanishes`, `deg_C`, `different_deg`, `RH_genus`, `table_sum`, `RH_genus_ge`, `detM_value`, `three_not_dvd_detM`, `thirtyone_not_dvd_detM`, `six73_not_dvd_detM`, `big_prime`, `dims`, `hilbert`, `h_vector`, `aux_counts` | subsets of {`propext`, `Classical.choice`, `Quot.sound`}; `hilbert` and `aux_counts` use none |

All theorems live in namespace `D181`. No `sorryAx` and no custom axioms appear.

`files/lean/D181/README.md` maps each theorem of the first two files to its sentence in the note and lists every added or weakened hypothesis.

**Conventions and modelling choices to keep in mind:**
- The discriminant is Mathlib's `Cubic.discr`, $b^2c^2-4ac^3-4b^3d-27a^2d^2+18abcd$ with the leading coefficient included. It equals `Polynomial.discr` when $2\neq0$.
- `SingleSegment` encodes "lower convex hull is one chord" as the slope inequality at every present interior point; an absent coefficient means valuation $+\infty$.
- `disc_g_nd_square` assumes $3\neq0$, matching the note's setting over $\mathbf Q(C)$. Because Lean defines $x/0=0$, the statement would also hold in characteristic 3, but that carries no mathematical content.
