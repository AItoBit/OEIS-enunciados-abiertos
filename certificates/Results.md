# Mathematical notes for rows 1–90

The statements refer to the supplied index. These are written arguments and a reproducible finite computation. The references give earlier results and external formalizations. No claim of priority is made.

## 41 · A046969, first conjecture

For a prime $p>3$ with $q=2p-1$ prime, the denominator of $B_{2p}/(2p q)$ in lowest terms equals $12q$. This gives the prime $q$ after division by 12. The following proof uses a power sum to check the two numerator divisibilities.

Write $m=2p=q+1$. The [von Staudt–Clausen theorem](https://dlmf.nist.gov/24.10) says the denominator of $B_m$ is the product of primes $r$ with $r-1\mid m$. The candidates are $2,3,p+1,2p+1$. The third is even and exceeds 2. Since neither $p$ nor $q$ is a multiple of 3, $p\equiv1\pmod3$, so the fourth is composite. Hence $B_m=N/6$ with $\gcd(N,6)=1$.

For $\ell\in\{p,q\}$, let $S=\sum_{a=1}^{\ell-1}a^m$. We work in rationals whose denominator is prime to $\ell$. Faulhaber's identity gives

$$
S=\sum_{j=1}^{m+1}\frac{\binom{m+1}{j}}{m+1} B_{m+1-j}\ell^j
 \equiv \ell B_m \pmod{\ell^2}.
$$

Indeed $m+1$ is a unit at either prime, $B_{m-1}=0$, and each Bernoulli denominator contains at most one factor $\ell$ by von Staudt–Clausen and the values of $B_0,B_1$. Doubling permutes the nonzero residue classes. Replacing $2a$ by its least positive residue and expanding modulo $\ell^2$ yields

$$
(2^m-1)B_m \equiv m 2^{m-1}\sum_{a=(\ell+1)/2}^{\ell-1}a^{m-1} \pmod{\ell}.
$$

At $\ell=p$ the right side is zero and $2^m-1\equiv3$, so $p\mid N$. At $\ell=q$ we have $m-1=q$, and the sum is congruent to $-\sum_{j=1}^{(q-1)/2}j=(1-q^2)/8$. The left coefficient is again 3, and the right side is $1/4$ modulo $q$. Thus $q\nmid N$. Finally $N/p$ is coprime to $12q$, giving the asserted denominator.

[OEIS conjecture](https://oeis.org/A046969) · [Earlier Lean formalization credited to JamesSlash](https://lefttosolve.com/p/OeisA46969.conjecture1) · [External PR](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/553)

## 56–57 · A069191, conditional implication

Fix $n\ge24$. If the rational characteristic polynomial of $M=M(n)$ is irreducible, the alternating eigenvalue order in conjecture 2 follows.

Use one-based indices. Let $D$ be diagonal with alternating signs and $e$ the first coordinate vector. Entries with indices of like parity vanish except at $(1,1)$, since an even prime must equal 2. Hence $M=-DMD+2ee^T$. Put $B=-DMD$. Its eigenvalues are the negatives of the eigenvalues of $M$. The two monic characteristic polynomials are $f(X)$ and $(-1)^n f(-X)$. They are distinct because the traces are 1 and $-1$. As $f$ is irreducible over the rationals, a common root would force $f$ to divide the other monic polynomial of equal degree. Their spectra are disjoint.

Write $\lambda_1\ge\cdots\ge\lambda_n$ for the eigenvalues of $M$ and $\mu_i=-\lambda_{n+1-i}$ for those of $B$. The min–max principle gives $\lambda_i\ge\mu_i$ since $M-B$ is positive semidefinite. For $i<n$, the span of eigenvectors of $B$ indexed from $i$ to $n$ meets $e^\perp$ in dimension at least $n-i$. On this intersection the Rayleigh quotient of $M$ equals that of $B$ and is at most $\mu_i$. Thus $\mu_i\ge\lambda_{i+1}$. Disjoint spectra force every comparison to be strict.

The interleaved list $\lambda_1,-\lambda_n,\lambda_2,-\lambda_{n-1},\ldots,\lambda_n,-\lambda_1$ is strictly decreasing and equals the negation of its reversal. Its first $n$ terms are positive. Removing the alternating signs gives the required permutation of the eigenvalues. The missing step is unconditional irreducibility or, more generally, disjointness of the spectra for all $n\ge24$.

[OEIS entry](https://oeis.org/A069191)

## 71–72 · A079727, reduction to Bala's third congruence

Write $C_k=\binom{2k}{k}$ and $A(u)=\sum_{k=0}^u C_k^3$. For the stated primes $p\equiv3,5,6\pmod7$, use the [registered result on conjecture 3](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000044&version=1), which gives

$$
A((p^2-1)/2)\equiv p^2\pmod{p^4}.
$$

For $(p^2-1)/2<k<p^2$, Legendre's factorial formula has a contribution $\lfloor2k/p^2\rfloor-2\lfloor k/p^2\rfloor=1$ to the valuation of $C_k$ and all other contributions are nonnegative. Cubing kills this entire tail modulo $p^3$. In particular $A(p(p-1))\equiv A(p^2-1)\equiv p^2\pmod{p^3}$, proving conjecture 2.

To include the last term, write $C_{p^2}=2\prod_{i=1}^{p^2-1}(1+p^2/i)$. Pair $i$ with $p^2-i$. The product of each pair equals $1+2p^4/(i(p^2-i))$. For $p\nmid i$ this is 1 modulo $p^4$. For $i=pj$, $1\le j\le(p-1)/2$, it is $1-2p^2/j^2$ modulo $p^3$. If $p>3$, the sum of these inverse squares modulo $p$ is half the sum over all nonzero residues. Inversion permutes those residues and their squares sum to zero by the sum-of-squares formula. Thus $C_{p^2}\equiv2\pmod{p^3}$. For $p=3$ each pair is already 1 modulo 9, which suffices after cubing. In every case $C_{p^2}^3\equiv8\pmod{p^3}$. This proves conjecture 1 using the same registered result.

[OEIS entry](https://oeis.org/A079727) · [Existing upstream PR for conjectures 1 and 2](https://github.com/google-deepmind/formal-conjectures/pull/8761) · [Existing upstream PR for conjecture 4](https://github.com/google-deepmind/formal-conjectures/pull/8790)

## 84 · A092243, first question

The witness is $n=261150$. With $p_0=2$, $p_n=3666581$. Among the $n-1=261149$ comparisons of consecutive gaps there are 126044 rises, 126043 falls and 9062 ties. Therefore $a(n)=1>0$. Run `python3 score.py` with Python 3.10 or later to verify the counts via two integer sieves and two forms of the score. This existential witness is sufficient for row 84. It supplies no eventual bound or infinite family for rows 85–88.

[OEIS entry](https://oeis.org/A092243) · [Earlier Lean verification credited to VinnyMo](https://lefttosolve.com/p/OeisA92243.conjecture1) · [Existing upstream PR](https://github.com/google-deepmind/formal-conjectures/pull/8626)

## 13 · A003022, bounds for 29 marks

A reconstruction of the [known length-623 construction](https://few-shots.ai/problems/p014) gives the following 29 marks.

```text
0 7 11 31 43 53 100 121 144 150 202 220 229 268 284 285
356 371 390 416 430 465 467 528 582 590 595 620 623
```

The following short check reconstructs the list and verifies all 406 positive differences. Its final assertion is sufficient for the upper bound regardless of the construction method.

```python
x, y, z = 1, 0, 0
D = []
for i in range(871):
    if z == 0:
        D.append(166*i % 871)
    x, y, z = z, (x + z) % 29, y
D.sort()
D += [u + 871 for u in D]
marks = [u - D[11] for u in D[11:40]]
assert (len(marks), min(marks), max(marks)) == (29, 0, 623)
assert len({u - v for u in marks for v in marks if u > v}) == 406
```

For a direct lower bound, take increasing marks $0=x_0<\cdots<x_{28}=L$. Let $T$ sum all differences $x_{i+j}-x_i$ for $1\le j\le5$ and $0\le i\le28-j$. The 130 distinct positive differences give $T\ge130\cdot131/2=8515$. Each adjacent gap occurs at most $1+2+3+4+5=15$ times. At each end the outermost four gaps occur 5, 9, 12 and 14 times respectively. Hence $15L-T$ is a weighted sum of eight distinct positive integers, with weights $10,10,6,6,3,3,1,1$. Pairing the largest weights with the smallest possible gaps gives

$$
15L-T\ge10(1+2)+6(3+4)+3(5+6)+(7+8)=120.
$$

Thus $L\ge576$ without using external optimality computations. The [reported optimum 585 for 28 marks](https://oeis.org/A003022) further implies $L\ge587$ by deleting the endpoint whose adjacent gap is larger. The two endpoint gaps must be distinct, so the larger is at least 2. Neither lower bound proves optimality of the displayed ruler.
