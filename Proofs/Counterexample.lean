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
    483737437228473869293932605924121675680798722795981478572238364556196854363227324612482131854681157090093889626505683324482606194161077555227687709217837470049670938894426927060599060885730109977815250755852054002974231714582359321707597249479775880397193835547819096642169264550332794608245760895420200938220199555
  have cert : ∀ i : Fin 50, ∀ j : Fin 46, 1 ≤ i.val → 1 ≤ j.val →
      let r := 667623212539751 - (2 ^ i.val + 11 * 2 ^ j.val)
      r % 6 = 1 → 1 < Nat.gcd r D ∧ Nat.gcd r D < r := by
    unfold D
    decide +kernel
  intro h
  have hz : a 333811606269876 = 0 := by
    unfold a
    rw [if_neg (by decide)]
    apply Finset.sum_eq_zero
    intro x hx
    apply Finset.sum_eq_zero
    intro y hy
    apply if_neg
    rintro ⟨hlt, hp, hr⟩
    change 2 ^ x + 11 * 2 ^ y < 667623212539751 at hlt
    have hx' : x < 50 := by
      by_contra! hge
      have := Nat.pow_le_pow_right (by decide : 0 < 2) hge
      omega
    have hy' : y < 46 := by
      by_contra! hge
      have := Nat.pow_le_pow_right (by decide : 0 < 2) hge
      omega
    obtain ⟨h₁, h₂⟩ := cert ⟨x, hx'⟩ ⟨y, hy'⟩ (Finset.mem_Icc.mp hx).1
      (Finset.mem_Icc.mp hy).1 hr
    exact (hp.eq_one_or_self_of_dvd _ (Nat.gcd_dvd_left _ D)).elim h₁.ne' h₂.ne
  have := (h 333811606269876 (by decide)).mp hz
  omega

end OeisA157237

#print axioms OeisA157237.not_conjecture
