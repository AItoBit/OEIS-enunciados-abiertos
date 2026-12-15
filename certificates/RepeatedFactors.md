# A000224 · Independent review and a bound allowing repeated prime factors

15 December 2026 · [Formal target](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/224.lean#L65) · [OEIS](https://oeis.org/A000224)

## Review of the original argument

The function counts the image of squaring on a complete residue system, including zero. For $n>1$ it includes 0 and 1, so $a(n)\ge2$ and the natural subtraction $a(n)-1$ is exact. The congruence in the snapshot is equivalent to $a(n)(a(n)-1)\mid n^2-1$. The modulus is even, excluding every even $n$, including 2. At every odd prime $p$, the quotient equals 4.

For an odd prime power $p^e$, the two-root argument is valid because $p$ is odd and the roots of a unit are units. Every nonunit square is represented uniquely as a residue $p^2s$ from a square class modulo $p^{e-2}$. The closed form and the reductions for even and odd exponents in the accompanying argument are correct. In particular at $e=3$ the three small residual cases $p=3,5,7$ are all excluded. A pure odd prime power of exponent at least 2 cannot satisfy the divisibility.

The squarefree bound correctly uses the strict gap between the integral quotient and the rational upper bound. In the Pell solver, the integer coefficient bound is inclusive at $\lfloor\sqrt K\rfloor+1$ and the code includes both endpoints. Consecutive denominator intervals cover all positive $Y$, even if the first two denominators both equal 1. The square-$K$ case is finite by factorization. The last quadratic test allows composite roots, which enlarges the surviving set, so an empty result suffices. A rerun of `python3 square_count.py 5` reproduced 348,365 positive Pell solutions, 284,205 after the initial filters and zero survivors. The script defaults to 4, so use the explicit argument 5 to reproduce that run.

## Extension to any fixed number of distinct odd primes

Let $n=\prod_{i=1}^r p_i^{e_i}$ with $r\ge2$ and all $p_i$ distinct odd primes. Assume

$$
K=\frac{n^2-1}{a(n)(a(n)-1)}\in\mathbb Z.
$$

Put $m_i=p_i^{e_i}$ and $a_i=a(m_i)$. The Chinese remainder theorem gives $a(n)=\prod_i a_i$. From the prime-power formula,

$$
a_i=\frac{p_i m_i+c_i}{2(p_i+1)},\qquad
c_i=\begin{cases}p_i+2 & e_i\text{ even},\\2p_i+1 & e_i\text{ odd}.\end{cases}
$$

In particular $a_i\ge2$, $a_i\ge m_i/3$ and $a_i\le(m_i+1)/2$. The last bound also follows by identifying each nonzero root with its negative. Combining two factors gives $2a(n)-1<n$ because $(u+1)(v+1)<2(uv+1)$ for $u,v>1$. Thus $K>4$.

Define $z_i=p_i m_i/(2(p_i+1))$. Since $a_i-z_i>1/2$ and any other count is at least 2, replacing even one $a_i$ by $z_i$ reduces the product by more than 1. Consequently

$$
K<\prod_i\left(2\frac{p_i+1}{p_i}\right)^2\le(8/3)^{2r}.
$$

**The quotient cannot be a square, regardless of the number of distinct prime factors.** Every residue modulo odd $n$ is the difference of two squares, since $(j+1)^2-j^2=2j+1$ runs over all residue classes. Subtraction maps the ordered pairs of square classes onto the residue classes. Thus $n\le a(n)^2\le 2a(n)(a(n)-1)$, giving $K<2n$. If $K=w^2$, put $X=2n$ and $Y=2a(n)-1$. Then

$$
(wY-X)(wY+X)=K-4>0.
$$

Both integer factors must be positive, so $K-4\ge wY+X>2n$, a contradiction. This argument excludes square quotients for every odd $n>1$ with $K>4$.

For the remaining nonsquare $K$, let $B_0=2^r$ and $B_{j+1}=7rB_j^3$. Then

$$
n<B_{2r}/2^r.
$$

To prove this claim, use two events per prime. Start a prime at scale $p_i$ and finish it at scale $m_i$. Order all events by increasing scale, with start before finish for equal scales. Initially every prime is unseen. A prime is active between its events. After each event keep the fraction

$$
W=\frac{P}{Q}
=2^r\prod_{i\text{ active}}\frac{p_i+1}{p_i}
\prod_{i\text{ finished}}\frac{m_i}{2a_i}.
$$

Here $P$ and $Q$ are the products in the displayed expression before cancellation. In particular $P\ge 2^r$. Let $q$ be the next event scale. An unseen prime contributes a remaining multiplier $m_i/(2a_i)$ between $1-1/q$ and $1+1/q$, since $m_i\ge p_i\ge q$. For an active prime, the remaining multiplier is

$$
\frac{p_i m_i}{p_i m_i+c_i}=\frac{1}{1+c_i/(p_i m_i)}
\ge1-\frac{7}{3q},
$$

using $c_i/p_i\le7/3$ and $m_i\ge q$. Thus

$$
W(1-7/(3q))^r\le n/a(n)\le W(1+1/q)^r.
$$

Also $a(n)\ge2q/3$, using a pending prime power at least $q$ and another factor. Since $K>(n/a(n))^2$ and $(1+1/q)^{-1}\ge1-1/q$, Bernoulli's inequality yields

$$
K>W^2(1-14r/(3q)),\qquad
\frac{W^2}{K}>(1-3/(2q))(1-1/q)^{2r}\ge1-(2r+3/2)/q.
$$

The strict second estimate uses $1-1/n^2<1$. The integer $P^2-KQ^2$ is nonzero. If positive, the first inequality gives $q<14rP^2/3$. Otherwise, the second gives

$$
q<(2r+3/2)\frac{KQ^2}{KQ^2-P^2}\le(2r+3/2)(P^2+1).
$$

Both imply $q<5rP^2$. Starting a prime multiplies $P$ by $q+1$, while finishing a prime multiplies it by $q/(p_i+1)$. Thus $P'\le(4/3)qP<7rP^3$. At the end $P=2^rn$, proving the bound.

## A sharper filter for an individual Pell candidate

Suppose $K$ is nonsquare, $U$ is the product of some complete prime powers in $n$ and $t\ge1$ distinct prime factors remain. Let $P=2^t U$, $Q=a(U)$ and $q$ be the smallest remaining prime. The same product estimates, now keeping the completed counts exact, imply

$$
(P/Q)^2(q/(q+1))^{2t}<K<(P/Q)^2((q+1)/q)^{2t}.
$$

The upper bound still holds with one remaining factor because $r\ge2$. Applying Bernoulli's inequality on the appropriate side gives

$$
q+1<\frac{2t\max(P^2,KQ^2)}{|P^2-KQ^2|}.
$$

Thus it suffices to try primes in this range. Every successful division should remove the full power $p^e$ and the corresponding count. When only $m=p^e$ remains with required count $b$, the two closed forms force either $p(m+1-2b)=2b-2$ for even $e$ or $p(m+2-2b)=2b-1$ for odd $e$. The numerators are positive, so nonpositive coefficients are excluded. Testing whether the resulting integer is a prime and has the required power and parity finishes the test.

This reduction gives a finite decision procedure for each fixed $r$. It leaves the unbounded number of distinct prime factors unresolved. The additional computation is described below.

## Complete computation for two, three or four distinct primes

The preceding bound reduces this case to an exact calculation. It is not necessary to bound the number of repeated factors or the sizes of their exponents separately. For all $2\le r\le4$ enumerate the Pell candidates of [the squarefree argument](SquareCounts.md) with $Y\le B_{2r}/2^r$. In the uniform run with $R=4$ we first take the common maximum bound at $r=4$, then impose the smaller ones when testing $r=2,3$. Bound $K$ by squaring the product of $2(p+1)/p$ at the first $r$ odd primes and rounding down. This is valid since the factors decrease, giving $K\le1018$ overall. Require $X=2n\equiv2\pmod4$, $Y$ odd, $n\ge15$ and the appropriate bound on $n$.

At each stage let $m$ be the remaining odd part, $a$ its required square count, $t$ the remaining number of distinct primes and $T=2^t a$. When $t\ge2$, the prime-power formula and strict Bernoulli inequality for the least remaining prime $q$ give

$$
\min(m/T,T/m)\ \ge\ (q/(q+1))^t>1-t/(q+1).
$$

Indeed $p^e/(2a(p^e))\le (p+1)/p$ follows by dropping the positive constant in the numerator of the formula for $a(p^e)$. The reverse ratio is at most $(p^e+1)/p^e\le(p+1)/p$. Since $m$ is odd while $T$ is even, it suffices to search for the least remaining divisor through $\lfloor t\max(m,T)/|m-T|\rfloor$. Remove its full power and divide the required count by the corresponding square count. For the last factor use the two exact equations above. The program even allows a composite base in that last check. This can only introduce extra candidates, and none remain.

The [C++ verifier](prime_support.cpp) maintains the three coefficients of the binary quadratic form in the consecutive-convergent basis. Replacing the previous column by that column plus $j$ times the current one sends $C$ to $C+2jB+j^2A$ and $B$ to $B+jA$. Swapping columns then exchanges $A$ and $C$. The invariant $B^2-AC=K$ is checked at every step. The small square root is verified by checking both integer inequalities, and any failed size guard aborts the run. All unbounded integers use GMP. The [reference implementation](repeated.py) instead recomputes the quadratic coefficients at each step and uses prime-only trial division before the final power check. It too allows a composite base in that last check.

| Maximum $r$ | Maximum $K$ | Bits in the bound on $Y$ | Pell solutions | After parity and size tests | Survivors |
|---:|---:|---:|---:|---:|---:|
| 2 | 40 | 313 | 4,322 | 3,371 | 0 |
| 3 | 213 | 3,783 | 245,390 | 199,449 | 0 |
| 4 | 1,018 | 42,009 | 9,869,974 | 8,099,483 | 0 |

The runs for $r\le2,3$ agree in Python and C++. For the last line only the C++ implementation was run. See the [Python check](../verification/support-python.txt) and the [four-prime run](../verification/prime-support.txt). The counts are for nested searches and should not be added.

**Conclusion.** Any counterexample must be an odd composite with at least five distinct prime factors. If it has exactly five, at least one must be repeated by the previous squarefree computation. Its quotient must be nonsquare. The general conjecture remains open here.
