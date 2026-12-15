# The missing odd value 81 in A110566

This is an integer-arithmetic version of the 3-adic obstruction credited to
[marcusbuffett](https://lefttosolve.com/p/OeisA110566.conjecture).
It refutes [row 114](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/110566.lean).
The original external Lean proof is in [Open Math Agents PR 2986](https://github.com/lefttosolve2/open-math-agents/pull/2986).

Let $D_n=\operatorname{lcm}(1,\ldots,n)$ and
$T_n=\sum_{k=1}^n D_n/k$ for positive $n$. Reducing $H_n=T_n/D_n$
to lowest terms gives $a(n)=\gcd(D_n,T_n)$.

For $n<81$, the least common multiple $D_n$ contains at most three
factors of 3, so $81$ cannot divide $a(n)$. To handle all larger indices
we first verify that $T_n$ is nonzero modulo 81 for $27\le n<81$.
The complete finite check is

```python
from math import lcm

for n in range(27, 81):
    D = lcm(*range(1, n + 1))
    T = sum(D // k for k in range(1, n + 1))
    assert T % 81 != 0
```

For $n\ge81$ put $m=\lfloor n/3\rfloor$. The multiples of 3 up to $n$
have least common multiple $3D_m$. Adding the other integers to this
least common multiple introduces only factors coprime to 3, so
$D_n=3D_m c$ with $3\nmid c$. In $T_n$ each term with $3\nmid k$
is divisible by 81, since $81\mid D_n$. The remaining terms sum to
$cT_m$, giving

$$
T_n\equiv cT_m\pmod{81}.
$$

Now $27\le m<n$ and $c$ is invertible modulo 81. Strong induction shows
$81\nmid T_n$ for every $n\ge27$. Consequently $81\nmid a(n)$ for every
positive $n$. In particular the odd number 81 never occurs. The exponent
bound is sharp because $27\mid a(66)$.
