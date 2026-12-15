# A000224 · Two restrictions on a counterexample

**Written argument with a finite integer calculation.** This addresses [row 4](../snapshot/FormalConjectures/OEIS/224.lean#L65). It does not settle the conjecture. The exact enumeration below is reproducible in Python. There is no Lean verification of this argument here. No claim of novelty is made.

Let $a(n)$ count distinct squares modulo $n$, including zero. For $n>1$ consider

$$
a(n)(a(n)-1)\mid n^2-1.
$$

For odd primes $p$, the nonzero squares have exactly two square roots, so $a(p)=(p+1)/2$ and the quotient is 4. Every even $n>1$ is excluded by parity. We show that an odd composite satisfying this divisibility must have at least two distinct prime divisors. If it is squarefree it must have at least six.

## Prime powers

For odd $p$ and $e\ge2$,
$$
a(p^e)=(p^e-p^{e-1})/2+a(p^{e-2}).
$$

Each square of a unit has two roots since $p$ cannot divide both the sum and the difference of two unit roots of the same value. The other squares are $p^2$ times the squares modulo $p^{e-2}$, including zero. Starting at $a(1)=1$ and $a(p)=(p+1)/2$, induction gives

$$
2(p+1)a(p^e)=p^{e+1}+
\begin{cases}
p+2 & e\text{ even},\\
2p+1 & e\text{ odd}.
\end{cases}
$$

For even $e\ge2$ the factor $a(p^e)-1$ is divisible by $p$. For odd $e\ge3$, squaring the identity modulo $a(p^e)$ and using the proposed divisibility would force
$a(p^e)\mid (2p+1)^2-p^2=3p^2+4p+1$. The first term of the recurrence alone exceeds this number for $e\ge5$ or for $e=3$ and $p\ge11$. In the three remaining cases $p=3,5,7$ the numbers $11,53,151$ fail to divide $40,96,176$, respectively.

## A finite bound for squarefree numbers

Suppose $n=p_1\cdots p_r$ with $3\le p_1<\cdots<p_r$ odd primes and $r\ge2$. The Chinese remainder theorem gives $a(n)=\prod_i(p_i+1)/2^r$. In particular $2a(n)-1<n$ since combining two odd factors $u,v>1$ gives $(u+1)(v+1)<2(uv+1)$. Write $K=(n^2-1)/(a(n)(a(n)-1))$. Then $K>4$.

Let $U$ be the product of the first $r-t$ primes, $A=a(U)$, $q=p_{r-t+1}$, $1\le t\le r$, and $L=(2^t U/A)^2$. We have

$$
L(q/(q+1))^{2t}\le (n/a(n))^2 < K < L .
$$

Indeed $n^2>a(n)$ gives the middle inequality. For the upper bound put $V=n/U$. Then $a(n)-AV/2^t=A(\prod_{p\mid V}(p+1)-V)/2^t\ge1$. For $t=1$ this uses $A\ge2$. For $t\ge2$ the difference in parentheses is at least $4^t-3^t\ge2^t$. Thus both $a(n)$ and $a(n)-1$ are at least $AV/2^t$. This proves the claimed upper bound and gives $K<4^r$ at $U=1$.

If $K$ is an integer then $L-K\ge1/A^2$. By Bernoulli's inequality,
$$
1/A^2 \le L-K < 2tL/(q+1).
$$
Hence $q<2t(2^tU)^2$. Begin with $U=1$ and successively replace $U$ by $2t U (2^t U)^2$ for $t=r,r-1,\ldots,1$. The result $B_r$ bounds $n$ and $2a(n)-1$. These bounds increase with $r$.

## Enumerating the candidates

The divisibility implies the generalized Pell equation
$$
X^2-KY^2=4-K,\qquad X=2n,\quad Y=2a(n)-1 .
$$
We enumerate all positive solutions for $5\le K<4^5$ and $Y\le B_5$. When $K=w^2$, the two positive factors of $K-4=(wY-X)(wY+X)$ give $Y\le K-4$.

For nonsquare $K$ choose consecutive continued fraction convergents $u/v,p/q$ to $\sqrt K$ with $v\le Y<q$. They have determinant of absolute value 1, so $(X,Y)=h(u,v)+b(p,q)$ for integers $h,b$. The standard convergent error bound gives
$$
|b|=|vX-uY|\le v|X-\sqrt K Y|+Y|v\sqrt K-u|
<\sqrt K+1
$$
because $|X-\sqrt K Y|=(K-4)/(X+\sqrt K Y)<\sqrt K/Y$ and $|v\sqrt K-u|<1/q$.
For each such $b$ substitute into the equation. Set $D=u^2-Kv^2$, $E=up-Kvq$. The determinant identity yields
$$
(Dh+Eb)^2=K b^2 + D(4-K).
$$
Taking both integer square roots and enforcing integrality of $h$ yields the complete list. The code checks the determinant, equation and denominator range.

To test a possible $r$, start with $m=n$ and $H=2^r a(n)$. They would be the product of the primes and the product of their successors. If $t>2$ primes remain, their least prime $p$ satisfies
$m/H\ge (p/(p+1))^t>1-t/(p+1)$. Try each prime larger than the preceding prime up to $\lfloor tH/(H-m)\rfloor$ with $p^t<m$, $p\mid m$ and $p+1\mid H$. Divide by these factors and continue. For the last two primes their sum would be $H-m-1$ and product $m$. The program tests the quadratic discriminant and root order. Even allowing composite roots at this last step leaves no candidate.

## Result and limitations

[Exact script](square_count.py) · [Recorded output](../verification/square-count.txt) · [Cross-checks](cross_checks.py)

For $2\le r\le5$ the enumeration found 348,365 positive Pell solutions before parity and size filters. None survived the product tests. Direct enumeration for every $K$ in the search and $Y\le10000$ also agreed with the continued fraction algorithm. The restrictions leave odd squarefree products of six or more primes and odd numbers with at least two prime divisors and a repeated factor.
