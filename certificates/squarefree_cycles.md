# Fixed points of A245211 with squarefree argument

For [A245211](https://oeis.org/A245211), let $a(n)$ be the sum of $d\tau(d)$ over proper positive divisors $d$ of $n$. Here $\tau$ counts positive divisors.

**Result.** Among squarefree positive integers with at most 104 distinct prime factors, the only fixed point is 21. The same holds for squarefree numbers with any even number of prime factors. There is no upper bound on the sizes of those primes. The proof combines the reduction below with exact finite computation for the odd counts. This leaves nonsquarefree integers and arbitrarily large odd counts unresolved.

## The product condition and the even case

Write $P$ for the prime factors, $k=|P|$. Expanding over subsets shows that a squarefree $n$ is a fixed point precisely when
$$
\prod_{p\in P}(2p+1)=(2^k+1)n.
$$
Indeed, the product is the sum over all divisors, and the term for $n$ equals $2^kn$. If $k\ge 3$, every $p\in P$ exceeds $2^{k-1}$, since the divisor $n/p$ contributes $2^{k-1}n/p$ and there are other positive terms.

For even $k\ge4$, the right side is nonzero modulo 3. Thus no $p$ is 1 modulo 3, and none is 0 by the bound just proved. Every $2p+1$ is then congruent to $p$, so the left side equals $n$ modulo 3 while the right side equals $2n$, a contradiction.

## Every solution gives one directed cycle

Take $k\ge2$. Draw an arrow $p\to r$ when $r\in P$ divides $2p+1$. The product condition gives each vertex a predecessor, so some directed cycle exists. For any cycle of $j$ distinct vertices, the product of $(2p+1)/p$ over those vertices is an integer strictly above $2^j$. If $j<k$, the remaining factors are all greater than 2. Thus the product on the cycle would be less than
$$
(2^k+1)/2^{k-j}<2^j+1,
$$
which is impossible. The cycle therefore spans $P$.

Start it at its smallest prime $p_1$, write $p_{k+1}=p_1$, and put $q_i=(2p_i+1)/p_{i+1}$, $Q_0=1$, $Q_j=q_1\cdots q_j$. All $q_i$ are positive odd integers and $Q_k=2^k+1$. For $1\le j<k$ the same strict bound on a partial product, together with $p_{j+1}\ge p_1$, gives
$$
Q_j\le Q_j p_{j+1}/p_1<2^j+1.
$$
Oddness gives $Q_j<2^j$. In particular $q_1=1$. Iterating $Q_j p_{j+1}=2Q_{j-1}p_j+Q_{j-1}$ around the full cycle gives
$$
p_1=\sum_{i=1}^{k} 2^{k-i}Q_{i-1}\ge2^k-1.
$$
At $k=2$ this forces $q_1=1,q_2=5,p_1=3,p_2=7$, and $a(21)=1+6+14=21$. Neither 1 nor any prime is a fixed point.

## Exact elimination for odd k

Run `python3 squarefree_cycles.py` with `multipliers.json` in the same directory. The supplied output is `squarefree_cycles.txt`. Only the Python standard library is needed.

1. The input file contains factorizations of $2^k+1$ and recursive Lucas primality certificates. For a claimed prime $p>2$ the verifier checks the complete factorization of $p-1$, a modular power $g^{p-1}=1$ modulo $p$, and coprimality of $g^{(p-1)/q}-1$ with $p$ for every prime $q\mid p-1$. Modulo any prime divisor of $p$, the order of $g$ must then equal $p-1$, forcing that divisor to be $p$ itself.
2. Enumerate multiplicative decompositions by choosing any divisor $q_j$ of $(2^k+1)/Q_{j-1}$ subject to the prefix inequality, using the full remaining quotient at the final step.
3. For each tested small prime $r<2^k-1$ all $p_i$ are nonzero modulo $r$. Propagate the possible nonzero residues through $2p_i+1=q_i p_{i+1}$. A zero multiplier modulo $r$ permits any nonzero successor precisely if the current set contains $(r-1)/2$. For $r=3$, $q_1=1$ forces $p_1\equiv2$ and the same value at the end. Treating the moduli independently can keep spurious lists but cannot discard a valid one.
4. For surviving lists reconstruct $p_1$ from the sum and each next $p_i$ from the recurrence. Reject improper division, repeated or smaller entries, failure to close, and composites. Compositeness uses only explicit proper divisors or failed Fermat congruences. No probable-prime test is used to reject a list. A passing list would raise an error requiring further inspection.

No lists survive. The calculation concerns the squarefree case only. The Lean module for this problem addresses the product identity, the divisor bound and the even case. Its scope excludes the computational cycle search.

## Further infinite exclusions

For any odd $k\ge3$, $3\mid 2^k+1$. If all prime divisors of $2^k+1$ other than 3 are 1 modulo 3, then the transition starting at $p_1\equiv2$ preserves residue 2 until a multiplier divisible by 3, which is impossible. In particular this rules out every $k=3^t$ for $t\ge1$. Indeed the order of 2 modulo any prime $r\ne3$ dividing $2^{3^t}+1$ divides $2\cdot3^t$ but does not divide $3^t$ and cannot be 2, forcing $3\mid r-1$.

Another excluded case, suggested by the independent reviewer, is odd $k\ge5$ for which $R=(2^k+1)/3$ is prime. Starting at $p_1\equiv2\pmod3$, multipliers equal to 1 preserve this residue. The first nonunit multiplier therefore cannot be divisible by 3. It must equal $R$. As $R>2^{k-2}$, the prefix bound forces its position to be at least $k-1$, and the multiplier 3 still needs a place. This leaves only
$$
q_1=\cdots=q_{k-2}=1,\qquad q_{k-1}=R,\qquad q_k=3.
$$
The formula for $p_1$ yields $p_1=2^k-2+R$. Thus
$$
p_{k-1}=2^{k-2}(p_1+1)-1=(2^{k+1}+3)\frac{2^{k-1}-1}{3}.
$$
The second factor is integral because $k$ is odd, and both factors exceed 1. This contradicts primality. The argument does not require infinitely many such primes $R$.
