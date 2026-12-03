# Lean formalization: Lemma 3(b) inertia core and Newton polygons (note good-reduction-proof-d181.md)

Toolchain: Lean 4.33.0 (leanprover/lean4:v4.33.0), Mathlib commit db584cd6d46c92f209a44c0f1c829460d327499d (2026-08-10).
Check: `cd /opt/mathlib4 && lake env lean <file>`. Both files compile with exit 0, 0 errors, 0 warnings, 0 `sorry`.
`#print axioms` reports only the standard propext, Classical.choice and Quot.sound (two theorems use only propext and Quot.sound).

| Lean theorem | Note sentence | Added or weakened hypotheses |
|---|---|---|
| `lemma3b_core` | §5 L3(b): "For a transposition σ and a generator τ of A₃ this gives ϑ(τ)⁻¹ = ϑ(τ), a contradiction" | ϑ : A₃ →* κˣ is any hom (no tameness input). Assumes ϑ(στσ⁻¹)=ϑ(τ) for all τ ∈ A₃ (the note's "σ̄ acts trivially on μ₃"). Concludes ¬Injective ϑ. The field structure is not used. |
| `lemma3b_core_galois` | L3(b): "ϑ(στσ⁻¹) = σ̄(ϑ(τ)) … σ̄ acts trivially on μ₃ … contradiction" | σ̄ is a ring automorphism φ of κ that fixes every x with x³=1. The fact ϑ(τ)³=1 is proved. |
| `mu3_in_base` | L3(b): "μ₃ ⊆ κ, so μ₃ ⊆ 𝐅_p" | Any base field F instead of 𝐅_p. "Algebraically closed in κ" is stated as: algebraic ⇒ in range of algebraMap. Primitivity is not needed. |
| `algEquiv_fixes_mu3` | L3(b): "σ̄ acts trivially on μ₃" | σ̄ is an F-algebra automorphism. Supplies the `hfix` hypothesis above. |
| `nf41_case_lt` | §4.1: "If 3k₁ < 2m, the Newton polygon of f has two slopes, so f has roots of two different valuations" | None. Concludes: not a single segment, strict slope increase at (1,k₁), and root valuations m−k₁ ≠ k₁/2. |
| `nf41_case_eq` | §4.1: "If 3k₁ = 2m, put Z = t^{m/3}Z' (m/3 = k₁/2 is an integer) … ā'b̄' ≠ 0" | Valuation data only: s = m/3 = k₁/2 ∈ ℤ, and the normalized valuations are (0,0,0). "Not a cube in char 0" is not formalized. |
| `nf41_case_gt_dvd` | §4.1: "If 3k₁ > 2m and 3∣m … 2Z'³ + b̄'" | Valuation data only: k₁−2s > 0 and m−3s = 0. Separability is not formalized. |
| `nf41_conclusion`, `nf41_final` | §4.1: "Finally 3∤m gives m ≥ 1, and then 3k₁ > 2m gives k₁ ≥ 1" (plus exhaustiveness of the cases) | k₁, m ≥ 0 (a, b regular). The step "in none of the three cases is e = 3" is not formalized. |
| `nf42_2` | §4.2(2): "v(b) = −1, v(a) ≥ 0; the Newton polygon of f is the segment from (0,−1) to (3,0)" | None. The combinatorial e = 3 statement is `three_dvd_ramification`. |
| `nf63_N` | §6.3(N): "c₀ < 0, 3∤c₀, Ā₁, B̄ regular ⇒ single segment (0,c₀)–(3,0), one place with e = 3" | Regular is stated as: present valuation ≥ 0, or the coefficient is absent. Wildness / d_P ≥ 3 is not formalized. |

`SingleSegment n c₀ cₙ v` says that every finite interior point (i,vᵢ) satisfies n·vᵢ ≥ (n−i)c₀ + i·cₙ. This is the slope inequality: no point lies strictly below the chord, so the lower convex hull is that chord.
