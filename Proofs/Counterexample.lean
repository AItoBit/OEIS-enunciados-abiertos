import FormalConjectures.OEIS.«157237»

/-!
# A157237

The counterexample was found by TheWaler with AI assistance.
https://lefttosolve.com/p/OeisA157237.conjecture

The certificate below uses one GCD per admissible exponent pair.
-/

namespace OeisA157237

set_option maxHeartbeats 2000000 in
/-- The exception list misses an index with no representations. -/
theorem not_conjecture : ¬ ∀ n : ℕ, 0 < n →
    (a n = 0 ↔ n ≤ 15 ∨ n = 18 ∨ n = 21 ∨ n = 24 ∨ n = 51 ∨ n = 84 ∨ n = 1011 ∨ n = 59586) := by
  -- A product of small factors of the candidate differences.
  let D : ℕ :=
    5 * 7 * 11 * 13 * 17 * 19 * 23 * 29 * 31 * 37 *
    41 * 43 * 47 * 53 * 59 * 61 * 67 * 71 * 73 * 79 *
    83 * 89 * 97 * 101 * 103 * 107 * 109 * 127 * 137 * 139 *
    149 * 151 * 157 * 163 * 167 * 173 * 179 * 191 * 193 * 229 *
    281 * 311 * 353 * 383 * 397 * 419 * 461 * 463 * 467 * 541 *
    547 * 599 * 727 * 787 * 887 * 967 * 1061 * 1291 * 1481 * 1487 *
    1583 * 1597 * 2153 * 2161 * 2393 * 2657 * 3119 * 3253 * 3469 * 4519 *
    4657 * 5209 * 5227 * 5233 * 5717 * 6079 * 6871 * 8093 * 8539 * 24203 *
    25931 * 30493 * 41539 * 53593 * 101173 * 111497 * 124717 * 421699 * 991579 * 1846153 *
    2952689 * 4452533 * 6511469 * 8253541 * 8641541 * 15130439 * 15134681 * 17732999 * 22220267
  have cert : ∀ i : Fin 50, ∀ j : Fin 46, 1 ≤ i.val → 1 ≤ j.val →
      let r := 667623212539751 - (2 ^ i.val + 11 * 2 ^ j.val)
      r % 6 = 1 → 1 < Nat.gcd r D ∧ Nat.gcd r D < r := by
    dsimp only [D]
    decide +kernel
  intro h
  have hz : a 333811606269876 = 0 := by
    unfold a
    rw [ite_eq_right (by decide)]
    apply Finset.sum_eq_zero
    intro x hx
    apply Finset.sum_eq_zero
    intro y hy
    apply ite_eq_right
    rintro ⟨hlt, hp, hr⟩
    change 2 ^ x + 11 * 2 ^ y < 667623212539751 at hlt
    have hx' : x < 50 := by
      by_contra! hge
      have := Nat.pow_le_pow_right (by decide : 0 < 2) hge
      omega
    have hy' : y < 46 := by
      by_contra! hge
      have := Nat.pow_le_pow_right (by decide : 0 < 2) hge
      exact (not_le_of_gt hlt) (le_trans (by decide : 667623212539751 ≤ 11 * 2 ^ 46)
        (le_trans (Nat.mul_le_mul_left 11 this) (Nat.le_add_left _ _)))
    obtain ⟨h₁, h₂⟩ := cert ⟨x, hx'⟩ ⟨y, hy'⟩ (Finset.mem_Icc.mp hx).1
      (Finset.mem_Icc.mp hy).1 hr
    exact (hp.eq_one_or_self_of_dvd _ (Nat.gcd_dvd_left _ D)).elim h₁.ne' h₂.ne
  have := (h 333811606269876 (by decide)).mp hz
  omega

end OeisA157237

#print axioms OeisA157237.not_conjecture
