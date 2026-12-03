import Mathlib

/-!
# Group-theoretic core of Lemma 3(b) (good-reduction-proof-d181.md, §5, lines 375–389)

Note, Lemma 3(b): "there is an injective character ϑ : I → μ₃(κ) with
ϑ(στσ⁻¹) = σ̄(ϑ(τ)) … Injectivity forces μ₃ ⊆ κ, so μ₃ ⊆ 𝐅_p and σ̄ acts trivially on μ₃.
For a transposition σ and a generator τ of A₃ this gives ϑ(τ)⁻¹ = ϑ(τ), a contradiction."

Here `I = A₃ = alternatingGroup (Fin 3) ≤ Perm (Fin 3) = S₃`.
-/

open Equiv Equiv.Perm

namespace D181

/-- Finite check in S₃: conjugating a non-identity even permutation by an odd one inverts it. -/
theorem odd_conj_inv :
    ∀ σ τ : Perm (Fin 3), sign σ = -1 → sign τ = 1 → τ ≠ 1 → σ * τ * σ⁻¹ = τ⁻¹ := by
  decide

/-- Finite check in S₃: every even permutation has cube 1. -/
theorem even_cube :
    ∀ τ : Perm (Fin 3), sign τ = 1 → τ ^ 3 = 1 := by
  decide

/-- The 3-cycle `c[0,1,2]` is a non-identity element of A₃ (a generator). -/
def τ₀ : alternatingGroup (Fin 3) :=
  ⟨finRotate 3, by rw [mem_alternatingGroup]; decide⟩

theorem τ₀_ne_one : (τ₀ : Perm (Fin 3)) ≠ 1 := by decide

/-- Conjugation of A₃ by any σ ∈ S₃ (A₃ is normal). -/
def conjA3 (σ : Perm (Fin 3)) (τ : alternatingGroup (Fin 3)) : alternatingGroup (Fin 3) :=
  ⟨σ * τ * σ⁻¹, by
    have := τ.2
    rw [mem_alternatingGroup] at this ⊢
    simp [Perm.sign_mul, this]⟩

/-- **Lemma 3(b), core (version 1).**
Maps to: "For a transposition σ and a generator τ of A₃ this gives ϑ(τ)⁻¹ = ϑ(τ),
a contradiction [with injectivity]."
Hypothesis as in the note *after* the step "σ̄ acts trivially on μ₃":
`ϑ(στσ⁻¹) = ϑ(τ)` for all τ ∈ A₃. Weakening: ϑ is any monoid hom to κˣ (no tameness /
Serre input; κ any field — in fact any monoid works). Conclusion: ϑ is not injective. -/
theorem lemma3b_core {κ : Type*} [Field κ] (ϑ : alternatingGroup (Fin 3) →* κˣ)
    (σ : Perm (Fin 3)) (hσ : σ.IsSwap)
    (htriv : ∀ τ : alternatingGroup (Fin 3), ϑ (conjA3 σ τ) = ϑ τ) :
    ¬ Function.Injective ϑ := by
  intro hinj
  have hs : sign σ = -1 := hσ.sign_eq
  have hconj : conjA3 σ τ₀ = τ₀⁻¹ := by
    apply Subtype.ext
    exact odd_conj_inv σ τ₀ hs (by rw [← mem_alternatingGroup]; exact τ₀.2) τ₀_ne_one
  have h1 : ϑ τ₀⁻¹ = ϑ τ₀ := by rw [← hconj]; exact htriv τ₀
  have h2 : τ₀⁻¹ = τ₀ := hinj h1
  -- τ₀⁻¹ ≠ τ₀ since τ₀² ≠ 1
  have : ((τ₀⁻¹ : alternatingGroup (Fin 3)) : Perm (Fin 3)) ≠ (τ₀ : Perm (Fin 3)) := by decide
  exact this (congrArg Subtype.val h2)

/-- **Lemma 3(b), core (version 2, closer to the note's wording).**
Maps to: "ϑ(στσ⁻¹) = σ̄(ϑ(τ)) for σ ∈ D … σ̄ acts trivially on μ₃ … a contradiction."
Hypotheses: a ring automorphism `φ` of κ (the image σ̄ of the transposition σ) with
`ϑ(στσ⁻¹) = φ(ϑ(τ))`, and `φ` fixes every cube root of unity in κ (this is what
"μ₃ ⊆ 𝐅_p" gives, see `mu3_in_base` below). The step "ϑ(τ) ∈ μ₃" is *proved*
(τ³ = 1 in A₃), not assumed. Conclusion: ϑ is not injective. -/
theorem lemma3b_core_galois {κ : Type*} [Field κ] (ϑ : alternatingGroup (Fin 3) →* κˣ)
    (σ : Perm (Fin 3)) (hσ : σ.IsSwap) (φ : κ ≃+* κ)
    (hequiv : ∀ τ : alternatingGroup (Fin 3), (ϑ (conjA3 σ τ) : κ) = φ (ϑ τ))
    (hfix : ∀ x : κ, x ^ 3 = 1 → φ x = x) :
    ¬ Function.Injective ϑ := by
  apply lemma3b_core ϑ σ hσ
  intro τ
  have hcube : τ ^ 3 = 1 := by
    apply Subtype.ext
    have := τ.2
    rw [mem_alternatingGroup] at this
    simpa using even_cube τ this
  have hx : ((ϑ τ : κˣ) : κ) ^ 3 = 1 := by
    rw [← Units.val_pow_eq_pow_val, ← map_pow, hcube, map_one, Units.val_one]
  apply Units.ext
  rw [hequiv τ, hfix _ hx]

/-- **Supporting lemma.** Maps to: "Injectivity forces μ₃ ⊆ κ, so μ₃ ⊆ 𝐅_p"
(κ = 𝐅_p(X_p), in which 𝐅_p is algebraically closed, Lemma 3(a)).
Generalisation: any base field `F` in place of `𝐅_p`; any ζ with ζ³ = 1 (primitivity not
needed). "F algebraically closed in κ" is the hypothesis `hac`. -/
theorem mu3_in_base {F κ : Type*} [Field F] [Field κ] [Algebra F κ]
    (hac : ∀ x : κ, IsAlgebraic F x → x ∈ Set.range (algebraMap F κ))
    (ζ : κ) (hζ : ζ ^ 3 = 1) : ζ ∈ Set.range (algebraMap F κ) := by
  apply hac
  refine ⟨Polynomial.X ^ 3 - Polynomial.C 1, ?_, ?_⟩
  · exact Polynomial.X_pow_sub_C_ne_zero (by norm_num) 1
  · simp [hζ]

/-- Consequence used in the note: an F-algebra automorphism of κ fixes μ₃(κ)
when F is algebraically closed in κ (feeds `hfix` of `lemma3b_core_galois`). -/
theorem algEquiv_fixes_mu3 {F κ : Type*} [Field F] [Field κ] [Algebra F κ]
    (hac : ∀ x : κ, IsAlgebraic F x → x ∈ Set.range (algebraMap F κ))
    (φ : κ ≃ₐ[F] κ) (x : κ) (hx : x ^ 3 = 1) : φ x = x := by
  obtain ⟨c, rfl⟩ := mu3_in_base hac x hx
  exact φ.commutes c

end D181

#print axioms D181.lemma3b_core
#print axioms D181.lemma3b_core_galois
#print axioms D181.mu3_in_base
#print axioms D181.algEquiv_fixes_mu3
