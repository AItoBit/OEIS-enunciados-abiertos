import FormalConjectures.OEIS.«228425»

/-!
A finite obstruction for the pair that survives longest among the 717 excluded
pairs of A228425, conjecture 5. Each entry gives a divisor for a positive split.
-/

namespace OeisA228425

set_option maxRecDepth 8192 in
/-- The excluded pair (3, 22) fails at n = 39. -/
theorem obstruction_3_22 :
    ¬ ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ x + y = 39 ∧
      Nat.Prime (Nat.polygonalNumber 3 x + Nat.polygonalNumber 22 y) := by
  let divisors : List ℕ :=
    [0, 23, 2, 2, 5, 59, 2, 2, 17, 3, 2, 2, 3, 13, 2, 2, 17, 5, 2,
     2, 41, 3, 2, 2, 3, 17, 2, 2, 37, 5, 2, 2, 5, 3, 2, 2, 3, 5, 2]
  have check : ∀ i : Fin 39, 0 < i.val →
      let d := divisors.getD i.val 0
      let r := Nat.polygonalNumber 3 i.val + Nat.polygonalNumber 22 (39 - i.val)
      1 < d ∧ d < r ∧ d ∣ r := by
    dsimp only [divisors]
    decide +kernel
  rintro ⟨x, y, hx, hy, hxy, hp⟩
  rw [show y = 39 - x by omega] at hp
  obtain ⟨h₁, h₂, hd⟩ := check ⟨x, by omega⟩ hx
  exact (hp.eq_one_or_self_of_dvd _ hd).elim h₁.ne' h₂.ne

end OeisA228425

#print axioms OeisA228425.obstruction_3_22
