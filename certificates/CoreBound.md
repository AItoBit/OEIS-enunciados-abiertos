# A063880 · An exact search up to $10^{30}$

For [rows 48 and 49](../PROGRESS.md), a number $n$ is a term when it is positive and $\sigma(n)=2\sigma^*(n)$. Here $\sigma^*$ denotes the sum of the unitary divisors. The [factorization argument](A063880.md) reduces both declarations to the question of whether every term is divisible by 108.

**Bounded result.** For $1\le n\le 10^{30}$ the solutions are exactly
$$
n=108s,\qquad s\ \text{squarefree},\qquad \gcd(s,6)=1.
$$
In particular 108 is the only primitive solution in this interval. More generally, the same classification applies whenever the product of the repeated prime powers of $n$ is at most $10^{30}$, regardless of the size of its squarefree part.

This is a computer-assisted integer argument. It does not settle either unbounded conjecture and has not been formalized in Lean.

## Reduction and parity

Deleting primes of exponent one preserves the quotient $\sigma/\sigma^*$. Call the remaining product the core. It is determined by the exponent $a=0$ or $a\ge 2$ at 2 and a list of $r$ increasing odd primes with exponents $e_i\ge2$. Each prime power contributes
$$
F(p,e)=\frac{p^{e+1}-1}{(p-1)(p^e+1)}.
$$
A core with no odd primes has quotient less than 2. At 2 the factor has 2-adic valuation zero. For odd $p$ the valuation is $\nu_2(e+1)-1$. For even $e$ this follows from $p^e+1\equiv2\pmod4$ and the odd numerator sum. For odd $e$ divide the geometric sum into factors by repeated differences of squares, as in the [valuation argument](A063880.md). Hence a necessary condition is
$$
\sum_{i=1}^{r}\nu_2(e_i+1)=r+1.
$$

## Bounding the remaining size

For a valuation $j\ge0$, the least allowed exponent with $\nu_2(e+1)=j$ is
$$
g(0)=2,\quad g(1)=5,\quad g(j)=2^j-1\quad(j\ge2).
$$
For $k$ remaining odd primes and remaining valuation $v$, the minimum exponent sum is
$$
S(1,v)=g(v),\qquad S(k,v)=\min_{0\le j\le v} (g(j)+S(k-1,v-j)).
$$
If the next prime is at least $p$, the remaining prime powers contribute at least $p^{S(k,v)}$ to the core. In small ranges the default program also uses the stronger minimum of $\prod_{i=0}^{k-1}(p+2i)^{g(j_i)}$ over the same valuation allocations. Values above the search bound may be capped at the bound plus one.

An alternative run omits the stronger minimum and uses this formula for $S$.

* For $v\le 2k$, take $2k+\lfloor v/2\rfloor+3(v\bmod 2)$. In fact $g(j)\ge 2+j/2$ with at least $5/2$ additional cost for odd $j$. For odd $v$ at least one $j$ must be odd. Equality is attained using valuations 0 and 2, with a single valuation 1 when $v$ is odd.
* For $v>2k$, write $v=tk+h$, $0\le h<k$. The answer is $(k+h)2^t-k$. Each $g(j)\ge 2^j-1$. Balancing any two exponents $j$ differing by at least two decreases the sum of powers of two. The minimum uses $k-h$ valuations $t$ and $h$ valuations $t+1$, all at least two.

## Exhaustiveness

The [verifier](core_bound.py) tries each possible $r$ until the square of the product of the first $r$ odd integers starting at 3 exceeds the bound. It separately tries the odd core and every $2^a\le10^{30}$ with $a\ge2$. The remaining valuation starts at $r+1$.

At any prefix with product $N$ and quotient $L=A/B<2$, let $p$ be the next odd prime. There are $k\ge1$ primes left, including $p$. The inequalities
$$
1+\frac1{p+1}< F(p,2)\le F(p,e)<\frac p{p-1}
$$
force $p>L/(2-L)-1$ and $L(p/(p-1))^k>2$. Thus the loop starts at an odd number at least $\lfloor A/(2B-A)\rfloor$ above the previous prime. Once the upper inequality fails, or the minimum size exceeds the bound, larger bases are also impossible. The loop tests primality by trial division, deferring it for the last base until a possible equality is found.

Exponents are tried from 2 upwards. The size and quotient increase strictly with the exponent, so exceeding either allowed maximum terminates that loop. Every surviving choice subtracts its exact valuation from $v$. A final equality is accepted only with the required valuation. The program fails unless the set of core solutions is exactly $\{108\}$. Restoring the deleted primes proves the displayed bounded result in both directions.

## Reproduction

Run both commands from this directory using Python 3.

```sh
python3 core_bound.py 30
python3 core_bound.py 30 --formula
```

The [dynamic program](core_bound.txt) and the [closed formula](core_formula.txt) use the same search with different pruning. Their terminal counts agree for each value of $r$, totalling 1,771,606 tests. These are counts of exponent checks after pruning, not counts of all integers through the bound.
