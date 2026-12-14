# Reproducing the finite inequalities

Use Python 3 with `python-flint` for the variational integer matrices, and a C++20 compiler with OpenMP and signed 128-bit integers. The reference run used Python 3.12 and python-flint 0.9.0. Run from this directory with assertions enabled.

```sh
python3 -m pip install python-flint==0.9.0
g++ -O3 -std=c++20 -fopenmp thermal.cpp -o thermal
python3 -B weights.py | OMP_NUM_THREADS=4 ./thermal > thermal.new
cmp thermal.txt thermal.new
python3 -B verify.py thermal.new
python3 -B trial.py > trial.new
cmp trial.txt trial.new
```

Both comparisons should be silent. The thermal output has one line for each of 6, 8 and 10 sites, giving the size, representative count and three scaled squared norms in the order of Table 1. The checker verifies all nine enclosures and rational inequalities. The last line of the trial output should read `floor(-10^12 U/V) 1401482105173`.

The fixed-point program is specialized to the 193 integers emitted by `weights.py`. Its overflow estimates in Section 2.2 apply only to that prescribed stream. Use the commands above without substituting arbitrary input. To verify just the scalar inequalities from the supplied integers, run `python3 -B verify.py` with the Python standard library.
