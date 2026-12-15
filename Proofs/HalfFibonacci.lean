import FormalConjectures.OEIS.«120424»

/-!
# Unit differences and powers of two in A120424

For the specific initial data (1, 3), the second conjecture is equivalent
to the occurrence of powers of two at infinitely many indices.
A power 2^(k+1) with k positive forces a unit gap exactly k+2 steps later.
The proof uses the absolute difference of successive halved terms.
-/

namespace OeisA120424

private def g (n : ℕ) : ℕ := f (a n)

private def gap (n : ℕ) : ℕ :=
  (g (n + 1) - g n) + (g n - g (n + 1))

private def isPowTwo (x : ℕ) : Prop := ∃ k : ℕ, x = 2 ^ k

private lemma g_step (n : ℕ) : g (n + 2) = f (g (n + 1) + g n) := rfl

private lemma g_lower (n : ℕ) : 2 ≤ g (n + 1) ∧ 2 ≤ g (n + 2) := by
  induction n with
  | zero => decide
  | succ n ih =>
    refine ⟨ih.2, ?_⟩
    rw [g_step (n + 1)]
    change 2 ≤ f (g (n + 2) + g (n + 1))
    unfold f
    split <;> omega

private lemma g_pair (n : ℕ) : g n % 2 = 1 ∨ g (n + 1) % 2 = 1 := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [g_step n]
    unfold f
    split <;> omega

private lemma gap_step (n : ℕ) :
    (gap n % 2 = 0 → gap n = 2 * gap (n + 1)) ∧
    (gap n % 2 = 1 → gap (n + 1) = g n) := by
  unfold gap
  rw [g_step n]
  unfold f
  split <;> omega

private lemma unit_iff {n : ℕ} (hn : 2 ≤ n) :
    (a (n + 2) = a (n + 1) + 1 ∨ a (n + 1) = a (n + 2) + 1) ↔ gap n = 1 := by
  obtain ⟨j, hj⟩ : ∃ j : ℕ, n = j + 2 := ⟨n - 2, by omega⟩
  subst n
  have hb := g_lower j
  have h₁ : a (j + 3) = g (j + 2) + g (j + 1) := rfl
  have h₂ : a (j + 4) = g (j + 3) + g (j + 2) := rfl
  have h₃ : g (j + 3) = f (a (j + 3)) := rfl
  unfold gap
  change (a (j + 4) = a (j + 3) + 1 ∨ a (j + 3) = a (j + 4) + 1) ↔
    (g (j + 3) - g (j + 2)) + (g (j + 2) - g (j + 3)) = 1
  unfold f at h₃
  split at h₃ <;> omega

private lemma halve_to_one (k n : ℕ) (h : gap n = 2 ^ k) : gap (n + k) = 1 := by
  induction k generalizing n with
  | zero => simpa using h
  | succ k ih =>
    rw [pow_succ] at h
    have hd := (gap_step n).1 (by omega)
    rw [show n + k.succ = n + 1 + k by omega]
    exact ih (n + 1) (by omega)

/-- A term equal to 2^(k+1) for k positive forces a unit difference at n+k+2. -/
theorem power_forces_unit (n k : ℕ) (hk : 0 < k) (h : a n = 2 ^ (k + 1)) :
    a (n + k + 3) = a (n + k + 2) + 1 ∨ a (n + k + 2) = a (n + k + 3) + 1 := by
  have hg : g n = 2 ^ k := by
    unfold g f
    rw [h, pow_succ]
    split <;> omega
  have he : g n % 2 = 0 := by
    cases k with
    | zero => omega
    | succ k => rw [hg, pow_succ]; omega
  have ho : gap n % 2 = 1 := by
    have hpair := g_pair n
    unfold gap
    omega
  have hgap : gap (n + 1) = 2 ^ k := ((gap_step n).2 ho).trans hg
  have hd := halve_to_one k (n + 1) hgap
  rw [show n + 1 + k = n + k + 1 by omega] at hd
  exact (unit_iff (n := n + k + 1) (by omega)).mpr hd

private lemma pow_of_g (n : ℕ) (h : isPowTwo (g n)) : isPowTwo (a n) := by
  unfold g f at h
  split at h
  · obtain ⟨k, hk⟩ := h
    refine ⟨k + 1, ?_⟩
    rw [pow_succ]
    omega
  · exact h

private lemma no_pow_next (n : ℕ) (hd : ¬ isPowTwo (gap n))
    (ha : ¬ isPowTwo (a n)) : ¬ isPowTwo (gap (n + 1)) := by
  by_cases h : gap n % 2 = 0
  · rintro ⟨k, hk⟩
    apply hd
    refine ⟨k + 1, ?_⟩
    rw [pow_succ]
    have := (gap_step n).1 h
    omega
  · rw [(gap_step n).2 (by omega)]
    exact fun hp => ha (pow_of_g n hp)

private lemma inf_indices (P : ℕ → Prop) :
    Set.Infinite {n : ℕ | P n} ↔ ∀ N : ℕ, ∃ n ≥ N, P n := by
  constructor
  · intro h N
    by_contra! hN
    apply h
    apply (Set.finite_Iic N).subset
    intro n hn
    show n ≤ N
    by_contra! hgt
    exact hN n hgt.le hn
  · intro h hs
    obtain ⟨N, hN⟩ := hs.bddAbove
    obtain ⟨n, hn, hp⟩ := h (N + 1)
    have hle : n ≤ N := hN hp
    omega

/-- An exact reduction of conjecture 2 to powers of two in the original sequence. -/
theorem infinite_units_iff_powers :
    Set.Infinite {n : ℕ | a (n + 1) = a n + 1 ∨ a n = a (n + 1) + 1} ↔
      Set.Infinite {n : ℕ | ∃ k : ℕ, a n = 2 ^ k} := by
  rw [inf_indices, inf_indices]
  constructor
  · intro h N
    by_contra! hN
    have avoid : ∀ i ≥ N, ¬ isPowTwo (a i) := by
      intro i hi
      rintro ⟨k, hk⟩
      exact hN i hi k hk
    have returns : ∀ M : ℕ, ∃ n ≥ M, gap n = 1 := by
      intro M
      obtain ⟨r, hr, hu⟩ := h (M + 3)
      obtain ⟨j, hj⟩ : ∃ j : ℕ, r = j + 1 := ⟨r - 1, by omega⟩
      subst r
      exact ⟨j, by omega, (unit_iff (n := j) (by omega)).mp hu⟩
    obtain ⟨j, hj, hu⟩ := returns N
    have htail (t : ℕ) : ¬ isPowTwo (gap (j + 1 + t)) := by
      induction t with
      | zero =>
        rw [Nat.add_zero, (gap_step j).2 (by omega)]
        exact fun hp => avoid j hj (pow_of_g j hp)
      | succ t ih => exact no_pow_next (j + 1 + t) ih (avoid _ (by omega))
    obtain ⟨r, hr, hu'⟩ := returns (j + 1)
    apply htail (r - (j + 1))
    exact ⟨0, by rw [show j + 1 + (r - (j + 1)) = r by omega, hu', pow_zero]⟩
  · intro h N
    obtain ⟨r, hr, e, he⟩ := h (N + 2)
    have hl : 2 ≤ g r := by
      obtain ⟨j, hj⟩ : ∃ j : ℕ, r = j + 1 := ⟨r - 1, by omega⟩
      rw [hj]
      exact (g_lower j).1
    have he2 : 2 ≤ e := by
      by_contra! he'
      unfold g f at hl
      rw [he] at hl
      interval_cases e <;> norm_num at hl
    obtain ⟨k, hk⟩ : ∃ k : ℕ, e = k + 1 := ⟨e - 1, by omega⟩
    subst e
    exact ⟨r + k + 2, by omega, power_forces_unit r k (by omega) he⟩

end OeisA120424

#print axioms OeisA120424.power_forces_unit
#print axioms OeisA120424.infinite_units_iff_powers
