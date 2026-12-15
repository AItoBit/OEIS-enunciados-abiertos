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

open scoped ArithmeticFunction.sigma

private lemma unitary_of_product {x y m : ℕ} (hm : 0 < m)
    (h : x*y = m) (hc : Nat.Coprime x y) : x ∈ unitaryDivisors m := by
  have hx : 0 < x := Nat.pos_of_mul_pos_right (show 0 < x*y by omega)
  refine Finset.mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨⟨y,h.symm⟩,hm.ne'⟩, ?_⟩
  rw [← h, Nat.mul_div_cancel_left _ hx]
  exact hc

private lemma cover {p k m d e : ℕ} (hp : p.Prime) (hm : 0 < m)
    (hc : Nat.Coprime d e) (h : d*e = p^k*m) :
    d ∈ unitaryDivisors m ∪ (unitaryDivisors m).image (fun x => p^k*x) := by
  have hd : p^k ∣ d*e := by rw [h]; exact dvd_mul_right _ _
  have split : p^k ∣ d ∨ p^k ∣ e := by
    by_cases hpd : p ∣ d
    · exact Or.inl (((hc.coprime_dvd_left hpd).pow_left k).dvd_mul_right.mp hd)
    · exact Or.inr (((hp.coprime_iff_not_dvd.mpr hpd).pow_left k).dvd_mul_left.mp hd)
  apply Finset.mem_union.mpr
  rcases split with ⟨x, hx⟩ | ⟨y, hy⟩
  · rw [hx, mul_assoc] at h
    rw [hx] at hc
    exact Or.inr (Finset.mem_image.mpr ⟨x, unitary_of_product hm
      (Nat.eq_of_mul_eq_mul_left (pow_pos hp.pos k) h) (hc.coprime_dvd_left (dvd_mul_left x (p^k))), hx.symm⟩)
  · rw [hy, mul_left_comm] at h
    rw [hy] at hc
    exact Or.inl (unitary_of_product hm
      (Nat.eq_of_mul_eq_mul_left (pow_pos hp.pos k) h) (hc.coprime_dvd_right (dvd_mul_left y (p^k))))

private lemma usigma_bound {p k m : ℕ} (hp : p.Prime) (hk : 0 < k)
    (hm : 0 < m) (hc : ¬ p ∣ m) :
    usigma (p^k*m) ≤ (p^k+1) * usigma m := by
  let S := (unitaryDivisors m).image (fun x => p^k*x)
  have hdis : Disjoint (unitaryDivisors m) S := by
    apply Finset.disjoint_left.mpr
    intro d hd hs
    obtain ⟨x,_,rfl⟩ := Finset.mem_image.mp hs
    have hdiv := (Nat.mem_divisors.mp (Finset.mem_filter.mp hd).1).1
    exact hc ((dvd_mul_of_dvd_left (dvd_pow_self p hk.ne') x).trans hdiv)
  have hs : unitaryDivisors (p^k*m) ⊆ unitaryDivisors m ∪ S := by
    intro d hd
    obtain ⟨h₁,h₂⟩ := Finset.mem_filter.mp hd
    exact cover hp hm h₂ (Nat.mul_div_cancel' (Nat.mem_divisors.mp h₁).1)
  unfold usigma
  calc
    _ ≤ ∑ d ∈ unitaryDivisors m ∪ S, d :=
      Finset.sum_le_sum_of_subset_of_nonneg hs (fun _ _ _ => Nat.zero_le _)
    _ = _ := by
      rw [Finset.sum_union hdis]
      unfold S
      rw [Finset.sum_image (fun _ _ _ _ h => Nat.eq_of_mul_eq_mul_left (pow_pos hp.pos k) h),
        ← Finset.mul_sum, add_mul, one_mul, add_comm]

private lemma factors_ge_three {p k m : ℕ} (hp : p.Prime) (h : ¬ p ∣ m)
    (hd : p^3 ∣ p^k*m) : 3 ≤ k := by
  have hdiv : p^3 ∣ p^k :=
    ((hp.coprime_iff_not_dvd.mpr h).pow_left 3).dvd_mul_right.mp hd
  exact (Nat.pow_le_pow_iff_right hp.one_lt).mp (Nat.le_of_dvd (pow_pos hp.pos k) hdiv)

set_option maxHeartbeats 1200000 in
/-- Any multiple of 216 has too many ordinary divisors by weight. -/
theorem excludes_216 {n : ℕ} (h : A n) : ¬ 216 ∣ n := by
  intro hd
  obtain ⟨a,u,hu,rfl⟩ := Nat.exists_eq_pow_mul_and_not_dvd h.1.ne' 2 (by decide)
  have ha := factors_ge_three Nat.prime_two hu
    (dvd_trans (by decide : 2^3 ∣ 216) hd)
  have h3 := dvd_trans (by decide : 3^3 ∣ 216) hd
  have hu' := Nat.pos_of_mul_pos_left h.1
  have h3u : 3^3 ∣ u :=
    (Nat.coprime_pow_primes 3 a Nat.prime_three Nat.prime_two (by decide)).dvd_mul_left.mp h3
  obtain ⟨b,m,hm,rfl⟩ := Nat.exists_eq_pow_mul_and_not_dvd hu'.ne' 3 (by decide)
  have hb := factors_ge_three Nat.prime_three hm h3u
  have hm' := Nat.pos_of_mul_pos_left hu'
  have hu₂ := usigma_bound Nat.prime_two (show 0 < a by omega) hu' hu
  have hu₃ := usigma_bound Nat.prime_three (show 0 < b by omega) hm' hm
  have hle : usigma m ≤ σ 1 m := by
    rw [usigma, ArithmeticFunction.sigma_one_apply]
    exact Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _) (fun _ _ _ => Nat.zero_le _)
  have bound : 2 * ((2^a+1)*(3^b+1)) < σ 1 (2^a) * σ 1 (3^b) := by
    have h₂ : σ 1 (2^a) = 2 * (∑ i ∈ Finset.range a, 2^i) + 1 := by
      rw [ArithmeticFunction.sigma_one_apply_prime_pow Nat.prime_two, geom_sum_succ]
    have h₂' : σ 1 (2^a) = 2^a + ∑ i ∈ Finset.range a, 2^i := by
      rw [ArithmeticFunction.sigma_one_apply_prime_pow Nat.prime_two, geom_sum_succ']
    have h₃ : σ 1 (3^b) = 3 * (∑ i ∈ Finset.range b, 3^i) + 1 := by
      rw [ArithmeticFunction.sigma_one_apply_prime_pow Nat.prime_three, geom_sum_succ]
    have h₃' : σ 1 (3^b) = 3^b + ∑ i ∈ Finset.range b, 3^i := by
      rw [ArithmeticFunction.sigma_one_apply_prime_pow Nat.prime_three, geom_sum_succ']
    have hlo := Nat.pow_le_pow_right (by decide : 0 < 2) ha
    have hhi := Nat.pow_le_pow_right (by decide : 0 < 3) hb
    have hx : 8*(2^a+1) < 5*σ 1 (2^a) := by omega
    have hy : 5*(3^b+1) < 4*σ 1 (3^b) := by omega
    have := Nat.mul_lt_mul_of_lt_of_lt hx hy
    nlinarith only [this]
  have hs := h.2
  rw [ArithmeticFunction.isMultiplicative_sigma.map_mul_of_coprime
       ((Nat.prime_two.coprime_iff_not_dvd.mpr hu).pow_left a),
      ArithmeticFunction.isMultiplicative_sigma.map_mul_of_coprime
       ((Nat.prime_three.coprime_iff_not_dvd.mpr hm).pow_left b)] at hs
  have hfinal := Nat.mul_lt_mul_of_pos_right bound (ArithmeticFunction.sigma_pos 1 m hm'.ne')
  have hlow := hu₂.trans (Nat.mul_le_mul_left _
    (hu₃.trans (Nat.mul_le_mul_left _ hle)))
  nlinarith only [hfinal, hs, hlow]

/-- The two original universal statements are equivalent. -/
theorem original_statements_iff :
    (type_of% @OeisA63880.mod_216_of_a) ↔ (type_of% @OeisA63880.unique_primitive_108) := by
  rw [congruence_iff_uniqueness_and_exclusion]
  exact and_iff_left (fun _ h => excludes_216 h)

end OeisA63880

#print axioms OeisA63880.uniqueness_iff_divisibility
#print axioms OeisA63880.congruence_iff_uniqueness_and_exclusion
#print axioms OeisA63880.excludes_216
#print axioms OeisA63880.original_statements_iff
