import FormalConjectures.OEIS.«245211»

/-!
# Squarefree fixed points of the weighted proper divisor sum

For squarefree n, the sum over all divisors factors as a product of 2p+1.
At a fixed point with an even number of prime factors, reducing modulo 3
forces 3 to divide n. The divisor n/3 then bounds the number of factors.
-/

namespace OeisA245211

open Finset ArithmeticFunction

private def weighted : ArithmeticFunction ℕ :=
  ArithmeticFunction.id.pmul (sigma 0)

private theorem tau_prime {p : ℕ} (hp : p.Prime) : sigma 0 p = 2 := by
  simpa using (sigma_zero_apply_prime_pow (i := 1) hp)

private theorem weighted_prime {p : ℕ} (hp : p.Prime) :
    (zeta * weighted) p = 2 * p + 1 := by
  rw [zeta_mul_apply, hp.divisors, sum_insert (by simpa using hp.ne_one.symm), sum_singleton]
  simp only [weighted, pmul_apply, id_apply, sigma_one, tau_prime hp]
  ring

private theorem tau_squarefree {n : ℕ} (hn : Squarefree n) :
    n.divisors.card = 2 ^ n.primeFactors.card := by
  rw [← sigma_zero_apply, ← (isMultiplicative_sigma (k := 0)).prod_primeFactors hn]
  calc
    _ = ∏ _p ∈ n.primeFactors, (2 : ℕ) :=
      prod_congr rfl fun _ hp => tau_prime (Nat.prime_of_mem_primeFactors hp)
    _ = _ := by simp

/-- The weighted sum over proper divisors plus the missing term at n. -/
theorem squarefree_weighted_product {n : ℕ} (hn : Squarefree n) :
    (∏ p ∈ n.primeFactors, (2 * p + 1)) = n * 2 ^ n.primeFactors.card + a n := by
  have hw : IsMultiplicative weighted :=
    isMultiplicative_id.pmul isMultiplicative_sigma
  calc
    _ = ∏ p ∈ n.primeFactors, (zeta * weighted) p :=
      prod_congr rfl fun _ hp => (weighted_prime (Nat.prime_of_mem_primeFactors hp)).symm
    _ = (zeta * weighted) n := (isMultiplicative_zeta.mul hw).prod_primeFactors hn
    _ = ∑ d ∈ n.divisors, d * d.divisors.card := by
      simp only [zeta_mul_apply, weighted, pmul_apply, id_apply, sigma_zero_apply]
    _ = _ := by
      rw [← Nat.insert_self_properDivisors hn.ne_zero,
        sum_insert Nat.self_notMem_properDivisors, tau_squarefree hn]
      rfl

/-- Each prime dividing a squarefree fixed point is at least half the divisor count. -/
theorem tau_le_twice_prime_of_fixed {n p : ℕ} (hn : Squarefree n) (ha : a n = n)
    (hp : p.Prime) (hd : p ∣ n) : 2 ^ n.primeFactors.card ≤ 2 * p := by
  obtain ⟨m, rfl⟩ := hd
  have hm : 0 < m := Nat.pos_of_ne_zero (right_ne_zero_of_mul hn.ne_zero)
  have hmem : m ∈ (p * m).properDivisors :=
    Nat.mem_properDivisors.mpr ⟨dvd_mul_left _ _, by nlinarith [hp.one_lt]⟩
  have hle : m * m.divisors.card ≤ a (p * m) :=
    Finset.single_le_sum (f := fun d : ℕ => d * d.divisors.card) (fun _ _ => Nat.zero_le _) hmem
  rw [ha, mul_comm p m] at hle
  have hcard := Nat.le_of_mul_le_mul_left hle hm
  rw [← tau_squarefree hn, (Nat.coprime_of_squarefree_mul hn).card_divisors_mul,
    ← sigma_zero_apply p, tau_prime hp]
  exact Nat.mul_le_mul_left 2 hcard

/-- For an even number of prime factors a squarefree fixed point is divisible by 3. -/
theorem three_dvd_of_even_card_fixed {n : ℕ} (hn : Squarefree n) (ha : a n = n)
    (he : Even n.primeFactors.card) : 3 ∣ n := by
  by_contra h3
  have hne : (n : ZMod 3) ≠ 0 := by
    exact fun h => h3 ((ZMod.natCast_eq_zero_iff n 3).mp h)
  have hpow : (2 : ZMod 3) ^ n.primeFactors.card = 1 := by
    obtain ⟨r, hr⟩ := he
    rw [hr, ← two_mul, pow_mul, show (2 : ZMod 3) ^ 2 = 1 by decide, one_pow]
  have hprod : (∏ p ∈ n.primeFactors, (p : ZMod 3)) = n := by
    rw [← Nat.cast_prod, Nat.prod_primeFactors_of_squarefree hn]
  have hfull := congrArg (fun m : ℕ => (m : ZMod 3)) (squarefree_weighted_product hn)
  simp only [ha, Nat.cast_prod, Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat, Nat.cast_pow,
    Nat.cast_one, hpow, mul_one] at hfull
  have hsum : (n : ZMod 3) + n ≠ 0 := by
    rw [← two_mul]
    exact mul_ne_zero (by decide) hne
  have hleft : (∏ p ∈ n.primeFactors, (2 * (p : ZMod 3) + 1)) ≠ 0 := by
    rw [hfull]
    exact hsum
  have hright : (∏ p ∈ n.primeFactors, (p : ZMod 3)) ≠ 0 := by
    rw [hprod]
    exact hne
  have hmod : ∀ x : ZMod 3, x ≠ 0 → 2 * x + 1 ≠ 0 → 2 * x + 1 = x := by decide
  have hsame : (∏ p ∈ n.primeFactors, (2 * (p : ZMod 3) + 1)) =
      ∏ p ∈ n.primeFactors, (p : ZMod 3) :=
    prod_congr rfl fun p hp => hmod _ (prod_ne_zero_iff.mp hright p hp)
      (prod_ne_zero_iff.mp hleft p hp)
  rw [hsame, hprod] at hfull
  apply hne
  exact add_left_cancel (show (n : ZMod 3) + n = n + 0 by rw [add_zero]; exact hfull.symm)

/-- No squarefree number with an even number of at least four distinct prime factors
can be a fixed point, with no bound on the sizes of the primes. -/
theorem no_even_card_fixed {n : ℕ} (hn : Squarefree n) (he : Even n.primeFactors.card)
    (hk : 4 ≤ n.primeFactors.card) : a n ≠ n := by
  intro ha
  have h3 := three_dvd_of_even_card_fixed hn ha he
  have hle := tau_le_twice_prime_of_fixed hn ha Nat.prime_three h3
  have hge : 2 ^ 4 ≤ 2 ^ n.primeFactors.card := Nat.pow_le_pow_right (by decide) hk
  omega

end OeisA245211

#print axioms OeisA245211.squarefree_weighted_product
#print axioms OeisA245211.tau_le_twice_prime_of_fixed
#print axioms OeisA245211.three_dvd_of_even_card_fixed
#print axioms OeisA245211.no_even_card_fixed
