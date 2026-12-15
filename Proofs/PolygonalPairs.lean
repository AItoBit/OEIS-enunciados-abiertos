import FormalConjectures.OEIS.«228425»

/-!
# A finite test for the necessary half of OEIS A228425, conjecture 5

The range 2 ≤ n ≤ 39 singles out the 31 pairs in Sun's list. The excluded pair
(3, 22) passes through 38 and fails at 39, so 39 is the smallest such cutoff.
This does not prove that the 31 surviving pairs work for every n.
-/

namespace OeisA228425

/-- All positive two-part splits with total at most `bound` are tested for existence. -/
private abbrev Passes (k m bound : ℕ) : Prop :=
  ∀ n : Fin (bound + 1), 1 < n.val →
    ∃ x : Fin n.val, 0 < x.val ∧
      Nat.Prime (Nat.polygonalNumber k x.val + Nat.polygonalNumber m (n.val - x.val))

private abbrev CheckRow (k : ℕ) : Prop :=
  ∀ m : Fin 101, k < m.val → (Passes k m.val 39 ↔ (k, m.val) ∈ sunPolygonalPairs)

set_option maxHeartbeats 4000000
set_option maxRecDepth 8192

private theorem row3 : CheckRow 3 := by decide +kernel
private theorem row4 : CheckRow 4 := by decide +kernel
private theorem row5 : CheckRow 5 := by decide +kernel
private theorem row6 : CheckRow 6 := by decide +kernel
private theorem row7 : CheckRow 7 := by decide +kernel
private theorem row8 : CheckRow 8 := by decide +kernel
private theorem row9 : CheckRow 9 := by decide +kernel
private theorem row10 : CheckRow 10 := by decide +kernel

private theorem checkRow (k : ℕ) (hk : 2 < k) (hk10 : k ≤ 10) : CheckRow k := by
  interval_cases k
  · exact row3
  · exact row4
  · exact row5
  · exact row6
  · exact row7
  · exact row8
  · exact row9
  · exact row10

private theorem passes_iff (k m bound : ℕ) :
    Passes k m bound ↔
    ∀ n : ℕ, 1 < n → n ≤ bound → ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ x + y = n ∧
      Nat.Prime (Nat.polygonalNumber k x + Nat.polygonalNumber m y) := by
  constructor
  · intro test n hn hnb
    obtain ⟨x, hx, hp⟩ := test ⟨n, by omega⟩ hn
    exact ⟨x.val, n - x.val, hx, Nat.sub_pos_of_lt x.isLt,
      Nat.add_sub_of_le x.isLt.le, hp⟩
  · intro test n hn
    obtain ⟨x, y, hx, hy, hxy, hp⟩ := test n.val hn (by omega)
    refine ⟨⟨x, by omega⟩, hx, ?_⟩
    change Nat.Prime (Nat.polygonalNumber k x + Nat.polygonalNumber m (n.val - x))
    rw [show n.val - x = y by omega]
    exact hp

/-- The 31 proposed pairs are characterized exactly by the first 38 tests. -/
theorem sunPolygonalPairs_iff_through_39 (k m : ℕ) (hk : 2 < k) (hk10 : k ≤ 10)
    (hm : k < m) (hm100 : m ≤ 100) :
    (∀ n : ℕ, 1 < n → n ≤ 39 → ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ x + y = n ∧
      Nat.Prime (Nat.polygonalNumber k x + Nat.polygonalNumber m y)) ↔
    (k, m) ∈ sunPolygonalPairs :=
  (passes_iff k m 39).symm.trans (checkRow k hk hk10 ⟨m, by omega⟩ hm)

/-- The forward implication of `OeisA228425.conjecture_5` for all allowed k and m. -/
theorem conjecture_5_only_if (k m : ℕ) (hk : 2 < k) (hk10 : k ≤ 10)
    (hm : k < m) (hm100 : m ≤ 100) :
    (∀ n : ℕ, 1 < n → ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ x + y = n ∧
      Nat.Prime (Nat.polygonalNumber k x + Nat.polygonalNumber m y)) →
    (k, m) ∈ sunPolygonalPairs := by
  intro h
  exact (sunPolygonalPairs_iff_through_39 k m hk hk10 hm hm100).mp (fun n hn _ => h n hn)

/-- No cutoff below 39 suffices for the necessary direction. -/
theorem cutoff_39_sharp :
    (3, 22) ∉ sunPolygonalPairs ∧
    (∀ n : ℕ, 1 < n → n ≤ 38 → ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ x + y = n ∧
      Nat.Prime (Nat.polygonalNumber 3 x + Nat.polygonalNumber 22 y)) :=
  ⟨by decide +kernel, (passes_iff 3 22 38).mp (by decide +kernel)⟩

end OeisA228425

#print axioms OeisA228425.sunPolygonalPairs_iff_through_39
#print axioms OeisA228425.conjecture_5_only_if
#print axioms OeisA228425.cutoff_39_sharp
