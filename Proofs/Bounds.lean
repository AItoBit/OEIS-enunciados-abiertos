import FormalConjectures.OEIS.«34693»

/-!
The two growth proposals for A034693 have complementary truth values.
This reduction uses neither conjecture. The initial quotients, including those
with zero denominator in Lean, form a finite set and are bounded above.
-/

namespace OeisA34693

open Filter Asymptotics

/-- Big O is equivalent to an upper bound on the range of the quotient. -/
theorem isBigO_iff_bddAbove_ratio :
    (fun n ↦ (a n : ℝ)) =O[atTop] (fun n ↦ Real.log n * Real.log (Real.log n)) ↔
      BddAbove (Set.range fun n ↦ (a n : ℝ) / (Real.log n * Real.log (Real.log n))) := by
  let d : ℕ → ℝ := fun n ↦ Real.log n * Real.log (Real.log n)
  have hd : ∀ᶠ n in atTop, 0 < d n := by
    have hl : Tendsto (fun n : ℕ ↦ Real.log n) atTop atTop :=
      Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
    filter_upwards [hl.eventually (eventually_gt_atTop 1)] with n hn
    exact mul_pos (lt_trans zero_lt_one hn) (Real.log_pos hn)
  change (fun n ↦ (a n : ℝ)) =O[atTop] d ↔
    BddAbove (Set.range fun n ↦ (a n : ℝ) / d n)
  constructor
  · intro h
    obtain ⟨C, hC⟩ := h.bound
    obtain ⟨N, hN⟩ := eventually_atTop.1 (hC.and hd)
    obtain ⟨D, hD⟩ := ((Set.finite_Iio N).image (fun n ↦ (a n : ℝ) / d n)).bddAbove
    refine ⟨max C D, ?_⟩
    rintro _ ⟨n, rfl⟩
    rcases lt_or_ge n N with hn | hn
    · exact le_max_of_le_right (hD ⟨n, hn, rfl⟩)
    · obtain ⟨hb, hp⟩ := hN n hn
      apply le_max_of_le_left
      apply (div_le_iff₀ hp).2
      simpa only [Real.norm_eq_abs, Nat.abs_cast, abs_of_pos hp] using hb
  · rintro ⟨C, hC⟩
    apply IsBigO.of_bound C
    filter_upwards [hd] with n hn
    have h : (a n : ℝ) / d n ≤ C := hC ⟨n, rfl⟩
    simpa only [Real.norm_eq_abs, Nat.abs_cast, abs_of_pos hn] using (div_le_iff₀ hn).1 h

#print axioms OeisA34693.isBigO_iff_bddAbove_ratio

end OeisA34693
