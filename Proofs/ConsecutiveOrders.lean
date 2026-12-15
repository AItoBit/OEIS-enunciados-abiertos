import FormalConjectures.OEIS.«228425»

/-!
# Necessary simultaneous primes for A228425, conjecture 2

The conditions at totals 3 through 6 force two particular primes and
two further disjunctions. The argument applies to every order k ≥ 3.
-/

namespace OeisA228425

private abbrev SplitAt (k n : ℕ) : Prop :=
  ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ x + y = n ∧
    Nat.Prime (Nat.polygonalNumber k x + Nat.polygonalNumber (k + 1) y)

private theorem noProperFactor {p : ℕ} (h : Nat.Prime p) (d : ℕ)
    (hd : 1 < d) (hlt : d < p) (hdp : d ∣ p) : False :=
  (h.eq_one_or_self_of_dvd d hdp).elim hd.ne' hlt.ne

private theorem atSix (k : ℕ) (hk : 3 ≤ k) (h : SplitAt k 6) :
    Nat.Prime (7 * k - 2) := by
  obtain ⟨x, y, hx, hy, hxy, hp⟩ := h
  have hx' : x ≤ 5 := by omega
  have hy' : y = 6 - x := by omega
  subst y
  unfold Nat.polygonalNumber at hp
  interval_cases x
  · exact (noProperFactor hp 2 (by decide) (by omega) (by omega)).elim
  · convert hp using 1
    omega
  · exact (noProperFactor hp 3 (by decide) (by omega) (by omega)).elim
  · exact (noProperFactor hp 7 (by decide) (by omega) (by omega)).elim
  · exact (noProperFactor hp 2 (by decide) (by omega) (by omega)).elim

private theorem atThree (k : ℕ) (hk : 3 ≤ k) (ho : k % 2 = 1) (h : SplitAt k 3) :
    Nat.Prime (k + 2) := by
  obtain ⟨x, y, hx, hy, hxy, hp⟩ := h
  have hx' : x ≤ 2 := by omega
  have hy' : y = 3 - x := by omega
  subst y
  unfold Nat.polygonalNumber at hp
  interval_cases x
  · convert hp using 1
    omega
  · exact (noProperFactor hp 2 (by decide) (by omega) (by omega)).elim

private theorem atFour (k : ℕ) (hk : 3 ≤ k) (ho : k % 2 = 1) (h : SplitAt k 4) :
    Nat.Prime (2 * k + 1) ∨ Nat.Prime (3 * k - 2) := by
  obtain ⟨x, y, hx, hy, hxy, hp⟩ := h
  have hx' : x ≤ 3 := by omega
  have hy' : y = 4 - x := by omega
  subst y
  unfold Nat.polygonalNumber at hp
  interval_cases x
  · exact (noProperFactor hp 2 (by decide) (by omega) (by omega)).elim
  · left
    convert hp using 1
    omega
  · right
    convert hp using 1
    omega

private theorem atFive (k : ℕ) (hk : 3 ≤ k) (h : SplitAt k 5) :
    Nat.Prime (6 * k - 1) ∨ Nat.Prime (6 * k - 7) := by
  obtain ⟨x, y, hx, hy, hxy, hp⟩ := h
  have hx' : x ≤ 4 := by omega
  have hy' : y = 5 - x := by omega
  subst y
  unfold Nat.polygonalNumber at hp
  interval_cases x
  · left
    convert hp using 1
    omega
  · exact (noProperFactor hp 2 (by decide) (by omega) (by omega)).elim
  · exact (noProperFactor hp 2 (by decide) (by omega) (by omega)).elim
  · right
    convert hp using 1
    omega

/-- A necessary prime pattern for all consecutive polygonal orders, with no upper bound. -/
theorem conjecture_2_prime_pattern (k : ℕ) (hk : 3 ≤ k)
    (h : ∀ n : ℕ, 1 < n → ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ x + y = n ∧
      Nat.Prime (Nat.polygonalNumber k x + Nat.polygonalNumber (k + 1) y)) :
    k % 6 = 3 ∧ Nat.Prime (k + 2) ∧ Nat.Prime (7 * k - 2) ∧
    (Nat.Prime (2 * k + 1) ∨ Nat.Prime (3 * k - 2)) ∧
    (Nat.Prime (6 * k - 1) ∨ Nat.Prime (6 * k - 7)) := by
  have h6 := atSix k hk (h 6 (by decide))
  have ho : k % 2 = 1 := by
    by_contra he
    exact noProperFactor h6 2 (by decide) (by omega) (by omega)
  have h3 := atThree k hk ho (h 3 (by decide))
  have h31 : ¬ 3 ∣ k + 2 := fun hd => noProperFactor h3 3 (by decide) (by omega) hd
  have h32 : ¬ 3 ∣ 7 * k - 2 := fun hd => noProperFactor h6 3 (by decide) (by omega) hd
  refine ⟨?_, h3, h6, atFour k hk ho (h 4 (by decide)), atFive k hk (h 5 (by decide))⟩
  have hh : k % 6 = 1 ∨ k % 6 = 3 ∨ k % 6 = 5 := by omega
  rcases hh with h1 | h3' | h5
  · exact (h31 ⟨2 * (k / 6) + 1, by omega⟩).elim
  · exact h3'
  · exact (h32 ⟨14 * (k / 6) + 11, by omega⟩).elim

end OeisA228425

#print axioms OeisA228425.conjecture_2_prime_pattern
