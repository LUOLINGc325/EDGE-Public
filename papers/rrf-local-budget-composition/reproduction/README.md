# Exact-arithmetic reproduction

The scripts check the displayed algebraic identities and examples in Parts M, A and B of the [manuscript](../paper.en.md).

Run the fixed-clock certificate with Node.js 18 or later from this directory.

~~~sh
node fixed-clock-certificate.js
~~~

[Coefficient tables](curvature-coefficients.json) give every nonzero integer coefficient in the three positive expansions in Part M.10. The script prints the term counts and SHA-256 values, as well as the exact division and multiplication checks.

The Python checks use SymPy. Run the following commands from this directory with Python 3.

~~~sh
python verify_local_exact.py
python structural/verify_structural_identities.py
python structural/certify_piecewise_counterexample.py
python structural/certify_smoothing_box.py
~~~

The local calculation prints the exact frequency-domain identities and stability example in Part B. The three structural calculations write the corresponding JSON files next to the scripts, including the all-rate and smoothing certificates for Part A.
