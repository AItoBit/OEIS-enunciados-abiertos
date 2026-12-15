import FormalConjectures.OEIS.«224»

/-!
# Square quotients for A000224

At an odd modulus n, consecutive squares distinguish all n residues.
If the quotient (n² - 1) / (a(n) (a(n) - 1)) is a square larger than four,
two distinct integer squares would be closer than their spacing permits.
-/

namespace OeisA224

open Finset

/-- An odd modulus has at least its square root in distinct square residues. -/
theorem modulus_le_square_count {n : ℕ} (hn : 1 < n) (ho : n % 2 = 1) :
    n ≤ a n ^ 2 := by
  let S := (range n).image (fun k : ℕ => k ^ 2 % n)
  have hp : 0 < n := by omega
  have hc : Nat.gcd n 2 = 1 := by
    rw [Nat.gcd_comm, Nat.gcd_rec, ho]
    decide
  have mem (k : ℕ) : k ^ 2 % n ∈ S := by
    refine mem_image.mpr ⟨k % n, mem_range.mpr (Nat.mod_lt k hp), ?_⟩
    exact (Nat.pow_mod k 2 n).symm
  let f := fun k : ℕ => ((k + 1) ^ 2 % n, k ^ 2 % n)
  have ht : (range n).card ≤ (S ×ˢ S).card := by
    apply Finset.card_le_card_of_injOn f
    · intro k _
      exact mem_product.mpr ⟨mem (k + 1), mem k⟩
    · intro i hi j hj hij
      have h₁ : (i + 1) ^ 2 ≡ (j + 1) ^ 2 [MOD n] := congrArg Prod.fst hij
      have h₂ : i ^ 2 ≡ j ^ 2 [MOD n] := congrArg Prod.snd hij
      rw [show (i + 1)^2 = i^2 + (2*i+1) by ring,
          show (j + 1)^2 = j^2 + (2*j+1) by ring] at h₁
      have he := Nat.ModEq.add_right_cancel' 1 (h₂.add_left_cancel h₁)
      exact (Nat.ModEq.cancel_left_of_coprime hc he).eq_of_lt_of_lt
        (mem_range.mp hi) (mem_range.mp hj)
  rw [card_range, card_product] at ht
  rw [a, ite_eq_right hp.ne', pow_two]
  exact ht

/-- A square quotient strictly above 4 is impossible, with no bound on n. -/
theorem no_large_square_quotient {n w : ℕ} (hn : 1 < n) (ho : n % 2 = 1) (hw : 2 < w) :
    n ^ 2 ≠ 1 + w ^ 2 * (a n * (a n - 1)) := by
  intro he
  have h := modulus_le_square_count hn ho
  have ha : 2 ≤ a n := by
    by_contra! hsmall
    have := Nat.pow_le_pow_left (show a n ≤ 1 by omega) 2
    omega
  obtain ⟨b, hb⟩ := Nat.exists_eq_add_of_le (show 1 ≤ a n by omega)
  rw [hb, show 1 + b - 1 = b by omega] at he
  rw [hb] at h
  have hb' : 1 ≤ b := by omega
  have hle : n ≤ 2 * ((1+b)*b) := by nlinarith
  have hu : w^2 < 2*n := by
    by_contra! hge
    have h₁ := Nat.mul_le_mul_right ((1+b)*b) hge
    have h₂ := Nat.mul_le_mul_left n hle
    nlinarith only [he, h₁, h₂]
  have hw' : 4 < w^2 := by nlinarith
  have hsq : (2*n)^2 + w^2 = (w*(2*b+1))^2 + 4 := by
    linear_combination 4 * he
  have hl : 2*n < w*(2*b+1) := by
    by_contra! hle'
    have := Nat.pow_le_pow_left hle' 2
    omega
  have := Nat.pow_le_pow_left (show 2*n+1 ≤ w*(2*b+1) from hl) 2
  nlinarith

end OeisA224

#print axioms OeisA224.modulus_le_square_count
#print axioms OeisA224.no_large_square_quotient
