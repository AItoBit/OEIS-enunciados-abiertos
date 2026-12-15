# Two-generator representation checks

The proof for row 145 uses explicit small representations by 5 and 8.
A separate arithmetic control compared a bounded search with the least
nonnegative solution of a congruence. These controls are outside the 371
declarations. They test an algorithmic choice only.

For coprime positive $a,b$ and $n\ge0$, compute $y_0=nb^{-1}\bmod a$.
Then $n=ax+by$ with $x,y\ge0$ if and only if $by_0\le n$, because every
feasible $y$ is $y_0+ja$ with $j\ge0$. For $a=1$ the residue is 0.
The baseline tries successive $y$ up to the [budget](protocol.txt).
Both procedures abstain outside the specified domain.

| Measure | Bounded scan | Least residue |
|---|---:|---:|
| Exact decisions out of 35 valid cases | 23 | 35 |
| Correct abstentions outside the domain | 4 | 4 |
| Wrong decisions | 0 | 0 |
| Candidate values of y examined | 1,078 | 35 |

The [reference labels](controls.json) were computed by an independent
dynamic program before running the comparison. The [observations](observations.json)
include per-case timings in nanoseconds. Timings are machine dependent.
The paired audit found 12 gains and no regressions. Use the least-residue
test in the next search on two coprime generators. The result gives no
performance guarantee on other families or on the Collatz estimate itself.

To reproduce from this directory, run the following with assertions enabled.

```sh
python3 freeze.py | diff -u controls.json -
python3 compare.py > /tmp/representation-test.json
```

The expected SHA-256 of the control file is
`f82ea646ea5f8ab297e81faf506a1cff564e2a81d67081b6b8f45bd9a3535f54`.
