/-
  D181 note ("Good reduction of Y at every odd prime"): machine-checked algebraic
  identities and integer arithmetic.  Sorry-free; only standard axioms.

  Discriminant convention (binding): for a cubic a Z^3 + b Z^2 + c Z + d,
    disc = b^2 c^2 - 4 a c^3 - 4 b^3 d - 27 a^2 d^2 + 18 a b c d,
  leading coefficient included.  This is *exactly* Mathlib's `Cubic.discr`, and we
  also show it agrees with Mathlib's resultant-based `Polynomial.discr` for the
  cubic f = 2Z^3 + 3aZ + b whenever (2 : R) ≠ 0 (so that deg f = 3).
-/
import Mathlib

open Polynomial Finset

namespace D181

/-! ## Item 1.  Section 4, first paragraph:  disc(2Z^3 + 3aZ + b) = -108 (2a^3 + b^2). -/

/-- f = 2Z^3 + 0 Z^2 + 3a Z + b as a Mathlib `Cubic`. -/
def fCubic {R : Type*} [CommRing R] (a b : R) : Cubic R := ⟨2, 0, 3 * a, b⟩

/-- Note §4: "The discriminant of f is -108 (2a^3 + b^2)" (explicit-formula convention). -/
theorem disc_f {R : Type*} [CommRing R] (a b : R) :
    (fCubic a b).discr = -108 * (2 * a ^ 3 + b ^ 2) := by
  simp only [fCubic, Cubic.discr]
  ring

/-- Same statement with Mathlib's resultant/Sylvester-matrix discriminant `Polynomial.discr`. -/
theorem disc_f_polynomial {R : Type*} [CommRing R] (h2 : (2 : R) ≠ 0) (a b : R) :
    (C 2 * X ^ 3 + C (3 * a) * X + C b : R[X]).discr = -108 * (2 * a ^ 3 + b ^ 2) := by
  have hdeg : (C 2 * X ^ 3 + C (3 * a) * X + C b : R[X]).degree = 3 := by
    have := degree_cubic (R := R) (a := 2) (b := 0) (c := 3 * a) (d := b) h2
    simpa using this
  rw [discr_of_degree_eq_three hdeg]
  simp [coeff_X, coeff_C, coeff_X_pow]
  ring

/-- With a = F_4, b = F_7/ℓ and Δ = 2F_4^3 ℓ^2 + F_7^2 (note §0):
    disc f = -108 Δ / ℓ^2 (note §4). -/
theorem disc_f_Delta {K : Type*} [Field K] (F4 F7 ℓ : K) (hℓ : ℓ ≠ 0) :
    (fCubic F4 (F7 / ℓ)).discr = -108 * (2 * F4 ^ 3 * ℓ ^ 2 + F7 ^ 2) / ℓ ^ 2 := by
  rw [disc_f]
  field_simp

/-! ## Item 2.  Section 6.1 / 6.3(P): the substitution Z = B + 3z. -/

/-- g = 2z^3 + 2B z^2 + A1 z + A0' as a `Cubic`. -/
def gCubic {R : Type*} [CommRing R] (B A1 A0 : R) : Cubic R := ⟨2, 2 * B, A1, A0⟩

/-- Note §6.1: f(B+3z) = 27 g(z), with denominators cleared:
    3 A1 = 2B^2 + a and 27 A0' = 2B^3 + 3aB + b.  Holds in any commutative ring
    (for every element z; see `subst_identity_poly` for the polynomial identity). -/
theorem subst_identity {R : Type*} [CommRing R] (a b B A1 A0 z : R)
    (h1 : 3 * A1 = 2 * B ^ 2 + a) (h0 : 27 * A0 = 2 * B ^ 3 + 3 * a * B + b) :
    2 * (B + 3 * z) ^ 3 + 3 * a * (B + 3 * z) + b
      = 27 * (2 * z ^ 3 + 2 * B * z ^ 2 + A1 * z + A0) := by
  linear_combination (-9 * z) * h1 - h0

/-- The same as an identity in `R[X]`: (f.comp (B + 3X)) = 27 g. -/
theorem subst_identity_poly {R : Type*} [CommRing R] (a b B A1 A0 : R)
    (h1 : 3 * A1 = 2 * B ^ 2 + a) (h0 : 27 * A0 = 2 * B ^ 3 + 3 * a * B + b) :
    (C 2 * X ^ 3 + C (3 * a) * X + C b : R[X]).comp (C B + 3 * X)
      = 27 * (C 2 * X ^ 3 + C (2 * B) * X ^ 2 + C A1 * X + C A0) := by
  have h1' := congrArg (C : R → R[X]) h1
  have h0' := congrArg (C : R → R[X]) h0
  simp only [map_add, map_mul, map_pow] at h1' h0'
  simp only [add_comp, mul_comp, C_comp, X_pow_comp, X_comp, map_mul]
  have e2 : (C 2 : R[X]) = 2 := C_ofNat 2
  have e3 : (C 3 : R[X]) = 3 := C_ofNat 3
  have e27 : (C 27 : R[X]) = 27 := C_ofNat 27
  simp only [e2, e3, e27] at h1' h0' ⊢
  linear_combination (-9 * X) * h1' - h0'

/-- Field form with genuine division, A1 = (2B^2+a)/3, A0' = (2B^3+3aB+b)/27. -/
theorem subst_identity_field {K : Type*} [Field K] (h3 : (3 : K) ≠ 0) (a b B z : K) :
    2 * (B + 3 * z) ^ 3 + 3 * a * (B + 3 * z) + b
      = 27 * (2 * z ^ 3 + 2 * B * z ^ 2 + (2 * B ^ 2 + a) / 3 * z
              + (2 * B ^ 3 + 3 * a * B + b) / 27) := by
  have h27 : (27 : K) ≠ 0 := by
    have : (27 : K) = 3 ^ 3 := by norm_num
    rw [this]; exact pow_ne_zero 3 h3
  apply subst_identity a b B _ _ z
  · field_simp
  · field_simp

/-- Note §6.3(P): disc(g) = 3^{-6} disc(f), i.e. 3^6 disc(g) = disc(f), any commutative ring. -/
theorem disc_g {R : Type*} [CommRing R] (a b B A1 A0 : R)
    (h1 : 3 * A1 = 2 * B ^ 2 + a) (h0 : 27 * A0 = 2 * B ^ 3 + 3 * a * B + b) :
    3 ^ 6 * (gCubic B A1 A0).discr = (fCubic a b).discr := by
  simp only [gCubic, fCubic, Cubic.discr]
  linear_combination
    (324 * B ^ 2 * (3 * A1 + (2 * B ^ 2 + a))
      - 216 * ((3 * A1) ^ 2 + (3 * A1) * (2 * B ^ 2 + a) + (2 * B ^ 2 + a) ^ 2)
      + 648 * B * (27 * A0)) * h1
    + (-864 * B ^ 3 - 108 * (27 * A0 + (2 * B ^ 3 + 3 * a * B + b))
      + 648 * B * (2 * B ^ 2 + a)) * h0

/-- Note §6.3(P): disc(g) = 3^{-6} disc(f) = -4Δ/(27 ℓ^2). -/
theorem disc_g_Delta {K : Type*} [Field K] (h3 : (3 : K) ≠ 0) (discf discg Δ ℓ : K)
    (hg : 3 ^ 6 * discg = discf) (hf : discf = -108 * Δ / ℓ ^ 2) :
    discg = -4 * Δ / (27 * ℓ ^ 2) := by
  have h729 : (3 : K) ^ 6 ≠ 0 := pow_ne_zero 6 h3
  have hg' : discg = discf / 3 ^ 6 := by
    rw [eq_div_iff h729]; rw [← hg]; ring
  rw [hg', hf]
  have h27 : (27 : K) ≠ 0 := by
    have : (27 : K) = 3 ^ 3 := by norm_num
    rw [this]; exact pow_ne_zero 3 h3
  rcases eq_or_ne ℓ 0 with hℓ | hℓ
  · simp [hℓ]
  · field_simp
    ring

/-- Note §6.3(P): if -3Δnd = S^2 (identity (S)) and disc(g) = -4Δ/(27ℓ^2) then
    disc(g)·n·d = (2S/(9ℓ))^2. -/
theorem disc_g_nd_square {K : Type*} [Field K] (h3 : (3 : K) ≠ 0) (Δ n d S ℓ discg : K)
    (hS : -3 * Δ * n * d = S ^ 2) (hg : discg = -4 * Δ / (27 * ℓ ^ 2)) :
    discg * n * d = (2 * S / (9 * ℓ)) ^ 2 := by
  rw [hg]
  rcases eq_or_ne ℓ 0 with hℓ | hℓ
  · simp [hℓ]
  · have h9 : (9 : K) ≠ 0 := by
      have : (9 : K) = 3 ^ 2 := by norm_num
      rw [this]; exact pow_ne_zero 2 h3
    have h27 : (27 : K) ≠ 0 := by
      have : (27 : K) = 3 ^ 3 := by norm_num
      rw [this]; exact pow_ne_zero 3 h3
    rw [div_pow, mul_pow, mul_pow, ← hS]
    field_simp
    ring

/-! ## Item 3.  Lemma 1a (section 2), index type `Fin n`. -/

section Lemma1a

variable {K : Type*} [Field K] {n : ℕ}

/-- Lemma 1a, "By 1 and 2, W_ae(x) = x_e u_a - x_a u_e", u_a = W_ab(x)/x_b. -/
theorem W_eq_of_cocycle (W : Fin n → Fin n → K) (x : Fin n → K)
    (h1 : ∀ a b, W a b = -W b a)
    (h2 : ∀ a b e, x e * W a b - x b * W a e + x a * W b e = 0)
    (b : Fin n) (hb : x b ≠ 0) (a e : Fin n) :
    W a e = x e * (W a b / x b) - x a * (W e b / x b) := by
  have h := h2 a b e
  rw [h1 b e] at h
  have hinv : x b * (x b)⁻¹ = 1 := mul_inv_cancel₀ hb
  simp only [div_eq_mul_inv]
  linear_combination (-(x b)⁻¹) * h - W a e * hinv

/-- Euler's identity at a point for a quadratic form: ∑ ∂_i q(x) x_i = 2 q(x).
    (Uses Mathlib's `MvPolynomial.IsHomogeneous.sum_X_mul_pderiv`.) -/
theorem euler_quadric {R : Type*} [CommRing R] (q : MvPolynomial (Fin n) R)
    (hq : q.IsHomogeneous 2) (x : Fin n → R) :
    ∑ i, MvPolynomial.eval x (MvPolynomial.pderiv i q) * x i = 2 * MvPolynomial.eval x q := by
  have h := congrArg (MvPolynomial.eval x) hq.sum_X_mul_pderiv
  simp only [map_sum, map_mul, MvPolynomial.eval_X, nsmul_eq_mul,
    Nat.cast_ofNat, map_ofNat] at h
  rw [← h]
  exact Finset.sum_congr rfl fun i _ => mul_comm _ _

/-- Lemma 1a: ∑_i ∂_i q (x_b u_i - x_i u_b) = x_b (∇q·u) - 2 q(x) u_b. -/
theorem grad_identity {R : Type*} [CommRing R] (q : MvPolynomial (Fin n) R)
    (hq : q.IsHomogeneous 2) (x u : Fin n → R) (b : Fin n) :
    ∑ i, MvPolynomial.eval x (MvPolynomial.pderiv i q) * (x b * u i - x i * u b)
      = x b * ∑ i, MvPolynomial.eval x (MvPolynomial.pderiv i q) * u i
        - 2 * MvPolynomial.eval x q * u b := by
  rw [← euler_quadric q hq x]
  simp only [mul_sub, Finset.sum_sub_distrib, Finset.mul_sum, Finset.sum_mul]
  congr 1
  · exact Finset.sum_congr rfl fun i _ => by ring
  · exact Finset.sum_congr rfl fun i _ => by ring

/-- Lemma 1a chained: from 1, 2, 3 at a point x of the cone (q(x) = 0) with x_b ≠ 0,
    ∇q(x)·u = 0, i.e. u is tangent to the cone. -/
theorem u_tangent (W : Fin n → Fin n → K) (x : Fin n → K)
    (h1 : ∀ a b, W a b = -W b a)
    (h2 : ∀ a b e, x e * W a b - x b * W a e + x a * W b e = 0)
    (q : MvPolynomial (Fin n) K) (hq : q.IsHomogeneous 2) (hqx : MvPolynomial.eval x q = 0)
    (b : Fin n) (h3 : ∑ i, MvPolynomial.eval x (MvPolynomial.pderiv i q) * W i b = 0)
    (hb : x b ≠ 0) :
    ∑ i, MvPolynomial.eval x (MvPolynomial.pderiv i q) * (W i b / x b) = 0 := by
  have hW : ∀ i, W i b = x b * (W i b / x b) - x i * (W b b / x b) := fun i =>
    W_eq_of_cocycle W x h1 h2 b hb i b
  have key := grad_identity q hq x (fun i => W i b / x b) b
  simp only [← hW, hqx, h3, mul_zero, zero_mul, sub_zero] at key
  exact (mul_eq_zero.mp key.symm).resolve_left hb

/-- Lemma 1a: u = αx + βτ gives W_ae = β (x_e τ_a - x_a τ_e). -/
theorem W_eq_beta_pi (x τ : Fin n → K) (α β : K) (a e : Fin n) :
    x e * (α * x a + β * τ a) - x a * (α * x e + β * τ e) = β * (x e * τ a - x a * τ e) := by
  ring

/-- Lemma 1a: if W_ae = β π_ae and θ_ae = π_ae τ* in the fibre (a module M),
    then E_abc = W_ab θ_cb - W_cb θ_ab = 0. -/
theorem E_vanishes {M : Type*} [AddCommGroup M] [Module K M]
    (W π : Fin n → Fin n → K) (θ : Fin n → Fin n → M) (β : K) (τstar : M)
    (hW : ∀ a e, W a e = β * π a e) (hθ : ∀ a e, θ a e = π a e • τstar) (a b c : Fin n) :
    W a b • θ c b - W c b • θ a b = 0 := by
  rw [hW, hW, hθ, hθ, smul_smul, smul_smul, sub_eq_zero]
  congr 1
  ring

end Lemma1a

/-! ## Item 4.  Integer arithmetic used in the note. -/

/-- §0: canonical curve of genus 16 has degree 2g - 2 = 30. -/
theorem deg_C : 2 * 16 - 2 = 30 := by norm_num

/-- §4.4: different degree 18 + 2·9 = 36. -/
theorem different_deg : 18 + 2 * 9 = 36 := by norm_num

/-- §4.4: 2g(Y) - 2 = 3·30 + 36 forces g(Y) = 64. -/
theorem RH_genus (g : ℤ) (h : 2 * g - 2 = 3 * 30 + 36) : g = 64 := by omega

/-- §6.3 table: 1·1 + 16·1 + 4·4 + 1·3 = 36 (and 1 + 16 + 4 + 1 = 22 = 18 + 5 - 1 points). -/
theorem table_sum : 1 * 1 + 16 * 1 + 4 * 4 + 1 * 3 = 36 := by norm_num

/-- §6.3: deg 𝔇 ≥ 36 and 2g - 2 = 3·30 + deg 𝔇 give g ≥ 64. -/
theorem RH_genus_ge (g D : ℤ) (h : 2 * g - 2 = 3 * 30 + D) (hD : 36 ≤ D) : 64 ≤ g := by omega

/-- §0: det M = 5·13·17·139·311·137126333. -/
theorem detM_value : 5 * 13 * 17 * 139 * 311 * 137126333 = 6550256845428985 := by norm_num

theorem three_not_dvd_detM : ¬ (3 ∣ 5 * 13 * 17 * 139 * 311 * 137126333) := by norm_num
theorem thirtyone_not_dvd_detM : ¬ (31 ∣ 5 * 13 * 17 * 139 * 311 * 137126333) := by norm_num
theorem six73_not_dvd_detM : ¬ (673 ∣ 5 * 13 * 17 * 139 * 311 * 137126333) := by norm_num

/-- The large factor is prime (so the stated factorization is into primes). -/
theorem big_prime : Nat.Prime 137126333 := by norm_num

/-- §2: Rel has 16·105 = 1680 columns, 91·75 = 6825 rows, and dim Ω'_5 ⊗ Q = 1680 - 1380 = 300. -/
theorem dims : 16 * 105 = 1680 ∧ 91 * 75 = 6825 ∧ 1680 - 1380 = 300 := by norm_num

/-- §0: Hilbert function 30d - 15 gives 45, 75, 105 in degrees 2, 3, 4; 91 = C(17,2) - 45. -/
theorem hilbert : 30 * 2 - 15 = 45 ∧ 30 * 3 - 15 = 75 ∧ 30 * 4 - 15 = 105 ∧
    Nat.choose 17 2 - 45 = 91 := by decide

/-- §1: h-vector 1 + 14 + 14 + 1 = 30. -/
theorem h_vector : 1 + 14 + 14 + 1 = 30 := by norm_num

/-- §4.2 and §4.3 auxiliary counts: 60 - 17 - 3 = 40, 120 - 40 = 80 = 2·40, 19·30 = 570 > 18·30. -/
theorem aux_counts : 60 - 17 - 3 = 40 ∧ 120 - 40 = 80 ∧ 80 = 2 * 40 ∧ 19 * 30 = 570 ∧
    18 * 30 < 570 := by decide

end D181

#print axioms D181.disc_f
#print axioms D181.disc_f_polynomial
#print axioms D181.disc_f_Delta
#print axioms D181.subst_identity
#print axioms D181.subst_identity_poly
#print axioms D181.subst_identity_field
#print axioms D181.disc_g
#print axioms D181.disc_g_Delta
#print axioms D181.disc_g_nd_square
#print axioms D181.W_eq_of_cocycle
#print axioms D181.euler_quadric
#print axioms D181.grad_identity
#print axioms D181.u_tangent
#print axioms D181.W_eq_beta_pi
#print axioms D181.E_vanishes
#print axioms D181.RH_genus
#print axioms D181.RH_genus_ge
#print axioms D181.table_sum
#print axioms D181.detM_value
#print axioms D181.three_not_dvd_detM
#print axioms D181.thirtyone_not_dvd_detM
#print axioms D181.six73_not_dvd_detM
#print axioms D181.big_prime
#print axioms D181.dims
#print axioms D181.hilbert
#print axioms D181.h_vector
#print axioms D181.aux_counts
