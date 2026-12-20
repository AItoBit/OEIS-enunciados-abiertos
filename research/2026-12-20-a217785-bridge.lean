import Proof

/-! Exact-type adapter for the frozen OEIS A217785 conjecture 3.
The external irreducibility theorem belongs to TheSil/mse_3218248,
pinned by the associated replay workflow. This adapter is not a new
proof of that underlying theorem. -/

open Polynomial
namespace OeisA217785

-- Exact definition from the frozen and current Formal Conjectures module.
noncomputable def polyS (n : ℕ) : Polynomial ℤ :=
  ∑ k ∈ Finset.range (n + 1), Polynomial.C (k + 1 : ℤ) * Polynomial.X ^ k

private lemma coeff_polyS (n j : ℕ) :
    (polyS n).coeff j = if j < n + 1 then (j + 1 : ℤ) else 0 := by
  classical
  unfold polyS
  rw [Polynomial.finsetSum_coeff]
  simp only [Polynomial.coeff_C_mul_X_pow]
  by_cases hj : j < n + 1
  · rw [if_pos hj, Finset.sum_eq_single j]
    · simp
    · intro i hi hne
      simp [Ne.symm hne]
    · intro hjnot
      exact (hjnot (Finset.mem_range.mpr hj)).elim
  · rw [if_neg hj]
    apply Finset.sum_eq_zero
    intro i hi
    have hne : j ≠ i := by
      intro h
      subst i
      exact hj (Finset.mem_range.mp hi)
    simp [hne]

private lemma reverse_reverse_of_coeff_zero_ne_zero {q : ℚ[X]}
    (h0 : q.coeff 0 ≠ 0) : q.reverse.reverse = q := by
  have ht : q.natTrailingDegree = 0 :=
    Polynomial.natTrailingDegree_eq_zero.mpr (Or.inr h0)
  have hd : q.reverse.natDegree = q.natDegree := by
    rw [Polynomial.reverse_natDegree, ht, Nat.sub_zero]
  change Polynomial.reflect q.reverse.natDegree
    (Polynomial.reflect q.natDegree q) = q
  rw [hd, Polynomial.reflect_reflect]

private lemma unit_reverse {q : ℚ[X]} (h : IsUnit q) :
    IsUnit q.reverse := by
  have hd : q.natDegree = 0 :=
    Polynomial.natDegree_eq_zero_iff_degree_le_zero.mpr
      (le_of_eq (Polynomial.isUnit_iff_degree_eq_zero.mp h))
  rw [Polynomial.eq_C_of_natDegree_eq_zero hd] at h ⊢
  simpa only [Polynomial.reverse_C] using h

private lemma unit_of_reverse_unit {q : ℚ[X]} (h0 : q.coeff 0 ≠ 0)
    (hu : IsUnit q.reverse) : IsUnit q := by
  have h := unit_reverse hu
  rwa [reverse_reverse_of_coeff_zero_ne_zero h0] at h

private lemma irreducible_of_reverse {q : ℚ[X]} (h0 : q.coeff 0 ≠ 0)
    (hr : Irreducible q.reverse) : Irreducible q := by
  constructor
  · intro h
    exact hr.not_isUnit (unit_reverse h)
  · intro a b hab
    have hab0 : a.coeff 0 * b.coeff 0 ≠ 0 := by
      rw [← Polynomial.mul_coeff_zero, ← hab]
      exact h0
    have ha0 : a.coeff 0 ≠ 0 := left_ne_zero_of_mul hab0
    have hb0 : b.coeff 0 ≠ 0 := right_ne_zero_of_mul hab0
    have hrev : q.reverse = a.reverse * b.reverse := by
      rw [hab, Polynomial.reverse_mul_of_domain]
    rcases hr.isUnit_or_isUnit hrev with ha | hb
    · exact Or.inl (unit_of_reverse_unit ha0 ha)
    · exact Or.inr (unit_of_reverse_unit hb0 hb)

private lemma reverse_eq_target (n : ℕ) :
    (EventualIrreducibility.fQ (n + 1)).reverse =
      Polynomial.map (Int.castRingHom ℚ) (polyS n) := by
  have hd : (EventualIrreducibility.fQ (n + 1)).natDegree = n := by
    unfold EventualIrreducibility.fQ
    rw [(EventualIrreducibility.monic_fInt (n + 1) (by omega)).natDegree_map]
    rw [EventualIrreducibility.natDegree_fInt (n + 1) (by omega)] <;> omega
  ext j
  rw [Polynomial.coeff_reverse, hd, Polynomial.coeff_map, coeff_polyS]
  unfold EventualIrreducibility.fQ
  rw [Polynomial.coeff_map, EventualIrreducibility.coeff_fInt]
  by_cases hj : j ≤ n
  · rw [Polynomial.revAt_le hj, if_pos (by omega), if_pos (by omega)]
    have he : n + 1 - (n - j) = j + 1 := by omega
    rw [he] <;> rfl
  · rw [Polynomial.revAt_eq_self_of_lt (by omega), if_neg (by omega),
        if_neg (by omega)] <;> norm_num

/-- Exact original type, with no conjecture declaration imported or used. -/
theorem exact_row196 (n : ℕ) (hn : 1 ≤ n) :
    Irreducible (Polynomial.map (Int.castRingHom ℚ) (polyS n)) := by
  have hp := EventualIrreducibility.universal_irreducible_rat (n + 1) (by omega)
  have h0 : (EventualIrreducibility.fQ (n + 1)).coeff 0 ≠ 0 := by
    simp [EventualIrreducibility.fQ, Polynomial.coeff_map,
      EventualIrreducibility.coeff_fInt] <;> positivity
  rw [← reverse_eq_target n]
  apply irreducible_of_reverse
  · rw [Polynomial.coeff_zero_reverse]
    exact Polynomial.leadingCoeff_ne_zero.mpr hp.ne_zero
  · rw [reverse_reverse_of_coeff_zero_ne_zero h0]
    exact hp

#print axioms EventualIrreducibility.universal_irreducible_rat
#print axioms OeisA217785.exact_row196

end OeisA217785
