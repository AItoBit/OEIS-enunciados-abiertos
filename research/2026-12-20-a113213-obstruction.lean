import Mathlib

/-!
For every fixed bound on the candidate distance, infinitely many powers of
two admit no symmetric prime pair at any distance below that bound.
This does not settle the O(n^3) conjecture in A113213.
-/
namespace OeisA113213Obstruction

theorem finite_distances_excluded (K N : ℕ) :
    ∃ n : ℕ, N ≤ n ∧ ∀ m : ℕ, m ≤ K → ¬ Nat.Prime (2^n + m) := by
  let L : ℕ := (K+2).factorial
  let T : ℕ := L*(N+1)
  have hL : 0 < L := Nat.factorial_pos _
  have hT : N+1 ≤ T := by
    dsimp [T]
    simpa using Nat.mul_le_mul_right (N+1) (show 1 ≤ L by omega)
  have hpow : 4 ≤ (2:ℕ)^(T+1) := by
    calc
      4 = (2:ℕ)^2 := by decide
      _ ≤ _ := pow_le_pow_right' (by decide : (1:ℕ) ≤ 2) (by omega)
  refine ⟨T+1, by omega, ?_⟩
  intro m hmK hp
  by_cases hm : 2 ∣ m
  · have heven : 2 ∣ (2:ℕ)^(T+1) :=
      ⟨2^T, by rw [pow_succ] <;> ring⟩
    exact (Nat.prime_def_lt'.mp hp).2 2 (by decide) (by omega) (dvd_add heven hm)
  · have hc : Nat.Coprime 2 (m+2) := by
      change Nat.gcd 2 (m+2) = 1
      rcases (Nat.dvd_prime Nat.prime_two).mp (Nat.gcd_dvd_left 2 (m+2)) with h | h
      · exact h
      · have hd : 2 ∣ m+2 := by simpa only [h] using Nat.gcd_dvd_right 2 (m+2)
        exfalso
        apply hm
        have hmod := Nat.dvd_iff_mod_eq_zero.mp hd
        exact Nat.dvd_iff_mod_eq_zero.mpr (by omega)
    have hd : (m+2).totient ∣ L :=
      Nat.dvd_factorial (Nat.totient_pos.mpr (by omega))
        ((Nat.totient_le _).trans (by omega))
    have hdiv : (m+2).totient ∣ T := hd.trans (dvd_mul_right L (N+1))
    obtain ⟨r, hr⟩ := hdiv
    have he : (2:ℕ)^T ≡ 1 [MOD m+2] := by
      rw [hr, pow_mul]
      simpa only [one_pow] using (Nat.ModEq.pow_totient hc).pow r
    have hh : (2:ℕ)^(T+1)+m ≡ m+2 [MOD m+2] := by
      rw [pow_succ]
      simpa [Nat.add_comm] using (he.mul_right 2).add_right m
    have hz : (2:ℕ)^(T+1)+m ≡ 0 [MOD m+2] :=
      hh.trans (Nat.modEq_zero_iff_dvd.mpr (dvd_refl _))
    exact (Nat.prime_def_lt'.mp hp).2 (m+2) (by omega) (by omega)
      (Nat.modEq_zero_iff_dvd.mp hz)

#print axioms OeisA113213Obstruction.finite_distances_excluded

end OeisA113213Obstruction
