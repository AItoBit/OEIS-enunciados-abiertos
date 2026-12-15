import FormalConjectures.OEIS.«153330»

/-!
# From an individual first-hit residue estimate to the exact A153330 third statement

The hypothesis is the integer form of a bound on each terminating orbit.
-/

namespace GapReduction

open OeisA153330

/-- This type includes all input conditions and exceptions in the original declaration. -/
def Target : Prop := type_of% @OeisA153330.conjecture3

/-- First-hit residue bound in an integer form. The witness is the number of odd steps. -/
def ResidueEstimate : Prop :=
  ∀ n s : ℕ, 0 < n → collatzSteps n = some s →
    ∃ d : ℕ, n * 6 ^ d ≤ 2 ^ s ∧ 3 * 2 ^ s < 4 * (n * 6 ^ d)

end GapReduction

/-!
## A proof of the third implication using only the individual residue estimate

The analytic input is Theorem 2.23 of Nikzad, Frinkle and Bagherzadeh.
It is an explicit hypothesis below. No bound for adjacent pairs is assumed.
-/

namespace GapReduction

open OeisA153330

private def canWrite (z : ℕ) : Prop := ∃ x y : ℕ, z = 5 * x + 8 * y

private lemma large {z : ℕ} (h : 28 ≤ z) : canWrite z := by
  induction z using Nat.strong_induction_on with
  | h z ih =>
    by_cases hz : z < 33
    · interval_cases z
      · exact ⟨4, 1, by decide⟩
      · exact ⟨1, 3, by decide⟩
      · exact ⟨6, 0, by decide⟩
      · exact ⟨3, 2, by decide⟩
      · exact ⟨0, 4, by decide⟩
    obtain ⟨x, y, he⟩ := ih (z - 5) (by omega) (by omega)
    exact ⟨x + 1, y, by omega⟩

private lemma first {n t : ℕ} (hn : n ≠ 0) (ht : (collatzStep^[t]) n = 1)
    (hi : ∀ i : Fin t, (collatzStep^[i.val]) n ≠ 1) : collatzSteps n = some t := by
  have h : IsLeast {k : ℕ | (collatzStep^[k]) n = 1} t := by
    refine ⟨ht, ?_⟩
    intro k hk
    exact le_of_not_gt (fun hlt => hi ⟨k, hlt⟩ hk)
  have he : ∃ k : ℕ, (collatzStep^[k]) n = 1 := ⟨t, ht⟩
  rw [collatzSteps, ite_eq_right hn, ite_eq_left he, h.csInf_eq]

private lemma small {n : ℕ} {v : ℤ} (hn : 0 < n) (hu : n < 8) (ha : a n = some v)
    (hv : v ≠ 1 ∧ v ≠ 3 ∧ v ≠ 6) : canWrite v.natAbs := by
  have h5 : collatzSteps 5 = some 5 := first (by decide) rfl (by decide +kernel)
  have h6 : collatzSteps 6 = some 8 := first (by decide) rfl (by decide +kernel)
  have h7 : collatzSteps 7 = some 16 := first (by decide) rfl (by decide +kernel)
  have h8 : collatzSteps 8 = some 3 := first (by decide) rfl (by decide +kernel)
  have a5 : a 5 = some 3 := by
    rw [a, ite_eq_right (by decide), show 5 + 1 = (6 : ℕ) by decide, h5, h6]
    rfl
  have a6 : a 6 = some 8 := by
    rw [a, ite_eq_right (by decide), show 6 + 1 = (7 : ℕ) by decide, h6, h7]
    rfl
  have a7 : a 7 = some (-13) := by
    rw [a, ite_eq_right (by decide), show 7 + 1 = (8 : ℕ) by decide, h7, h8]
    rfl
  interval_cases n
  · exact (hv.1 (Option.some.inj (ha.symm.trans a_1))).elim
  · exact (hv.2.2 (Option.some.inj (ha.symm.trans a_2))).elim
  · rw [Option.some.inj (ha.symm.trans a_3)]
    exact ⟨1, 0, by decide⟩
  · exact (hv.2.1 (Option.some.inj (ha.symm.trans a_4))).elim
  · exact (hv.2.1 (Option.some.inj (ha.symm.trans a5))).elim
  · rw [Option.some.inj (ha.symm.trans a6)]
    exact ⟨0, 1, by decide⟩
  · rw [Option.some.inj (ha.symm.trans a7)]
    exact ⟨1, 1, by decide⟩

private lemma cancel (a b u v : ℕ) (h : a * (2 ^ u * 6 ^ v) < b * (2 ^ u * 6 ^ v)) :
    a < b := by
  by_contra! hle
  exact h.not_ge (Nat.mul_le_mul_right _ hle)

set_option maxHeartbeats 3000000 in
set_option maxRecDepth 8192 in
private lemma band {i j k l : ℕ} (hs : i = 0 ∨ j = 0) (hd : k = 0 ∨ l = 0)
    (hi : i + j < 28) (he : j ≠ i + 1 ∧ j ≠ i + 3 ∧ j ≠ i + 6)
    (hl : 3 * (2^i * 6^l) < 4 * (2^j * 6^k))
    (hu : 2 * (2^j * 6^k) < 3 * (2^i * 6^l)) : canWrite (i+j) := by
  have hi' := Nat.pow_le_pow_right (by decide : 0 < 2) (show i ≤ 27 by omega)
  have hj' := Nat.pow_le_pow_right (by decide : 0 < 2) (show j ≤ 27 by omega)
  have hk : k ≤ 10 := by
    by_contra! h
    rw [show l = 0 by omega, pow_zero, mul_one] at hu
    have := (Nat.pow_le_pow_right (by decide : 0 < 6) h).trans
      (Nat.le_mul_of_pos_left (6^k) (show 0 < 2^j by positivity))
    omega
  have hl' : l ≤ 10 := by
    by_contra! h
    rw [show k = 0 by omega, pow_zero, mul_one] at hl
    have := (Nat.pow_le_pow_right (by decide : 0 < 6) h).trans
      (Nat.le_mul_of_pos_left (6^l) (show 0 < 2^i by positivity))
    omega
  have tab : ∀ x y : Fin 28, x.val = 0 ∨ y.val = 0 →
      y.val ≠ x.val + 1 ∧ y.val ≠ x.val + 3 ∧ y.val ≠ x.val + 6 →
      ∀ p q : Fin 11, p.val = 0 ∨ q.val = 0 →
      3 * (2^x.val * 6^q.val) < 4 * (2^y.val * 6^p.val) →
      2 * (2^y.val * 6^p.val) < 3 * (2^x.val * 6^q.val) →
      let z := x.val+y.val
      z = 5 * ((z - 8 * (2 * z % 5)) / 5) + 8 * (2 * z % 5) := by
    decide +kernel
  exact ⟨(i+j-8*(2*(i+j)%5))/5, 2*(i+j)%5, tab ⟨i, by omega⟩ ⟨j, by omega⟩ hs he ⟨k, by omega⟩ ⟨l, by omega⟩ hd hl hu⟩

private lemma product_form (a i l u v : ℕ) (hu : u ≤ i) (hv : v ≤ l) :
    a * (2^(i-u) * 6^(l-v)) * (2^u * 6^v) = a * (2^i * 6^l) := by
  calc
    _ = a * (2^(i-u+u) * 6^(l-v+v)) := by rw [pow_add, pow_add]; ring
    _ = _ := by rw [Nat.sub_add_cancel hu, Nat.sub_add_cancel hv]

set_option maxHeartbeats 1000000 in
/-- The individual first-hit estimate suffices for the third conjecture. -/
theorem of_residue (H : ResidueEstimate) : Target := by
  intro n v hn ha hv
  by_cases hn' : n < 8
  · exact small hn hn' ha hv
  rw [a, ite_eq_right hn.ne'] at ha
  cases h₁ : collatzSteps n with
  | none => cases h₂ : collatzSteps (n+1) <;> simp [h₁,h₂] at ha
  | some s =>
    cases h₂ : collatzSteps (n+1) with
    | none => simp [h₁,h₂] at ha
    | some t =>
      simp only [h₁, h₂, Option.some.injEq] at ha
      obtain ⟨d,hd,hd'⟩ := H n s hn h₁
      obtain ⟨e,he,he'⟩ := H (n+1) t (by omega) h₂
      have low : 3 * (2^s * 6^e) < 4 * (2^t * 6^d) := by
        have h₃ := Nat.mul_lt_mul_of_pos_right hd' (show 0 < 6^e by positivity)
        have h₄ := Nat.mul_le_mul_right (6^d) he
        have h₅ : 0 ≤ 6^d * 6^e := Nat.zero_le _
        nlinarith only [h₃, h₄, h₅]
      have high : 2 * (2^t * 6^d) < 3 * (2^s * 6^e) := by
        have h₃ := Nat.mul_lt_mul_of_pos_right he' (show 0 < 6^d by positivity)
        have h₄ := Nat.mul_le_mul_right (6^e) hd
        have h₅ := Nat.mul_le_mul_right (6^d * 6^e) (show 8 ≤ n by omega)
        nlinarith only [h₃, h₄, h₅]
      by_cases hbig : 28 ≤ v.natAbs
      · exact large hbig
      let u := min s t
      let w := min d e
      have hs := product_form 3 s e u w (min_le_left _ _) (min_le_right _ _)
      have ht := product_form 4 t d u w (min_le_right _ _) (min_le_left _ _)
      have ht' := product_form 2 t d u w (min_le_right _ _) (min_le_left _ _)
      rw [← hs, ← ht] at low
      rw [← ht', ← hs] at high
      have hsum : v.natAbs = s-u+(t-u) := by unfold u; omega
      rw [hsum]
      exact band (i := s-u) (j := t-u) (k := d-w) (l := e-w)
        (by unfold u; omega) (by unfold w; omega) (by omega) (by omega)
        (cancel _ _ u w low) (cancel _ _ u w high)

end GapReduction

#print axioms GapReduction.of_residue
