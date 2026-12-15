import FormalConjectures.OEIS.«245212»

/-!
# A245212 on all prime powers

The change in the difference between the two sides at consecutive
exponents is exactly p^k (k+1) (p-2).
-/

namespace OeisA245212

open Finset ArithmeticFunction
open scoped ArithmeticFunction.sigma

/-- The gap between the two sides on prime powers, as an integer. -/
def gap (p k : ℕ) : ℤ := a (p^k) - (σ 1 (p^k) : ℤ)

private lemma gap_zero (p : ℕ) : gap p 0 = 0 := by
  simp [gap, a_1]

private lemma formula {p : ℕ} (hp : p.Prime) (k : ℕ) :
    gap p k = (p : ℤ)^k * (k+1 : ℤ) - (∑ i ∈ range k, (p : ℤ)^i * (i+1 : ℤ))
      - ∑ i ∈ range (k+1), (p : ℤ)^i := by
  rw [gap, a, Nat.properDivisors_prime_pow hp, Finset.sum_map, sigma_one_apply_prime_pow hp]
  simp only [Function.Embedding.coeFn_mk, ← sigma_zero_apply, sigma_zero_apply_prime_pow hp, Nat.cast_add, Nat.cast_one,
    Nat.cast_pow, Nat.cast_sum]

/-- The increment is nonnegative, and is positive away from the prime 2. -/
theorem gap_succ {p : ℕ} (hp : p.Prime) (k : ℕ) :
    gap p (k+1) = gap p k + (p : ℤ)^k * (k+1 : ℤ) * (p-2 : ℤ) := by
  rw [formula hp, formula hp, sum_range_succ (fun i => (p : ℤ)^i * (i+1 : ℤ)) k,
    sum_range_succ (fun i => (p : ℤ)^i) (k+1), Nat.cast_add, Nat.cast_one, pow_succ]
  ring

/-- The construction direction, including 1. -/
theorem at_power_of_two (k : ℕ) : a (2^k) = (σ 1 (2^k) : ℤ) := by
  apply sub_eq_zero.mp
  change gap 2 k = 0
  induction k with
  | zero => exact gap_zero 2
  | succ k ih => rw [gap_succ Nat.prime_two, ih]; norm_num

/-- The converse holds for every positive exponent, with no bound on the prime. -/
theorem prime_power_iff {p k : ℕ} (hp : p.Prime) (hk : 0 < k) :
    a (p^k) = (σ 1 (p^k) : ℤ) ↔ p = 2 := by
  refine ⟨fun h => ?_, fun h => h.symm ▸ at_power_of_two k⟩
  by_contra hne
  have hp2 := hp.two_le
  have hpos : (0 : ℤ) < p - 2 := by omega
  have hge (j : ℕ) : 0 ≤ gap p j := by
    induction j with
    | zero => rw [gap_zero]
    | succ j ih =>
      rw [gap_succ hp]
      exact add_nonneg ih (by positivity)
  obtain ⟨i, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hk.ne'
  have hg : gap p (i+1) = 0 := sub_eq_zero.mpr h
  rw [gap_succ hp] at hg
  have hgt : (0 : ℤ) < (p : ℤ)^i * (i+1 : ℤ) * (p-2 : ℤ) := by
    have := hp.pos
    positivity
  exact (add_pos_of_nonneg_of_pos (hge i) hgt).ne' hg

end OeisA245212

#print axioms OeisA245212.gap_succ
#print axioms OeisA245212.at_power_of_two
#print axioms OeisA245212.prime_power_iff
