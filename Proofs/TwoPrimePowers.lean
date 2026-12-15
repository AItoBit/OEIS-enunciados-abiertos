import FormalConjectures.OEIS.«63880»

/-!
# A063880 for products of two prime powers

The first step identifies all four unitary divisors. Geometric sums rule
out two odd primes, and reduction modulo the odd prime forces it to be 3.
No assumption on primitive solutions is used.
-/

namespace OeisA63880

open scoped ArithmeticFunction.sigma

private lemma split_power {p d e k : ℕ} (hp : p.Prime) (hc : d.Coprime e)
    (h : p ^ k ∣ d * e) : p ^ k ∣ d ∨ p ^ k ∣ e := by
  by_cases hd : p ∣ d
  · have hm : p.Coprime e := hc.coprime_dvd_left hd
    exact Or.inl ((hm.pow_left k).dvd_mul_right.mp h)
  · have hm : p.Coprime d := hp.coprime_iff_not_dvd.mpr hd
    exact Or.inr ((hm.pow_left k).dvd_mul_left.mp h)

private lemma factor_eq {d e u v : ℕ} (hd : 0 < d) (hv : 0 < v)
    (hu : u ∣ d) (he : v ∣ e) (h : d * e = u * v) : d = u := by
  have he' : 0 < e := Nat.pos_of_mul_pos_left
    (show 0 < d * e by rw [h]; exact Nat.mul_pos (Nat.pos_of_dvd_of_pos hu hd) hv)
  apply le_antisymm _ (Nat.le_of_dvd hd hu)
  apply Nat.le_of_mul_le_mul_right _ hv
  exact (Nat.mul_le_mul_left d (Nat.le_of_dvd he' he)).trans h.le

private lemma unitary_pair {p q a b : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hpq : p < q) :
    unitaryDivisors (p ^ a * q ^ b) = {1, p ^ a, q ^ b, p ^ a * q ^ b} := by
  have hu := pow_pos hp.pos a
  have hv := pow_pos hq.pos b
  have hc := Nat.coprime_pow_primes a b hp hq hpq.ne
  have hn := Nat.mul_pos hu hv
  ext d
  simp only [unitaryDivisors, Finset.mem_filter, Nat.mem_divisors, Finset.mem_insert,
    Finset.mem_singleton]
  constructor
  · rintro ⟨⟨hd, _⟩, hcop⟩
    let e := p ^ a * q ^ b / d
    have h : d * e = p ^ a * q ^ b := Nat.mul_div_cancel' hd
    have hdpos : 0 < d := Nat.pos_of_dvd_of_pos hd hn
    have hp' : p ^ a ∣ d * e := by rw [h]; exact dvd_mul_right _ _
    have hq' : q ^ b ∣ d * e := by rw [h]; exact dvd_mul_left _ _
    rcases split_power hp hcop hp' with hpd | hpe <;>
      rcases split_power hq hcop hq' with hqd | hqe
    · exact Or.inr (Or.inr (Or.inr (Nat.dvd_antisymm hd (hc.mul_dvd_of_dvd_of_dvd hpd hqd))))
    · exact Or.inr (Or.inl (factor_eq hdpos hv hpd hqe h))
    · exact Or.inr (Or.inr (Or.inl (factor_eq hdpos hu hqd hpe (h.trans (mul_comm _ _)))))
    · exact Or.inl (factor_eq hdpos hn (one_dvd d) (hc.mul_dvd_of_dvd_of_dvd hpe hqe)
        (h.trans (one_mul _).symm))
  · rintro (rfl | rfl | rfl | rfl)
    · exact ⟨⟨one_dvd _, hn.ne'⟩, by simp⟩
    · refine ⟨⟨dvd_mul_right _ _, hn.ne'⟩, ?_⟩
      rw [Nat.mul_div_cancel_left _ hu]
      exact hc
    · refine ⟨⟨dvd_mul_left _ _, hn.ne'⟩, ?_⟩
      rw [Nat.mul_div_cancel _ hv]
      exact hc.symm
    · exact ⟨⟨dvd_rfl, hn.ne'⟩, by simp [Nat.div_self hn]⟩

private lemma usigma_pair {p q a b : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hpq : p < q) (ha : 2 ≤ a) (hb : 2 ≤ b) :
    usigma (p ^ a * q ^ b) = (p ^ a + 1) * (q ^ b + 1) := by
  have hu : 1 < p ^ a := one_lt_pow₀ hp.one_lt (by omega)
  have hv : 1 < q ^ b := one_lt_pow₀ hq.one_lt (by omega)
  have huv : p ^ a ≠ q ^ b := by
    intro he
    have hc := Nat.coprime_pow_primes a b hp hq hpq.ne
    rw [he, Nat.coprime_self] at hc
    omega
  have h₁ : p ^ a < p ^ a * q ^ b := by nlinarith
  have h₂ : q ^ b < p ^ a * q ^ b := by nlinarith
  have hx : 1 ∉ ({p ^ a, q ^ b, p ^ a * q ^ b} : Finset ℕ) := by
    simp only [Finset.mem_insert, Finset.mem_singleton]
    omega
  have hy : p ^ a ∉ ({q ^ b, p ^ a * q ^ b} : Finset ℕ) := by
    simp only [Finset.mem_insert, Finset.mem_singleton]
    omega
  have hz : q ^ b ∉ ({p ^ a * q ^ b} : Finset ℕ) := by
    simp only [Finset.mem_singleton]
    omega
  unfold usigma
  rw [unitary_pair hp hq hpq, Finset.sum_insert hx, Finset.sum_insert hy,
    Finset.sum_insert hz, Finset.sum_singleton]
  ring

private lemma sigma_pair {p a : ℕ} (hp : p.Prime) :
    ∃ t : ℕ, σ 1 (p ^ a) = p * t + 1 ∧ σ 1 (p ^ a) = p ^ a + t := by
  refine ⟨∑ i ∈ Finset.range a, p ^ i, ?_, ?_⟩
  · rw [ArithmeticFunction.sigma_one_apply_prime_pow hp, geom_sum_succ]
  · rw [ArithmeticFunction.sigma_one_apply_prime_pow hp, geom_sum_succ']

/-- The only term with exactly two prime factors, both occurring at least twice, is 108. -/
theorem eq_108_of_two_prime_powers {p q a b : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hpq : p < q) (ha : 2 ≤ a) (hb : 2 ≤ b) (h : A (p ^ a * q ^ b)) :
    p ^ a * q ^ b = 108 := by
  have he := h.2
  rw [ArithmeticFunction.isMultiplicative_sigma.map_mul_of_coprime
    (Nat.coprime_pow_primes a b hp hq hpq.ne), usigma_pair hp hq hpq ha hb] at he
  obtain ⟨u, hu, hu'⟩ := sigma_pair (a := a) hp
  obtain ⟨v, hv, hv'⟩ := sigma_pair (a := b) hq
  have hp2 : p = 2 := by
    by_contra hne
    have hp3 : 3 ≤ p := by have := hp.two_le; omega
    have hq4 : 4 ≤ q := by omega
    have h₁ : 2 * σ 1 (p ^ a) < 3 * (p ^ a + 1) := by
      have := Nat.mul_le_mul_right u hp3
      omega
    have h₂ : 3 * σ 1 (q ^ b) < 4 * (q ^ b + 1) := by
      have := Nat.mul_le_mul_right v hq4
      omega
    have hlt := Nat.mul_lt_mul_of_lt_of_lt h₁ h₂
    nlinarith only [hlt, he]
  subst p
  have hs : σ 1 (2 ^ a) + 1 = 2 * 2 ^ a := by omega
  have hq3 : q = 3 := by
    obtain ⟨z, hz⟩ : q ∣ q ^ b := dvd_pow_self q (by omega)
    rw [hv, hz] at he
    have eq : q * (σ 1 (2 ^ a) * v) = q * (2 * (2 ^ a + 1) * z) + 3 := by
      nlinarith only [hs, he]
    have hd : q ∣ 3 := by
      apply (Nat.dvd_add_right (dvd_mul_right q (2 * (2 ^ a + 1) * z))).mp
      rw [← eq]
      exact dvd_mul_right _ _
    exact (Nat.prime_dvd_prime_iff_eq hq Nat.prime_three).mp hd
  subst q
  have ht : 2 * σ 1 (3 ^ b) + 1 = 3 * 3 ^ b := by omega
  have eq : 2 * 2 ^ a * 3 ^ b = 6 * 2 ^ a + 7 * 3 ^ b + 3 := by
    nlinarith only [he, hs, ht, congrArg (fun x ↦ x * (2 * σ 1 (3 ^ b) + 1)) hs,
      congrArg (fun x ↦ 2 * 2 ^ a * x) ht]
  have h9 : 9 ≤ 3 ^ b := Nat.pow_le_pow_right (by decide : 0 < 3) hb
  have ha2 : a = 2 := by
    by_contra hne
    have h8 : 8 ≤ 2 ^ a := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : 3 ≤ a)
    nlinarith only [eq, h8, h9]
  subst a
  norm_num at eq ⊢
  omega

end OeisA63880

#print axioms OeisA63880.eq_108_of_two_prime_powers
