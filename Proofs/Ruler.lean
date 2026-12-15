import FormalConjectures.OEIS.«3022»

/-!
A finite certificate for the known upper bound on the 29-mark Golomb ruler.
The list comes from the Singer construction over the field of order 29.
The proof checks the marks themselves and needs no finite-field library.
-/

namespace OeisA3022

private def marks29 : List ℕ :=
  [0, 7, 11, 31, 43, 53, 100, 121, 144, 150, 202, 220, 229, 268, 284, 285,
   356, 371, 390, 416, 430, 465, 467, 528, 582, 590, 595, 620, 623]

/-- Recover one summand from the sum of two marks. -/
private def recoverSmall (s : ℕ) : ℕ :=
  (marks29.find? fun x ↦ decide (x ≤ s) && marks29.contains (s - x)).getD 0

set_option maxHeartbeats 4000000 in
private theorem recoverSmall_correct :
    ∀ x ∈ marks29, ∀ y ∈ marks29, recoverSmall (x + y) = min x y := by
  have h : (marks29.all fun x ↦ marks29.all fun y ↦
      decide (recoverSmall (x + y) = min x y)) = true := by decide +kernel
  simpa only [List.all_eq_true, decide_eq_true_eq] using h

/-- A concrete 29-mark witness of length 623, with no assertion of optimality. -/
theorem a_29_le_623 : a 29 ≤ 623 := by
  unfold a
  apply Nat.sInf_le
  change 29 ≤ Finset.maxSidonSubsetCard (Finset.Icc 0 623)
  apply (Finset.le_maxSidonSubsetCard_iff 29 (by decide) _).mpr
  refine ⟨marks29.toFinset, ?_, ?_, ?_⟩
  · have hb : (marks29.all fun x ↦ decide (x ≤ 623)) = true := by decide +kernel
    simp only [List.all_eq_true, decide_eq_true_eq] at hb
    intro x hx
    exact Finset.mem_Icc.mpr ⟨Nat.zero_le _, hb x (List.mem_toFinset.mp hx)⟩
  · decide +kernel
  · simp only [IsSidon, Finset.mem_coe, List.mem_toFinset]
    intro x hx y hy z hz w hw h
    have hm : min x z = min y w := by
      rw [← recoverSmall_correct x hx z hz, h, recoverSmall_correct y hy w hw]
    omega

#print axioms OeisA3022.a_29_le_623

end OeisA3022
