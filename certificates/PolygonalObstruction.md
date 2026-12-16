# A160324.5 fails for infinitely many polygonal orders

**Written proof.** This extends the obstruction for $m=33$ in the
[earlier work by Kohlmeyer and Kruer](https://github.com/TheJustinSunPrize/awards/issues/4916)
and the [Lean proof credited to cjchaffin](https://github.com/lefttosolve2/open-math-agents/blob/d284b6d10ccb4ae1e49baa32119a88b9f80e2dfb/proofs/OeisA160324.conjecture5.lean).
The extension below uses Pell solutions and a progression of primes. Its novelty
has not been assessed, and the generalization has not been checked in Lean.

Write $P_r(x)=(r-2)x(x-1)/2+x$ for the polygonal number of order $r$.
[Row 153](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/160324.lean)
asks whether for each $m>2$, every sufficiently large natural number is a sum
of $P_{m+1}(x),P_{m+2}(y),P_{m+3}(z)$ with natural coordinates.

**Theorem.** For every positive integer solution of $d^2-2t^2=-1$,
the parameter $m=32t^2+1$ has infinitely many positive exceptions, even
allowing integer coordinates. The sequence of pairs beginning at $(1,1)$
and iterating $(d,t)\mapsto(3d+4t,2d+3t)$ preserves the Pell equation and
increases $t$. Thus there are infinitely many such parameters.

## 1. Complete the squares

Put

$$
D=m^2-1,\quad B=D/64=t^2(16t^2+1),\quad c=(m^2-2m-1)/2,
\quad C=c^2+\frac{D}{8}((m-2)^2+2).
$$

For integers $x,y,z$ let

$$
T=\frac{D}{2}(x+z)-c,\quad U=(m-1)x-(m+1)z+1,
\quad V=2my-(m-2).
$$

Expansion gives

$$
mD\big(P_{m+1}(x)+P_{m+2}(y)+P_{m+3}(z)\big)+C
=T^2+\frac{D}{8}(V^2+2U^2).
$$

The form $V^2+2U^2$ is positive since $V$ is odd.

## 2. Construct the exceptions

The Pell equation forces $t$ odd by reduction modulo 4. Hence $B$ is odd,
$B\equiv1\pmod8$, and $c=512t^4-1$. The integers $32,B,m$ are pairwise
coprime since $64B=m^2-1$ and $m$ is odd. Choose a prime $s$ satisfying

$$
s\equiv27\pmod{32},\qquad s\equiv-1\pmod B,\qquad
s\equiv-4t\pmod m.
$$

There are infinitely many such primes by the Chinese remainder theorem and
Dirichlet's theorem on primes in arithmetic progressions. The three residues
are units since $\gcd(t,m)=1$.

We have $s^2\equiv C\pmod{mD}$. Indeed,

- Modulo 64, $s^2\equiv25$ and $C\equiv1+8\cdot1\cdot3=25$.
- Modulo $B$, $c\equiv-m$ and $C\equiv m^2\equiv1$.
- Modulo $m$, $C\equiv1/4-6/8=-1/2\equiv16t^2$. The fractions denote modular inverses.

Consequently $n=(s^2-C)/(mD)$ runs through unbounded positive integers
as $s$ ranges over these primes larger than $\sqrt C$.

## 3. Rule out a representation

If $n$ were represented, the identity would give
$(s-T)(s+T)=8B(V^2+2U^2)>0$. Both factors are positive since $s>0$.
We have $s\equiv11\pmod{16}$ and $T\equiv1\pmod{16}$.
The positive integers $a=(s-T)/2$, $b=(s+T)/4$ therefore satisfy

$$
a\equiv5\pmod8,\qquad a+2b=s,\qquad
ab=B(V^2+2U^2).
$$

Since $s$ is prime and $0<a<s$, we have $\gcd(a,b)=1$.
Some prime $q$ congruent to 5 or 7 modulo 8 must occur in $a$ with odd
exponent. Otherwise $a$ would be a product of squares of odd numbers and
factors congruent to 1 or 3 modulo 8, making its residue 1 or 3.
Thus $q$ also occurs in $ab$ with odd exponent.

By quadratic reciprocity $-2$ is a nonsquare modulo $q$. If $q$ divides a
positive integer $v^2+2u^2$, it must divide both $u$ and $v$. Removing
$q^2$ repeatedly shows that its valuation in this integer is even.
In particular its valuation is even in $V^2+2U^2$, and also in

$$
B=t^2(16t^2+1)=t^2\big(3^2+2(2d)^2\big),
$$

where the second equality uses $d^2=2t^2-1$.
This contradicts the odd valuation of $ab$ and proves the theorem.

## Sample exceptions

The accompanying script checks the polynomial identity symbolically and
constructs these examples with exact integer arithmetic.

| $d$ | $t$ | $m$ | Prime $s$ | Missing integer $n$ |
|---:|---:|---:|---:|---:|
| 1 | 1 | 33 | 1019 | 18 |
| 7 | 5 | 801 | 1521835099 | 4506488762 |
| 41 | 29 | 26913 | 67091663550139 | 230914277994033 |

This argument addresses only conjecture 5. Conjecture 4 allows a residual
summand, and conjecture 2 allows additional polygonal orders.

## Optional elementary construction

The appeal to Dirichlet's theorem can be removed. The contradiction in
Section 3 only needs $s$ to have no prime divisor congruent to 5 or 7
modulo 8. Indeed, the prime $q$ selected there could not divide $b$ as
well as $a$, since then it would divide $s=a+2b$.

Write $M=32Bm$ and let $r$ be the unit modulo $M$ given by Section 2.
Construct $s=h^2+2j^2$ with $\gcd(h,j)=1$ and $s\equiv r\pmod M$.
Modulo 32 take $(h,j)=(5,1)$. For an odd prime $p$ dividing $M$,
the sets of residues $h^2$ and $r-2j^2$ each have $(p+1)/2$ elements
modulo $p$, so they intersect. At least one coordinate of the solution
is nonzero modulo $p$ because $p$ does not divide $r$.
To lift from $p^i$ to $p^{i+1}$, add a multiple of $p^i$ to that coordinate.
The coefficient of this multiple in the change divided by $p^i$ is $2h$
or $4j$ modulo $p$, hence invertible.

Combine the resulting coordinate residues by the Chinese remainder theorem.
Fix a positive representative $j$. For every prime $p$ dividing $j$ but
not $M$, impose also $h\equiv1\pmod p$. These extra conditions leave
an infinite progression of positive $h$, and ensure $\gcd(h,j)=1$ since
no prime dividing $M$ can divide both coordinates. This gives unbounded $s$
in the required class. Any prime congruent to 5 or 7 modulo 8 that divides
$h^2+2j^2$ must divide both coordinates, which is impossible.

## Explicit witnesses for the fixed order \(m=33\)

For conjecture 5 alone, the known \(m=33\) obstruction admits a fixed, explicit
family. No prime progression, general CRT lifting, or Pell extension is needed.
For \(k\ge0\), put
\[
h=21+17952k,\quad s=h^2+2\cdot17^2,\quad d=42k+17952k^2,\quad
n=18+1019d+8976d^2.
\]
Expansion gives \(s=1019+17952d\) and \(s^2=35904n+392089\). The sequence
of \(n\)'s is unbounded, \(s\equiv11\pmod{16}\), and \(h\equiv4\pmod{17}\).

In the square-completion identity at \(m=33\), \(B=17\), \(T=544(x+z)-511\),
\(U=32x-34z+1\), and \(V=66y-31\). A representation of \(n\) would give
\(s^2=T^2+136(V^2+2U^2)\). The positive integers \(a=(s-T)/2\) and
\(b=(s+T)/4\) satisfy \(a\equiv5\pmod8\), \(a+2b=s\), and
\(ab=17(V^2+2U^2)\). As in Section 3, some prime \(q\equiv5\) or \(7\pmod8\)
occurs in \(a\) to odd order. Such a prime cannot divide \(s=h^2+2\cdot17^2\):
by the nonsquare criterion for \(-2\), it would divide both \(h\) and \(17\).
Thus \(q\nmid b\). Its valuation in \(ab\) is odd, but its valuation in
\(17(V^2+2U^2)\) is even, a contradiction.

This is an optional written simplification of the cited obstruction, not a new
Lean replay. For a small implementation, start with Mathlib's
[criterion for \(-2\)](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/LegendreSymbol/QuadraticReciprocity.html#ZMod.exists_sq_eq_neg_two_iff).
Reuse the existing exact external replay rather than counting a second result.
