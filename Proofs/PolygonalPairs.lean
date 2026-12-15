import FormalConjectures.OEIS.«228425»

namespace OeisA228425

/-- The excluded pair (3, 22) fails at n = 39. -/
theorem obstruction_3_22 :
    ¬ ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ x + y = 39 ∧
      Nat.Prime (Nat.polygonalNumber 3 x + Nat.polygonalNumber 22 y) := by
  have check : ∀ i : Fin 39, 0 < i.val →
      ¬ Nat.Prime (Nat.polygonalNumber 3 i.val + Nat.polygonalNumber 22 (39 - i.val)) := by
    decide +kernel
  rintro ⟨x, y, hx, hy, hxy, hp⟩
  have bad := check ⟨x, by omega⟩ hx
  change ¬ Nat.Prime (Nat.polygonalNumber 3 x + Nat.polygonalNumber 22 (39 - x)) at bad
  rw [show 39 - x = y by omega] at bad
  exact bad hp

end OeisA228425

#print axioms OeisA228425.obstruction_3_22
