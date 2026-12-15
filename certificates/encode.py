"""Generate Lean data for the necessary half of A228425.5. Run next to polygonal_pairs.py."""
from polygonal_pairs import polygon,first_failure,EXPECTED
from math import isqrt
from textwrap import fill
from pathlib import Path

def pack(k,m):
    if k>=m or (k,m) in EXPECTED: return 0
    n=first_failure(k,m)
    assert n is not None
    code=n
    for x in range(1,n):
        v=polygon(k,x)+polygon(m,n-x)
        d=next(i for i in range(2,isqrt(v)+1) if v%i==0)
        assert 1<d<256 and d<v
        code+=d*256**x
    return code

output="""import FormalConjectures.OEIS.«228425»

/-!
# Necessity in A228425, conjecture 5

For each excluded pair the low byte gives a failing total n. Byte x holds a
proper divisor of the polygonal sum at the split (x, n - x). Zero marks an
unused slot or a pair for which Lean must check membership in Sun's list.
The kernel verifies the inequalities and divisibility. No trust in the
generator or in the primality of a recorded divisor is required.
-/

namespace OeisA228425

private def codes : ℕ → List ℕ
"""
for k in range(3,11):
    values=[str(pack(k,m)) for m in range(101)]
    output+=f"  | {k} =>\n"+fill(", ".join(values)+"]",width=96,initial_indent="    [",subsequent_indent="     ",break_long_words=False)+"\n"
output+="""  | _ => []

private abbrev Obstructed (k m code : ℕ) : Prop :=
  let n := code % 256
  1 < n ∧ n ≤ 39 ∧ ∀ i : Fin n, 0 < i.val →
    let d := code / 256 ^ i.val % 256
    let r := Nat.polygonalNumber k i.val + Nat.polygonalNumber m (n - i.val)
    1 < d ∧ d < r ∧ d ∣ r

private abbrev ValidRow (k : ℕ) : Prop :=
  ∀ j : Fin 101, k < j.val →
    Obstructed k j.val ((codes k).getD j.val 0) ∨ (k, j.val) ∈ sunPolygonalPairs

set_option maxHeartbeats 4000000
set_option maxRecDepth 8192

"""
for k in range(3,11):
    output+=f"private theorem valid{k} : ValidRow {k} := by decide +kernel\n"
output+="""
private theorem valid (k : ℕ) (hk : 2 < k) (hk10 : k ≤ 10) : ValidRow k := by
  interval_cases k
"""
for k in range(3,11):output+=f"  · exact valid{k}\n"
output+="""
/-- Each of the 717 excluded pairs already fails for some total between 2 and 39. -/
theorem mem_of_splits_through_39 (k m : ℕ) (hk : 2 < k) (hk10 : k ≤ 10)
    (hm : k < m) (hm100 : m ≤ 100)
    (h : ∀ n : ℕ, 1 < n → n ≤ 39 → ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ x + y = n ∧
      Nat.Prime (Nat.polygonalNumber k x + Nat.polygonalNumber m y)) :
    (k, m) ∈ sunPolygonalPairs := by
  have check : Obstructed k m ((codes k).getD m 0) ∨ (k, m) ∈ sunPolygonalPairs :=
    valid k hk hk10 ⟨m, by omega⟩ hm
  rcases check with bad | good
  · let code := (codes k).getD m 0
    let n := code % 256
    obtain ⟨hn, hu, obstruction⟩ := bad
    obtain ⟨x, y, hx, hy, sum, hp⟩ := h n hn hu
    rw [show y = n - x by omega] at hp
    have hxn : x < n := by omega
    obtain ⟨h₁, h₂, hd⟩ := obstruction ⟨x, hxn⟩ hx
    exact ((hp.eq_one_or_self_of_dvd _ hd).elim h₁.ne' h₂.ne).elim
  · exact good

/-- The forward implication of the original equivalence, for the full parameter range. -/
theorem conjecture_5_only_if (k m : ℕ) (hk : 2 < k) (hk10 : k ≤ 10)
    (hm : k < m) (hm100 : m ≤ 100) :
    (∀ n : ℕ, 1 < n → ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ x + y = n ∧
      Nat.Prime (Nat.polygonalNumber k x + Nat.polygonalNumber m y)) →
      (k, m) ∈ sunPolygonalPairs := by
  intro h
  exact mem_of_splits_through_39 k m hk hk10 hm hm100 (fun n hn _ => h n hn)

end OeisA228425

#print axioms OeisA228425.mem_of_splits_through_39
#print axioms OeisA228425.conjecture_5_only_if
"""
Path("Exclusions.lean").write_text(output)
