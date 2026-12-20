import Mathlib

/-! Partial lemmas for OEIS rows 110–112. Neither lemma decides a target
conjecture. The first is a witness for a collapsed real relaxation, not an
assertion about primes. The second isolates the arithmetic step in CRT. -/

namespace OeisMurthyObstructions

theorem relaxation_negative (P L U : ℝ)
    (hp : 0 < P) (hl : 0 < L) (hu : 0 ≤ U) :
    ∃ x y z : ℝ,
      x^2 + L*y^2 - P*z = 0 ∧
      x^2 + x + L*y^2 - P - L - U = 0 ∧
      L*(y^2 + y) = -L/4 ∧ L*(y^2 + y) < 0 := by
  have hd : 0 ≤ 1 + 4*(P + L + U - L/4) := by linarith
  let x : ℝ := (Real.sqrt (1 + 4*(P + L + U - L/4)) - 1)/2
  have hs := Real.sq_sqrt hd
  have hx : x^2 + x = P + L + U - L/4 := by
    dsimp [x]
    nlinarith only [hs]
  have hz : P*((x^2+L/4)/P) = x^2+L/4 := by
    field_simp [ne_of_gt hp]
    <;> ring
  refine ⟨x, -1/2, (x^2+L/4)/P, ?_, ?_, ?_, ?_⟩
  · nlinarith only [hz]
  · nlinarith only [hx]
  · ring
  · nlinarith only [hl]

theorem objective_lower_bound (L y : ℝ) (hL : 0 ≤ L) :
    -L/4 ≤ L*(y^2+y) := by
  nlinarith only [mul_nonneg hL (sq_nonneg (y+1/2))]

theorem obstruction_from_congruence (k n e q t v u : ℤ)
    (hinv : k*v = 1+q*u) (hn : n = k-e*v+q*t) :
    q ∣ k*(n-k)+e := by
  refine ⟨k*t-e*u, ?_⟩
  linear_combination k*hn - e*hinv

#print axioms relaxation_negative
#print axioms objective_lower_bound
#print axioms obstruction_from_congruence

end OeisMurthyObstructions
