import Mathlib

/-!
# Newton-polygon combinatorics of §4.1, §4.2(2), §6.3(N) (good-reduction-proof-d181.md)

Depth (binding choice): combinatorial only — slope / lower-convex-hull inequalities on
integer valuation data. Points are `(i, vᵢ)`; an absent coefficient (valuation +∞) is
`none`. The passage "valuation data → field-theoretic ramification" (Newton-polygon theorem,
non-cube / separability of the reduced polynomial) is NOT formalized.
-/

namespace D181

/-- The lower convex hull of `{(0,c₀), (n,cₙ)} ∪ {(i, vᵢ) : vᵢ ≠ ∞, 0<i<n}` is the single
segment `(0,c₀)–(n,cₙ)` iff every interior point lies on or above that segment, i.e. the slope
from `(0,c₀)` to `(i,vᵢ)` is ≥ the segment slope: `(k - c₀)/i ≥ (cₙ - c₀)/n`, written
cross-multiplied as `n·k ≥ (n-i)·c₀ + i·cₙ`. -/
def SingleSegment (n : ℕ) (c₀ cₙ : ℤ) (v : ℕ → Option ℤ) : Prop :=
  ∀ i : ℕ, 0 < i → i < n → ∀ k : ℤ, v i = some k →
    (n : ℤ) * k ≥ ((n : ℤ) - i) * c₀ + (i : ℤ) * cₙ

/-- Valuation data of `2Z³ + 0·Z² + 3aZ + b` with `v(a)=k₁`, `v(b)=m` (residue char 0,
or ≥ 5, so `v(2)=v(3)=0`). -/
def cubicVals (k₁ : ℤ) : ℕ → Option ℤ
  | 1 => some k₁
  | _ => none

/-- Combinatorial meaning of "single segment of slope -c₀/3 with 3 ∤ c₀ ⇒ e = 3":
a root has valuation `-(-c₀/3) = c₀/3`; on a place of ramification index `e` this must become
an integer, i.e. `3 ∣ e·c₀`, which forces `3 ∣ e`. -/
theorem three_dvd_ramification (c₀ : ℤ) (h : ¬ (3 : ℤ) ∣ c₀) (e : ℤ) (he : (3 : ℤ) ∣ e * c₀) :
    (3 : ℤ) ∣ e := by
  rcases Int.prime_three.dvd_or_dvd he with h1 | h1
  · exact h1
  · exact absurd h1 h

/-! ## §4.1 (lines 248–259) -/

/-- **4.1, case 3k₁ < 2m.** Maps to: "If 3k₁ < 2m, the Newton polygon of f has two slopes, so
f has roots of two different valuations."
Statement: (i) the point (1,k₁) lies strictly below the segment (0,m)–(3,0), so the polygon is
not a single segment; (ii) the hull has a genuine vertex at (1,k₁): slope(0→1) = k₁-m is
strictly less than slope(1→3) = -k₁/2; (iii) the root valuations m-k₁ (one root) and k₁/2
(two roots) differ. -/
theorem nf41_case_lt (k₁ m : ℤ) (h : 3 * k₁ < 2 * m) :
    ¬ SingleSegment 3 m 0 (cubicVals k₁) ∧
    (2 * (k₁ - m) < -k₁) ∧
    ((m - k₁ : ℚ) ≠ (k₁ : ℚ) / 2) := by
  refine ⟨?_, by omega, ?_⟩
  · intro hs
    have := hs 1 (by norm_num) (by norm_num) k₁ rfl
    push_cast at this
    omega
  · intro heq
    have : (2 * (m - k₁) : ℚ) = k₁ := by rw [heq]; ring
    have h' : (2 * (m - k₁) : ℤ) = k₁ := by exact_mod_cast this
    omega

/-- **4.1, case 3k₁ = 2m.** Maps to: "If 3k₁ = 2m, put Z = t^{m/3} Z' (m/3 = k₁/2 is an
integer): the reduced polynomial is 2Z'³ + 3ā'Z' + b̄' with ā'b̄' ≠ 0."
Combinatorial content: the shift s = m/3 = k₁/2 is an integer, and after Z = t^s Z' and
division by t^{3s} the valuations of (lead, Z-coeff, const) are (0, k₁-2s, m-3s) = (0,0,0),
i.e. both lower coefficients survive in the reduction. (Not formalized: "not a cube in
char 0".) Hypothesis added: none. -/
theorem nf41_case_eq (k₁ m : ℤ) (h : 3 * k₁ = 2 * m) :
    ∃ s : ℤ, m = 3 * s ∧ k₁ = 2 * s ∧ k₁ - 2 * s = 0 ∧ m - 3 * s = 0 ∧
      SingleSegment 3 m 0 (cubicVals k₁) := by
  refine ⟨m / 3, by omega, by omega, by omega, by omega, ?_⟩
  intro i hi hi3 k hk
  interval_cases i
  · simp [cubicVals] at hk; subst hk; push_cast; omega
  · simp [cubicVals] at hk

/-- **4.1, case 3k₁ > 2m, 3 ∣ m.** Maps to: "If 3k₁ > 2m and 3 ∣ m, the same substitution gives
2Z'³ + b̄' with b̄' ≠ 0."
Combinatorial content: with s = m/3 the normalized valuations are (0, k₁-2s, m-3s) with
k₁-2s > 0 (so ā' = 0) and m-3s = 0 (so b̄' ≠ 0). (Not formalized: separability.) -/
theorem nf41_case_gt_dvd (k₁ m : ℤ) (h : 3 * k₁ > 2 * m) (h3 : (3 : ℤ) ∣ m) :
    ∃ s : ℤ, m = 3 * s ∧ k₁ - 2 * s > 0 ∧ m - 3 * s = 0 := by
  obtain ⟨s, rfl⟩ := h3
  exact ⟨s, rfl, by omega, by omega⟩

/-- **4.1, exhaustiveness + conclusion.** Maps to: "In none of the three cases is there a single
place with e = 3. Finally 3 ∤ m gives m ≥ 1, and then 3k₁ > 2m gives k₁ ≥ 1."
Statement: the integer pairs (k₁,m) outside the three cases above are exactly those with
3 ∤ m and 3k₁ > 2m; for these, regularity (k₁, m ≥ 0, the hypothesis "a, b regular at Q")
gives m ≥ 1 and k₁ ≥ 1; and the polygon is then a single segment (0,m)–(3,0) with 3 ∤ m. -/
theorem nf41_conclusion (k₁ m : ℤ) (hk : 0 ≤ k₁) (hm : 0 ≤ m)
    (h1 : ¬ (3 * k₁ < 2 * m)) (h2 : ¬ (3 * k₁ = 2 * m))
    (h3 : ¬ (3 * k₁ > 2 * m ∧ (3 : ℤ) ∣ m)) :
    ¬ (3 : ℤ) ∣ m ∧ 3 * k₁ > 2 * m ∧ 1 ≤ m ∧ 1 ≤ k₁ ∧
      SingleSegment 3 m 0 (cubicVals k₁) := by
  have hgt : 3 * k₁ > 2 * m := by omega
  have hnd : ¬ (3 : ℤ) ∣ m := fun hd => h3 ⟨hgt, hd⟩
  have hm1 : 1 ≤ m := by
    rcases (show m = 0 ∨ 1 ≤ m by omega) with h0 | h0
    · exact absurd (h0 ▸ dvd_zero 3) hnd
    · exact h0
  refine ⟨hnd, hgt, hm1, by omega, ?_⟩
  intro i hi hi3 k hkv
  interval_cases i
  · simp [cubicVals] at hkv; subst hkv; push_cast; omega
  · simp [cubicVals] at hkv

/-- Final sentence of 4.1 in isolation: "3 ∤ m gives m ≥ 1, and then 3k₁ > 2m gives k₁ ≥ 1"
(with m ≥ 0 from "b regular at Q"; k₁ ≥ 0 is not even needed). -/
theorem nf41_final (k₁ m : ℤ) (hm : 0 ≤ m) (hnd : ¬ (3 : ℤ) ∣ m) (hgt : 3 * k₁ > 2 * m) :
    1 ≤ m ∧ 1 ≤ k₁ := by
  have : m ≠ 0 := by rintro rfl; exact hnd (dvd_zero 3)
  omega

/-! ## §4.2(2) (line 295) -/

/-- **4.2(2).** Maps to: "At Q ∈ B₃: v_Q(b) = -1, v_Q(a) ≥ 0; the Newton polygon of f is the
segment from (0,-1) to (3,0), so Y → C is totally ramified above Q."
Statement: single segment holds for every k₁ = v(a) ≥ 0, and (combinatorial e = 3) any e with
3 ∣ e·(-1) is divisible by 3. Hypothesis weakened: v(a) ≥ 0 can be relaxed to 3k₁ ≥ -2. -/
theorem nf42_2 (k₁ : ℤ) (hk : 0 ≤ k₁) :
    SingleSegment 3 (-1) 0 (cubicVals k₁) ∧
      ∀ e : ℤ, (3 : ℤ) ∣ e * (-1) → (3 : ℤ) ∣ e := by
  refine ⟨?_, fun e he => three_dvd_ramification (-1) (by decide) e he⟩
  intro i hi hi3 k hkv
  interval_cases i
  · simp [cubicVals] at hkv; subst hkv; push_cast; omega
  · simp [cubicVals] at hkv

/-! ## §6.3(N) (lines 493–498) -/

/-- Valuation data of ḡ = 2z³ + 2B̄z² + Ā₁z + Ā₀/ℓ̄ at Q (char 3, v(2)=0):
`v₂ = v(B̄)`, `v₁ = v(Ā₁)`, each `none` if that coefficient vanishes. -/
def gVals (vB vA1 : Option ℤ) : ℕ → Option ℤ
  | 1 => vA1
  | 2 => vB
  | _ => none

/-- **6.3(N).** Maps to: "If c₀ = v_Q(Ā₀) - v_Q(ℓ̄) is negative and prime to 3, and Ā₁, B̄ are
regular at Q, then the Newton polygon of ḡ at Q is the single segment from (0,c₀) to (3,0), so
there is one place P above Q with e = 3."
Hypotheses: c₀ < 0, 3 ∤ c₀, and "regular" = each present valuation is ≥ 0. Conclusion: single
segment, and the combinatorial e = 3 statement. (Wildness / d_P ≥ 3 not formalized.) -/
theorem nf63_N (c₀ : ℤ) (hneg : c₀ < 0) (h3 : ¬ (3 : ℤ) ∣ c₀) (vB vA1 : Option ℤ)
    (hB : ∀ k, vB = some k → 0 ≤ k) (hA1 : ∀ k, vA1 = some k → 0 ≤ k) :
    SingleSegment 3 c₀ 0 (gVals vB vA1) ∧
      ∀ e : ℤ, (3 : ℤ) ∣ e * c₀ → (3 : ℤ) ∣ e := by
  refine ⟨?_, fun e he => three_dvd_ramification c₀ h3 e he⟩
  intro i hi hi3 k hkv
  interval_cases i
  · have := hA1 k hkv; push_cast; omega
  · have := hB k hkv; push_cast; omega

end D181

#print axioms D181.three_dvd_ramification
#print axioms D181.nf41_case_lt
#print axioms D181.nf41_case_eq
#print axioms D181.nf41_case_gt_dvd
#print axioms D181.nf41_conclusion
#print axioms D181.nf41_final
#print axioms D181.nf42_2
#print axioms D181.nf63_N
