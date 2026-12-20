import Mathlib

/-!
A105020 (row 98): integer endpoint rigidity.
This is the algebraic core of a reduction to binary Goldbach, not a proof of
Goldbach or of the complete OEIS conjecture.
-/
namespace OeisA105020Reduction

/-- If two antidiagonal entries differ by two and their indices are separated
by half the first value plus one half, the entries are the first elements
of consecutive antidiagonals. All variables here are integer coordinates. -/
theorem endpoints_canonical (M D r s : ℤ)
    (hM : 2 ≤ M) (hr0 : 0 ≤ r) (hr : r < M)
    (hs0 : 0 ≤ s) (hs : s < D) (hD : M ≤ D)
    (hval : D^2 - s^2 = M^2 - r^2 + 2)
    (hidx : D^2 + D - 2*s - (M^2 + M - 2*r) = M^2 - r^2 + 1) :
    D = M + 1 ∧ r = M - 1 ∧ s = M := by
  have hDgt : M < D := by
    by_contra! hle
    have he : D = M := by omega
    have hsq : r^2 - s^2 = 2 := by rw [he] at hval; linarith
    have hrs : s < r := by
      by_contra! hle'
      have hprod := mul_nonneg (show 0 ≤ s-r by omega) (show 0 ≤ s+r by omega)
      nlinarith
    have hdiff : r = s+1 := by
      by_contra! hne
      have hprod := mul_nonneg (show 0 ≤ r-(s+2) by omega)
        (show 0 ≤ r+(s+2) by omega)
      nlinarith
    rw [hdiff] at hsq
    have : 2*s = 1 := by nlinarith
    omega
  have hspos : 0 < s := by
    by_contra! hle
    have he : s = 0 := by omega
    have hprod := mul_nonneg (show 0 ≤ D-(M+1) by omega)
      (show 0 ≤ D+(M+1) by omega)
    rw [he] at hval
    nlinarith [sq_nonneg r]
  have hbalance : (s-1)^2 + (D-M) + 2*r = M^2 := by nlinarith
  have hsle : s ≤ M := by
    by_contra! hgt
    have hprod := mul_nonneg (show 0 ≤ s-1-M by omega)
      (show 0 ≤ s-1+M by omega)
    nlinarith
  have hDlt : D < 2*M := by
    by_contra! hge
    have hprod := mul_nonneg (show 0 ≤ D-2*M by omega)
      (show 0 ≤ D+2*M by omega)
    have hssq := mul_nonneg (show 0 ≤ M-s by omega)
      (show 0 ≤ M+s by omega)
    have hMsq := mul_nonneg (show 0 ≤ M-2 by omega)
      (show 0 ≤ M+2 by omega)
    nlinarith [sq_nonneg r]
  have hsm : s = M := by
    by_contra! hne
    have hprod := mul_nonneg (show 0 ≤ (M-2)-(s-1) by omega)
      (show 0 ≤ (M-2)+(s-1) by omega)
    have hbound : D-M+2*r ≤ 3*M-3 := by omega
    nlinarith
  have hrel : D = M+2*(M-r)-1 := by
    rw [hsm] at hbalance
    nlinarith
  have hrEq : r = M-1 := by
    by_contra! hne
    have ht2 : 2 ≤ M-r := by omega
    have hpos := mul_nonneg (show 0 ≤ M by omega)
      (show 0 ≤ M-r-1 by omega)
    have hlarge := mul_nonneg (show 0 ≤ M-r-2 by omega)
      (show 0 ≤ M-r+2 by omega)
    have hdiff : 2*M*(M-r-1)+(2*(M-r)-1)^2+(M-r)^2 = 2 := by
      calc
        _ = (M+2*(M-r)-1)^2-M^2-(M^2-r^2) := by ring
        _ = 2 := by rw [← hrel]; rw [hsm] at hval; linarith
    nlinarith [sq_nonneg (2*(M-r)-1)]
  exact ⟨by omega, hrEq, hsm⟩

#print axioms endpoints_canonical

end OeisA105020Reduction
