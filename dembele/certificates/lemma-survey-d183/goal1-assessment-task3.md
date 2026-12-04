# Task 3: assessment of goal (1), identifying C or Jac(C)

Provenance: every reference below is MEMORY (ledger, Task 2). No paper was opened in this task. Theorem statements are recalled, not checked. Labels: **[KNOWN]** = theorem as recalled; **[OURS]** = our inference or proposal; **[NS]** = not stated in the setting sheet.

Setting: $C\subset\mathbf P^{15}_{\mathbf Q}$ is canonical, genus 16, non-hyperelliptic. $F=\mathbf Q(\zeta_{32})^+$, $[F:\mathbf Q]=8$. $V_\ell(\mathrm{Jac}\,C)$ has dimension $2g=32$ over $\mathbf Q_\ell$. Good reduction of $\mathrm{Jac}(Y)$ at odd $p$ is proved, so $\mathrm{Jac}(C)$, an isogeny factor, is unramified at odd $p$ (Néron–Ogg–Shafarevich). Hecke-field data for $\mathrm{Jac}(C)$ are [NS].

## Summary of verdicts
| Route | Verdict |
|---|---|
| (a) Faltings–Serre / Livné | Does not work as a proof. At $\ell=2$ the residual field is the unknown, and the prime set is astronomically large. At odd $\ell$ it needs real multiplication (RM) first, so it reduces to (b). Feasible only as extra evidence. |
| (b) Modularity lifting / potential modularity | Does not work now. Every input hypothesis (2-dimensional representation, residual modularity) is itself a goal-(1) statement. Feasible at a stated cost only after RM and residual modularity are supplied. It gives an isogeny class at best. |
| (c) CM points, automorphisms, stable reduction | Automorphisms and stable reduction give necessary conditions only. CM points give a sufficient criterion only when combined with a height bound, and that is route A. Computing the stable reduction of C at 2 does not work at genus 16. |
| (d) Isogeny + Torelli | Isogeny does not identify the curve. Torelli needs a polarized isomorphism. Goal (2) does not need goal (1). |
| (e) Literature methods | Each rigorous step is named below. Only the Sturm-type vanishing-order argument, and its 2-adic height version (route A), scales plausibly. |
| (f) Route A margin | Feasible, with modest gains. |

## (a) Faltings–Serre / Livné
**Theorem [KNOWN, MEMORY B1, B2]:** Faltings gives, via Chebotarev and Brauer–Nesbitt, that semisimple $\ell$-adic representations unramified outside $S$ with equal Frobenius traces on a density-one set are isomorphic. The Serre–Livné version gives a finite set $T$ of primes at $\ell=2$.

**Hypotheses.** (i) The two residual representations $\bar\rho_1,\bar\rho_2$ are isomorphic. (ii) Both representations are unramified outside a known $S$. (iii) $T$ is chosen so that Frobenius classes hit every nonzero class of $\mathrm{Gal}(M/L)$. Here $L$ is the residual field and $M$ is the maximal elementary 2-extension of $L$ unramified outside $S\cup\{2\}$ (as recalled; to be verified).

**Which $\ell$.**
- $\ell=2$ has the smallest $S=\{2\}$, but the residual field $L=\mathbf Q(\mathrm{Jac}(C)[2])$ is the unknown of goal (2).
- Matching $\bar\rho$ is circular. It is a mod-2 Faltings–Serre statement whose finite check needs a bound on $|\mathrm{Gal}(L/\mathbf Q)|$. The only a priori bound is $|\mathrm{GL}_{32}(\mathbf F_2)|\approx 2^{1000}$, which is useless.
- At odd $\ell$ (say 3) the residual modular side is known, but one needs $\bar\rho_\ell(\mathrm{Jac}\,C)\cong\bar\rho_{f,\ell}$. That again needs the identification of the Galois-module structure, that is, RM by the Hecke field. This is circular with (b).

**Size of the prime set.** If $L$ were Dembélé's field, $|\mathrm{Gal}|\ge|\mathrm{SL}_2(\mathbf F_{256})|^2\approx 2.8\times10^{14}$. The classes in the identity coset need primes that split completely in $L$. Density is $\sim10^{-14}$, so the smallest such prime is $\gtrsim10^{14}$. Counting points at such primes on a genus-16 curve is out of reach. [OURS: this depends on the recalled form of the criterion.]

**Frobenius polynomials.**
- Over $\mathbf F_p$ the characteristic polynomial has degree 32, and the functional equation reduces it to $\#C(\mathbf F_{p^k})$, $k\le16$.
- Brute-force enumeration (projection to $\mathbf P^1$, degree at most about 10, then root-finding) is feasible only for $p=3$ ($3^{16}\approx4\times10^7$). It is infeasible for $p=31$ ($31^{16}\approx7\times10^{23}$).
- p-adic cohomology (Tuitman E1, Castryck–Tuitman E2; ledger scope unverified) works on a plane or low-degree model. The Frobenius matrix has size of order $2g$ to several times $2g$ (about $10^2$), with p-adic precision about $g\log_p$-scale. [OURS: not tested.] The cost grows roughly linearly in $p$ (rough), so $p\sim10^2$ is plausible, $p\sim10^4$ is doubtful, and $p\sim10^{14}$ is impossible. A smooth low-degree model of C is needed and has not been constructed. Whether the method applies to a genus-16 curve of gonality about 10 is unverified.

**Over F versus over Q** [OURS, from the induction formula].
- For a prime $\mathfrak P|p$ of $F$ of degree $f$, the factor of $\det(X-\mathrm{Frob}_p\mid\mathrm{Ind}\rho)$ is $X^{2f}-a_{\mathfrak P}X^f+N\mathfrak P$.
- Over $\mathbf Q$, the trace at $p$ sees only the degree-1 primes: $p\equiv\pm1\pmod{32}$ (31, 97, 127, 191, 223, 257, …), each giving 8 values $a_{\mathfrak P}$ in the Hecke field.
- At inert primes ($p=3$ has $f=8$) one gets a single $a_{\mathfrak P}$, with norm $3^8$.
- Over $F$, each prime of $F$ needs the Frobenius of $\mathrm{Frob}_p^f$ on $V_\ell$. This follows from the degree-32 polynomial at $p$, with no further counts.
- Also, $V_\ell|_{G_F}$ is $\mathrm{Gal}(F/\mathbf Q)$-stable. If the form is not a Galois-orbit invariant, then $V_\ell$ is a sum of Galois conjugates. The dimension count $32=16d_f$ gives $d_f=2$ for a single orbit of size 8. This is a guess, since the Hecke field is [NS].

**Verdict: does not work as a proof (circular at $\ell=2$, needs RM at odd $\ell$).** It is feasible only to upgrade the evidence with a handful more primes (up to $p\sim10^2$, if a low-degree model gives p-adic counts). The hypotheses violated are (i) and the bound in (iii).

## (b) Modularity lifting / potential modularity
**Theorems [KNOWN, MEMORY C1–C3, C5].** Khare–Wintenberger (over $\mathbf Q$), Kisin (2-adic Barsotti–Tate), BLGGT (potential automorphy). Typical hypotheses: $\rho:G_F\to\mathrm{GL}_2(\mathcal O)$ odd, geometric, with prescribed Hodge–Tate weights or Barsotti–Tate at $\ell$; $\bar\rho$ modular; $\bar\rho|_{F(\zeta_\ell)}$ absolutely irreducible or adequate (for $\ell=2$ this needs checking, e.g. $\mathrm{SL}_2(\mathbf F_q)$, $q$ large).

**RM first?** Yes. These theorems apply to 2-dimensional representations. A 32-dimensional $V_\ell(\mathrm{Jac}\,C)$ is not such a representation unless $\mathrm{End}^0(\mathrm{Jac}\,C)$ is known to contain an RM field of degree 16 over $\mathbf Q$ (so $\mathrm{Jac}(C)$ splits over $F$ into GL$_2$-type pieces). Frobenius characteristic polynomials only give an upper bound on $\mathrm{End}$. Certified endomorphism computation (D1) is documented only at low genus, which is unverified and certainly not genus 16. So (b) requires the structure that goal (1) would provide. Potential modularity does not need residual modularity as input, but still needs the 2-dimensional representation. It gives modularity only over an unspecified totally real $F'$, and the finite level comparison over $F'$ is not controlled.

**Residual hypotheses.**
- $\ell=2$: the local prime above 2 in $F$ is totally ramified of degree 8, so Fontaine–Laffaille is excluded and one needs potentially Barsotti–Tate lifting over a ramified field. The recalled theorems cover this only for $F=\mathbf Q$ (Kisin, Khare–Wintenberger). The residual hypothesis (adequacy of $\mathrm{SL}_2(\mathbf F_{256})$ at $\ell=2$) is plausibly true but unverified. Serre's conjecture over $F$ at $\ell=2$ is not available.
- Small odd $\ell$ (3): the prime of $F$ above 3 is inert (order of 3 in $(\mathbf Z/32)^\times/\pm1$ is 8), so $e=1<\ell-1$ and Fontaine–Laffaille applies at weight 2. Residual irreducibility of $\bar\rho_{\ell}$ for $\mathrm{Jac}(C)$ is unknown, and so is residual modularity (circular with (a)).

**After modularity.** [KNOWN-style, MEMORY] The form is Steinberg at $\mathfrak p_2$ (Cerednik–Drinfeld toric reduction, quaternion algebra ramified at $\mathfrak p_2$), weight 2, level supported at $\mathfrak p_2$, so the level and weight are bounded and the comparison is a finite Hecke computation. The Brumer–Kramer bound (F6) for the conductor exponent at 2 should be checked. Over $F$ the form lives at level $\mathfrak p_2$, not level 1 (the Serre level away from 2 is 1). This reading is [OURS].

**Verdict: does not work now; feasible at a stated cost** (an RM proof plus residual modularity) **and then only an isogeny-class statement, not an equation.**

## (c) CM points, automorphisms, stable reduction at 2
- **CM points.** The 17 CM-point matches are numerical. A rigorous criterion exists: route A. It is a sufficient criterion (vanishing of the quadric residuals to a certified precision beyond the height bound at all CM points and orders). It determines C only after the precision $P=10480$ has been reached with certified actual input data. The marking of $P_{32}$ versus $B_3$ is not covered.
- **Automorphisms.** $\mathrm{Aut}(C)$ is a necessary condition (Atkin–Lehner-type quotients). It does not determine the curve (a group does not determine a genus-16 curve).
- **Stable reduction at 2, Cerednik–Drinfeld [KNOWN, G1, G2].** The Shimura curve (over $F_{\mathfrak p_2}$, degree 8 over $\mathbf Q_2$) is a Mumford curve $\Gamma\backslash\Omega$ with $\Gamma$ from the definite quaternion algebra over $F$ ramified at the 8 real places. The graph $\Gamma\backslash T$ has first Betti number about 16. On the Shimura side this graph is computable by quaternion ideal-class computations (Dembélé-style).
- **Computing the stable reduction of C.** There is no general algorithm for a non-hyperelliptic genus-16 curve in $\mathbf P^{15}$ over $\mathbf Q_2$ with unknown semistability extension. Cluster pictures cover only hyperelliptic or superelliptic cases (E4, Obus–Wewers are not in the ledger). It is a research project of unclear cost. Even if the graph matched, one would only get a necessary condition. Sufficiency requires comparing the Schottky group (period data), which is again the route A computation.

**Verdict: automorphisms and stable reduction do not work (necessary only). CM points work only as route A (feasible at cost: 20–27 days, not started).**

## (d) Isogeny of Jacobians + Torelli
**Theorem [KNOWN, G3]:** If $(J(C),\theta)\cong(J(C'),\theta')$ as principally polarized abelian varieties over $k$, then $C\cong C'$ over $\bar k$; if $C$ is non-hyperelliptic, over $k$ (the $\pm1$ ambiguity cannot be a twist). Our C is canonically embedded, hence non-hyperelliptic.

**What an isogeny gives.** By Faltings' isogeny theorem, $\mathrm{Jac}(C)\sim A$ over a number field iff $V_\ell$ are isomorphic Galois modules. It gives L-functions, Frobenius polynomials and the Jordan–Hölder factors of $A[n]$.

**What it does not give.**
1. It need not be an isomorphism (degree $>1$).
2. It need not carry $\theta_C$ to $\theta_X$: $\varphi^*\lambda_X$ is a polarization of $\mathrm{Jac}(C)$ that is principal only if $\ker\varphi=0$ and compatible; a given abelian variety can carry several non-isomorphic principal polarizations.
3. An unpolarized isomorphism $\mathrm{Jac}(C)\cong\mathrm{Jac}(X)$ does not give $C\cong X$ either (Torelli needs $\theta$).
4. The isogeny class contains many abelian varieties that are not Jacobians.

So isogeny alone does not identify the curve.

**Extra input that would.** A certified isomorphism of principally polarized abelian varieties (for example matching period matrices with a certified bound, or an isomorphism of $T_\ell$ with Weil pairing at all $\ell$ dividing the possible degrees plus a degree bound). This is far beyond genus 16 in the cited certified-endomorphism algorithms (D1; scope unverified).

**Separation of the goals [OURS].** Goal (2) needs only the Galois-module (isogeny-class) statement: a composition factor of $\mathrm{Jac}(\cdot)[2]$ with non-solvable image forces a non-solvable Galois group, and the semisimplification of $A[2]$ is an isogeny invariant (Brauer–Nesbitt). But that statement must be about $\mathrm{Jac}(Y)$, and $\mathrm{Jac}(C)$ is only a factor of it. Whether $V_1,V_2$ lie in the $\mathrm{Jac}(C)$ part or in the 48-dimensional Prym part is [NS]. Hence goal (2) needs Hecke structure on $Y$ or a mod-2 isogeny statement for $\mathrm{Jac}(Y)$, not the identification of C as a curve.

**Verdict: does not work for goal (1). Useful for goal (2) only through Galois-module statements.**

## (e) Methods in the literature for proving that equations are Shimura curves (all MEMORY)
| Method | Step that makes it rigorous | Scales to genus 16, $[F:\mathbf Q]=8$? |
|---|---|---|
| Belyi / triangle groups (Elkies A1, Voight A2, Sijsling A4, Klug et al. A9) | Uniqueness of the Belyi map for given ramification data, plus a degree count | No: needs a triangle or $(1;e)$ group; none is arithmetic of degree 8 [OURS, Takeuchi list from memory]. |
| Genus 2, CM points on Igusa moduli (González–Rotger A5) | Moduli interpretation (QM abelian surfaces) and CM-point interpolation | No: C is not a moduli space of abelian varieties of PEL type for $F$ of degree 8. |
| Cerednik–Drinfeld / Mumford uniformization (Kurihara A8, Molina A6, Guo–Yang A7) | Equality of Schottky groups, or of the stable-reduction data, with the arithmetic $\Gamma$ | Not at genus 16: needs the semistable model of C over a ramified extension of $\mathbf Q_2$. |
| Archimedean power series with a Sturm-type bound (Voight–Willis A3) | A nonzero section of $\omega^{\otimes4}$ has at most $60$ zeros ($\deg=2(2g-2)=60$), so vanishing to order 61 at a point proves a relation | Plausible in principle. Needs a fundamental domain for a degree-8 Fuchsian group with certified expansions. No example at this scale is known to me [unverified]. |
| 2-adic evaluation at CM points with a height bound (route A, D155) | Height bound (Zhao, Yuan–Zhang, …) exceeded by the 2-adic precision, so the residual vanishes identically | This is the proposal: precision $P=10480$, margin $0.1694$ at order 2, 20–27 days. |

## (f) Making route A cheaper or more robust [OURS, from the setting sheet figures]
- Margin at order 2 is $0.1693677259$ in normalized units. Each $+8$ in $P$ adds $\log2$. A uniform loss of 3 binary digits is tolerable and 4 fails. So the margin is thin.
- Without finite-content improvement route A needs $P=14408$; without tropical gain $P=10608$. Both are compensating assumptions to double-check by an independent reader (the proof has had only machine-referee review).
- Options: (1) use more CM points or higher vanishing orders to lower $F_n$ (orders 1 and 2 have margins 6.1 and 0.17, so the weakest link is order 2; dropping to order 1 may need a larger height bound but should be recomputed); (2) obtain a human check of the height constants ($\hbar_L^+$, $\theta$, $C_n$) with exact rational arithmetic; (3) run at $P\ge10600$ to buy $\ge\log2/8\cdot$ margin, at a cost of a few percent in run time; (4) separate the marking argument ($P_{32}$ vs $B_3$) early since it is not covered by the criterion.
- Verdict: feasible; gains are modest. No change makes route A cheap.

## Open points
- All verdicts rest on MEMORY citations; Task 2's entries A11, B4–B6, F2, D1 are uncertain.
- The form of the finite Faltings–Serre criterion, the adequacy of $\mathrm{SL}_2(\mathbf F_{256})$ at $\ell=2$, and the Brumer–Kramer exponent were not checked.
