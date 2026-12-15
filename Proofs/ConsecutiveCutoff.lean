import FormalConjectures.OEIS.«228425»

/-!
# A228425 conjecture 2, the last obstruction in the sieve up to 10^9

The separate trial-division computation checks that order 32158935 passes
for totals 2 through 31. Here we certify the failure at total 32.
-/

namespace OeisA228425

set_option maxRecDepth 8192 in
/-- Each of the 31 splits at total 32 has a proper divisor. -/
theorem obstruction_32158935 :
    ¬ ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ x + y = 32 ∧
      Nat.Prime (Nat.polygonalNumber 32158935 x + Nat.polygonalNumber 32158936 y) := by
  let divisors : List ℕ :=
    [0, 2, 3, 5, 2, 2, 17, 5, 2, 2, 41, 3, 2, 2, 3, 41, 2, 2,
     5, 2801, 2, 2, 5, 3, 2, 2, 3, 5, 2, 2, 367, 11]
  have check : ∀ i : Fin 32, 0 < i.val →
      let d := divisors.getD i.val 0
      let r := Nat.polygonalNumber 32158935 i.val + Nat.polygonalNumber 32158936 (32 - i.val)
      1 < d ∧ d < r ∧ d ∣ r := by
    dsimp only [divisors]
    decide +kernel
  rintro ⟨x, y, hx, hy, hxy, hp⟩
  rw [show y = 32 - x by omega] at hp
  obtain ⟨h₁, h₂, hd⟩ := check ⟨x, by omega⟩ hx
  exact (hp.eq_one_or_self_of_dvd _ hd).elim h₁.ne' h₂.ne

end OeisA228425

#print axioms OeisA228425.obstruction_32158935
