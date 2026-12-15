import FormalConjectures.OEIS.«261876»

/-!
# Descent for the (18, 38, 18) case of Sun's four-square condition

This concerns the triple in both A261876 and Conjecture 4.13(iv) of
https://arxiv.org/abs/1604.06723v14. The finite base obstruction is a
separate hypothesis in the last theorem.
-/

namespace OeisA261876

/-- The (18, 38, 18) instance of the representation in conjecture 3. -/
def HasRepresentation18 (n : ℕ) : Prop :=
  ∃ x y z w : ℕ, n = x ^ 2 + y ^ 2 + z ^ 2 + w ^ 2 ∧
    IsSquare (x * y * (18 * x ^ 2 + 38 * y ^ 2 + 18 * z ^ 2))

private theorem square_mod_four (x : ℕ) : x ^ 2 % 4 = x % 2 := by
  by_cases h : x % 2 = 0
  · have hx : x = 2 * (x / 2) := by omega
    have hh : x ^ 2 = 4 * (x / 2) ^ 2 := by
      nth_rw 1 [hx]
      ring
    omega
  · have hx : x = 2 * (x / 2) + 1 := by omega
    have hh : x ^ 2 = 4 * ((x / 2) ^ 2 + x / 2) + 1 := by
      nth_rw 1 [hx]
      ring
    omega

private theorem remove_four {n : ℕ} (h : IsSquare (4 * n)) : IsSquare n := by
  obtain ⟨r, hr⟩ := h
  have hm := square_mod_four r
  rw [pow_two] at hm
  obtain ⟨s, rfl⟩ : ∃ s, r = 2 * s := ⟨r / 2, by omega⟩
  exact ⟨s, by nlinarith only [hr]⟩

private theorem no_all_odd {x y z : ℕ}
    (hx : x % 2 = 1) (hy : y % 2 = 1) (hz : z % 2 = 1)
    (h : IsSquare (x * y * (18 * x ^ 2 + 38 * y ^ 2 + 18 * z ^ 2))) : False := by
  have hxy : x * y % 2 = 1 := by rw [Nat.mul_mod, hx, hy]
  have ho : (9 * x ^ 2 + 19 * y ^ 2 + 9 * z ^ 2) % 2 = 1 := by
    have hmx := square_mod_four x
    have hmy := square_mod_four y
    have hmz := square_mod_four z
    omega
  have hodd : x * y * (9 * x ^ 2 + 19 * y ^ 2 + 9 * z ^ 2) % 2 = 1 := by
    rw [Nat.mul_mod, hxy, ho]
  obtain ⟨r, hr⟩ := h
  have he : r ^ 2 = 2 * (x * y * (9 * x ^ 2 + 19 * y ^ 2 + 9 * z ^ 2)) := by
    rw [pow_two, ← hr]
    ring
  have := square_mod_four r
  omega

/-- No representation is gained by multiplying the target by four. -/
theorem hasRepresentation18_four_mul_iff (n : ℕ) :
    HasRepresentation18 (4 * n) ↔ HasRepresentation18 n := by
  constructor
  · rintro ⟨x, y, z, w, hn, hs⟩
    have parity : (x % 2 = 0 ∧ y % 2 = 0 ∧ z % 2 = 0 ∧ w % 2 = 0) ∨
        (x % 2 = 1 ∧ y % 2 = 1 ∧ z % 2 = 1 ∧ w % 2 = 1) := by
      have hx := square_mod_four x
      have hy := square_mod_four y
      have hz := square_mod_four z
      have hw := square_mod_four w
      omega
    rcases parity with ⟨hx, hy, hz, hw⟩ | ⟨hx, hy, hz, _⟩
    · obtain ⟨a, rfl⟩ : ∃ a, x = 2 * a := ⟨x / 2, by omega⟩
      obtain ⟨b, rfl⟩ : ∃ b, y = 2 * b := ⟨y / 2, by omega⟩
      obtain ⟨c, rfl⟩ : ∃ c, z = 2 * c := ⟨z / 2, by omega⟩
      obtain ⟨d, rfl⟩ : ∃ d, w = 2 * d := ⟨w / 2, by omega⟩
      refine ⟨a, b, c, d, by nlinarith only [hn], remove_four (remove_four ?_)⟩
      convert hs using 1
      ring
    · exact (no_all_odd hx hy hz hs).elim
  · rintro ⟨x, y, z, w, hn, r, hr⟩
    refine ⟨2 * x, 2 * y, 2 * z, 2 * w, ?_, 4 * r, ?_⟩
    · rw [hn]
      ring
    · calc
        _ = 16 * (x * y * (18 * x ^ 2 + 38 * y ^ 2 + 18 * z ^ 2)) := by ring
        _ = _ := by rw [hr]; ring

/-- A single failure at n propagates to the whole family 4^k n. -/
theorem failure18_pow_four {n : ℕ} (h : ¬ HasRepresentation18 n) (k : ℕ) :
    ¬ HasRepresentation18 (4 ^ k * n) := by
  induction k with
  | zero => simpa using h
  | succ k ih =>
    rw [pow_succ', mul_assoc, hasRepresentation18_four_mul_iff]
    exact ih

end OeisA261876

#print axioms OeisA261876.hasRepresentation18_four_mul_iff
#print axioms OeisA261876.failure18_pow_four
