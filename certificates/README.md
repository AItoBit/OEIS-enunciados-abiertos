# Reproduction guide

Run the following from this directory. Python checks use Python 3.11 with SymPy 1.14 and mpmath 1.3 with assertions enabled. Use a recent C++ compiler, GMP and OpenMP for the last group. The largest calculations can run for several minutes.

| Rows | Script | Recorded output |
| --- | --- | --- |
| Selected rows through 196 | [additional.py](additional.py) | [Exact arithmetic and polynomial tests](../verification/additional.txt) |
| Selected rows 18–88 | [boundary.py](boundary.py) | [Boundary cases and interval comparisons](../verification/boundary.txt) |
| Selected rows 98–249 | [further.py](further.py) | [Finite checks and diagnostics](../verification/further.txt) |
| Selected rows 27–368 | [companion.py](companion.py) | [Examples alongside arguments](../verification/companion.txt) |
| 84, 127, 147, 153, 224, 343 | Individual scripts below | [Output with row numbers prepended](../verification/individual.txt) |
| 275–277 | [verify_234360.cpp](verify_234360.cpp) | [Totient checks by conjecture number](../verification/totients.txt) |
| 1–90 | [finite_small.py](finite_small.py) | [Selected cases](finite_small.txt) |
| 91–180 | [audit_middle.py](audit_middle.py) | [Selected cases](finite.log) |
| 181–275 | [finite_scan.py](finite_scan.py) | [Selected cases](finite-scan.txt) |
| 278–371 | [check_large.py](check_large.py) | [Selected cases](checks.txt) |
| 165–166 | [probe_xor.cpp](probe_xor.cpp) | [Billion-term check](../verification/xor.txt) |
| 231–233 | [cycles.py](cycles.py) | [352 permutations](../verification/cycles.txt), one row number, size and full cycle per line |
| 257–258 | [power_gap.py](power_gap.py) | [619,938 inputs](../verification/power-gap.txt) |
| 342, 363 | [square_search.cpp](square_search.cpp) | [Intervals checked](../verification/square-search.txt) |
| 343 | [crosscheck_261876.cpp](crosscheck_261876.cpp) | [Sorted and ordered counts](../verification/four-squares.txt) |

```sh
python3 additional.py
python3 boundary.py
python3 further.py
python3 companion.py
python3 finite_small.py
python3 audit_middle.py
python3 finite_scan.py
python3 check_large.py
python3 score.py
python3 check_polygonal_obstruction.py
python3 polygonal_pairs.py ../snapshot/FormalConjectures/OEIS/228425.lean
python3 verify_114137.py
python3 verify_157237.py
python3 verify_261876.py
python3 cycles.py
python3 power_gap.py
c++ -std=c++20 -O3 -fsanitize=undefined probe_xor.cpp -o /tmp/oeis-xor && /tmp/oeis-xor
c++ -std=c++17 -O3 square_search.cpp -o /tmp/oeis-square && /tmp/oeis-square
c++ -std=c++17 -O3 crosscheck_261876.cpp -o /tmp/oeis-orders && /tmp/oeis-orders
c++ -std=c++17 -O3 -fopenmp verify_234360.cpp -lgmpxx -lgmp -o /tmp/oeis-gmp
/tmp/oeis-gmp 4 1 3
```

A finite calculation can disprove a universal claim or prove an existence statement by a witness. Passing an initial segment alone leaves every larger input untested. All references to row numbers use [the original CSV](../snapshot/indice-completo.csv), excluding its header.

The [ledger](../PROGRESS.md) links each declaration to a script and the relevant output lines. Some rows share a computation. Floating-point estimates, interval experiments and probable-prime reports are exploratory. In row 346 the strict increase assertion runs before the output for rows 344 and 345.

## Polygonal pairs

Run `python3 -B encode.py` from this directory and compare the resulting file with [Exclusions.lean](../Proofs/Exclusions.lean) using `cmp Exclusions.lean ../Proofs/Exclusions.lean`. Each certificate encodes the failing sum and a proper divisor for every positive split. Lean checks the certificates against the upstream definitions. The [single-pair proof](../Proofs/PolygonalPairs.lean) isolates the last exclusion at 39.
