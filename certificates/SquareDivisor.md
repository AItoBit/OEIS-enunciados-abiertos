# A160324.1 and the squarefree case

For [row 149](../snapshot/FormalConjectures/OEIS/160324.lean),
[Ranbaixin's registered result](https://palomar-registry.org/entry?id=PALOMAR-2026-12-15-000003&version=1)
covers every $n$ such that $d^2$ divides $6n+1$ for some $d>1$.
The [recorded statement](https://github.com/Ranbaixin/a160324-square-divisors/blob/844d0c67589e03e1e88839d57ec3409f386eb1bb/Challenge.lean)
gives natural numbers $x,y,z$ with

$$
2n+y+2z=2x^2+3y^2+4z^2.
$$

Moving the linear terms and dividing by two gives exactly
$n=x^2+P_5(y)+P_6(z)$. Here $P_5(y)=y^2+y(y-1)/2$ and
$P_6(z)=z^2+z(z-1)$. Each coordinate is at most $\lfloor\sqrt n\rfloor$,
so this witness occurs in the bounded sums defining the archived sequence.
The remaining question is whether every $n$ for which $6n+1$ is squarefree is
represented. The fifth conjecture in the same file has a different quantifier
and is addressed [separately](PolygonalObstruction.md).
