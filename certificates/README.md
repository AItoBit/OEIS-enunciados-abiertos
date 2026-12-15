# Reproduction guide

Run the following from this directory. Python checks use Python 3.11 and SymPy 1.14 with assertions enabled. Use a recent C++ compiler, GMP and OpenMP for the last group. The largest calculations can run for several minutes.

| Rows | Script | Recorded output |
| --- | --- | --- |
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
