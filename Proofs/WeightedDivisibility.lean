import FormalConjectures.OEIS.«245211»

/-!
# Prime power divisibility for A245211

A prime power dividing a fixed point exactly must divide the full
weighted divisor sum of the complementary factor.
-/

namespace OeisA245211

open Finset ArithmeticFunction

/-- Adding the term at the argument gives a multiplicative function. -/
def fullWeight (n : ℕ) : ℕ := ∑ d ∈ n.divisors, d * d.divisors.card

private theorem fullWeight_mul {m n : ℕ} (h : Nat.Coprime m n) :
    fullWeight (m*n) = fullWeight m * fullWeight n := by
  let f : ArithmeticFunction ℕ := ArithmeticFunction.id.pmul (sigma 0)
  have hf : IsMultiplicative f := isMultiplicative_id.pmul isMultiplicative_sigma
  have H := (isMultiplicative_zeta.mul hf).map_mul_of_coprime h
  simpa only [fullWeight, zeta_mul_apply, f, pmul_apply, id_apply, sigma_zero_apply] using H

/-- In a prime power, all divisor terms except the term at 1 are multiples of p. -/
theorem fullWeight_prime_pow_coprime {p : ℕ} (hp : p.Prime) (e : ℕ) :
    Nat.Coprime (p ^ e) (fullWeight (p ^ e)) := by
  apply Nat.Coprime.pow_left
  rw [hp.coprime_iff_not_dvd]
  have h1 : 1 ∈ (p^e).divisors :=
    Nat.mem_divisors.mpr ⟨one_dvd _, pow_ne_zero _ hp.ne_zero⟩
  let f := fun d : ℕ => d * d.divisors.card
  have hd : p ∣ ∑ d ∈ (p^e).divisors.erase 1, f d := by
    refine Finset.dvd_sum fun d hd => ?_
    obtain ⟨hne, hm⟩ := Finset.mem_erase.mp hd
    obtain ⟨k, _, rfl⟩ := (Nat.dvd_prime_pow hp).mp (Nat.mem_divisors.mp hm).1
    have hk : k ≠ 0 := by intro h; exact hne (by rw [h, pow_zero])
    exact dvd_mul_of_dvd_left (dvd_pow_self _ hk) _
  intro h
  have he : fullWeight (p^e) = f 1 + ∑ d ∈ (p^e).divisors.erase 1, f d :=
    (Finset.add_sum_erase _ f h1).symm
  rw [he, Nat.dvd_add_left hd] at h
  exact hp.not_dvd_one (show p ∣ 1 by simpa [f] using h)

/-- No squarefree hypothesis is needed. The complementary factor can be composite. -/
theorem prime_pow_dvd_complement {p e m : ℕ} (hp : p.Prime) (hm : 0 < m)
    (hc : Nat.Coprime (p^e) m) (ha : a (p^e * m) = p^e * m) :
    p^e ∣ fullWeight m := by
  apply (fullWeight_prime_pow_coprime hp e).dvd_of_dvd_mul_left
  rw [← fullWeight_mul hc]
  have hpos : p^e*m ≠ 0 := mul_ne_zero (pow_ne_zero _ hp.ne_zero) hm.ne'
  have he : fullWeight (p^e*m) = (p^e*m) * (p^e*m).divisors.card + a (p^e*m) := by
    rw [fullWeight, ← Nat.insert_self_properDivisors hpos,
        sum_insert Nat.self_notMem_properDivisors, Nat.insert_self_properDivisors hpos]
    rfl
  rw [he, ha]
  exact dvd_add (dvd_mul_of_dvd_left (dvd_mul_right _ _) _) (dvd_mul_right _ _)

/-- No prime power of positive exponent is a fixed point. -/
theorem not_fixed_prime_power {p e : ℕ} (hp : p.Prime) (he : 0 < e) :
    a (p ^ e) ≠ p ^ e := by
  intro ha
  have h := prime_pow_dvd_complement (e := e) hp (show 0 < 1 by decide)
    (Nat.coprime_one_right _) (by simpa using ha)
  have h1 : p ∣ fullWeight 1 := dvd_trans (dvd_pow_self _ he.ne') h
  exact hp.not_dvd_one (by simpa [fullWeight] using h1)

end OeisA245211

#print axioms OeisA245211.fullWeight_prime_pow_coprime
#print axioms OeisA245211.prime_pow_dvd_complement
#print axioms OeisA245211.not_fixed_prime_power
