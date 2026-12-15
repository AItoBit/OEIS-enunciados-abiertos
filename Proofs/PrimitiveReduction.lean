import FormalConjectures.OEIS.«63880»

/-!
# Comparing the two conjectures about A063880

Minimizing over proper divisors is enough to pass from the uniqueness
claim to divisibility by 108. No decomposition theorem is required.
-/

namespace OeisA63880

/-- The second conjecture is exactly divisibility of every term by 108. -/
theorem uniqueness_iff_divisibility :
    (type_of% @OeisA63880.unique_primitive_108) ↔ ∀ n : ℕ, A n → 108 ∣ n := by
  constructor
  · intro hu n
    induction n using Nat.strong_induction_on with
    | h n ih =>
      intro hn
      by_cases h : IsPrimitiveTerm n
      · rw [hu h]
      have hd : ∃ d ∈ n.properDivisors, A d := by
        by_contra! hno
        apply h
        rw [IsPrimitiveTerm, Set.isPrimitive_iff]
        exact ⟨hn, fun d hd => hno d hd⟩
      obtain ⟨d,hd,ha⟩ := hd
      obtain ⟨hdiv,hlt⟩ := Nat.mem_properDivisors.mp hd
      exact dvd_trans (ih d hlt ha) hdiv
  · intro h n hn
    have hd := h n hn.mem
    have hpos := hn.mem.1
    have hle := Nat.le_of_dvd hpos hd
    by_contra hne
    exact hn.not_mem_of_dvd_of_lt hd (by omega) a_108

/-- Splitting off the remaining 2-adic restriction in the first conjecture. -/
theorem congruence_iff_uniqueness_and_exclusion :
    (type_of% @OeisA63880.mod_216_of_a) ↔
      (type_of% @OeisA63880.unique_primitive_108) ∧ (∀ n : ℕ, A n → ¬ 216 ∣ n) := by
  rw [uniqueness_iff_divisibility]
  constructor
  · intro h
    constructor
    · intro n hn
      have := h hn
      omega
    · intro n hn
      have := h hn
      omega
  · rintro ⟨hd,he⟩ n hn
    have := hd n hn
    have := he n hn
    omega

end OeisA63880

#print axioms OeisA63880.uniqueness_iff_divisibility
#print axioms OeisA63880.congruence_iff_uniqueness_and_exclusion
