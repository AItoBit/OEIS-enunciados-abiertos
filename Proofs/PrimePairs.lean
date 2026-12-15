import FormalConjectures.OEIS.«237348»

/-!
# Necessary conditions for the two index-sum conjectures in A237348

The hypotheses below are parameters. No conjecture declaration is used as a proof.
The two primes in a pair need not be consecutive.
-/

namespace OeisA237348

/-- The decomposition in the original statement at offset 2d. -/
def HasShiftedSplit (d n : ℕ) : Prop :=
  ∃ k m : ℕ, 0 < k ∧ 0 < m ∧ n = k + m ∧
    (Nat.nth Nat.Prime (k - 1) + 2 * d).Prime ∧
    (Nat.nth Nat.Prime (Nat.nth Nat.Prime (m - 1) - 1) + 2 * d).Prime

/-- One-based indices i through the X-th prime for which p_i + 2d is prime. -/
noncomputable def pairIndices (d X : ℕ) : Finset ℕ :=
  (Finset.Icc 1 (Nat.nth Nat.Prime (X - 1))).filter fun i =>
    (Nat.nth Nat.Prime (i - 1) + 2 * d).Prime

/-- Recover k + m from the pair of indices (k, p_m). -/
private def recoverSplitSum (z : ℕ × ℕ) : ℕ := z.1 + Nat.primeCounting' z.2 + 1

/-- Every solution in (N,X] is the image of a pair of qualifying prime indices.
This finite version needs only the indicated interval of the hypothesis. -/
theorem shifted_prime_pair_lower_bound (d N X : ℕ)
    (h : ∀ n : ℕ, N < n → n ≤ X → HasShiftedSplit d n) :
    X - N ≤ (pairIndices d X).card ^ 2 := by
  let A := pairIndices d X
  have sub : Finset.Ioc N X ⊆ (A ×ˢ A).image recoverSplitSum := by
    intro n hn
    obtain ⟨hl, hu⟩ := Finset.mem_Ioc.mp hn
    obtain ⟨k, m, hk, hm, he, hp, hq⟩ := h n hl hu
    have hkX : k ≤ Nat.nth Nat.Prime (X - 1) := by
      have := Nat.add_two_le_nth_prime (X - 1)
      omega
    have hmX : Nat.nth Nat.Prime (m - 1) ≤ Nat.nth Nat.Prime (X - 1) :=
      (Nat.nth_strictMono Nat.infinite_setOfPred_prime).monotone (by omega)
    have hmp : 1 ≤ Nat.nth Nat.Prime (m - 1) :=
      (Nat.prime_nth_prime (m - 1)).pos
    refine Finset.mem_image.mpr ⟨(k, Nat.nth Nat.Prime (m - 1)), ?_, ?_⟩
    · exact Finset.mem_product.mpr
        ⟨Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨hk, hkX⟩, hp⟩,
         Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨hmp, hmX⟩, hq⟩⟩
    · simp only [recoverSplitSum, Nat.primeCounting'_nth_eq]
      omega
  have hc := (Finset.card_le_card sub).trans Finset.card_image_le
  simpa only [Nat.card_Ioc, Finset.card_product, pow_two, A] using hc

/-- Either sufficiently large index in one split already gives a large prime pair. -/
theorem large_pair_of_shifted_split {d n B : ℕ} (h : HasShiftedSplit d n) (hn : 2 * B < n) :
    ∃ p : ℕ, B < p ∧ p.Prime ∧ (p + 2 * d).Prime := by
  obtain ⟨k, m, hk, hm, he, hp, hq⟩ := h
  by_cases hB : B < k
  · refine ⟨_, ?_, Nat.prime_nth_prime (k - 1), hp⟩
    have := Nat.add_two_le_nth_prime (k - 1)
    omega
  · refine ⟨_, ?_, Nat.prime_nth_prime (Nat.nth Nat.Prime (m - 1) - 1), hq⟩
    have h₁ := Nat.add_two_le_nth_prime (m - 1)
    have h₂ := Nat.add_two_le_nth_prime (Nat.nth Nat.Prime (m - 1) - 1)
    omega

/-- The d = 1 case of either conjecture implies arbitrarily large twin primes. -/
theorem twin_primes_of_eventual_shifted_split
    (h : ∃ N : ℕ, 0 < N ∧ ∀ n : ℕ, N < n → HasShiftedSplit 1 n) (B : ℕ) :
    ∃ p : ℕ, B < p ∧ p.Prime ∧ (p + 2).Prime := by
  obtain ⟨N, _, hN⟩ := h
  exact large_pair_of_shifted_split (hN (N + 2 * B + 1) (by omega)) (B := B) (by omega)

end OeisA237348

#print axioms OeisA237348.shifted_prime_pair_lower_bound
#print axioms OeisA237348.large_pair_of_shifted_split
#print axioms OeisA237348.twin_primes_of_eventual_shifted_split
