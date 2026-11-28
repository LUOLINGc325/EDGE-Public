# Finite rational checks for Appendix A

`finite_certifier.py` and `risk_price.py` implement the finite rational constructions in Appendix A. The example input file is `finite_examples.json`. Core calculations use Python's standard-library `fractions.Fraction`; no floating-point optimizer constructs the exact output.

From the directory containing this folder, run:

```sh
python reproduction/finite_certifier.py --self-test --output results/appendix_a_self_test.json
python reproduction/finite_certifier.py --demo --output results/appendix_a_certificates.json
python reproduction/risk_price.py --demo --output results/appendix_a_risk_prices.json
```

A user-supplied input has exactly the keys `p`, `q`, `E`, and `L`:

```json
{"p":["1/2","1/2"],"q":["1/4","3/4"],"E":["1/2","3/2"],"L":["2","4"]}
```

Entries are integers or rational strings. Null and alternative probabilities are strictly positive and sum to one. The finite loss menu is nonempty and positive. The canonical envelope lies between zero and the menu maximum; unsafe inputs are identified separately. Use `--input example.json --output certificate.json` with either script.

The first script checks the finite J/O/G conditions and returns exact risk/power certificates for its improvements. The second computes the minimum-risk envelope by endpoint splitting and quantile overlap, then an admissible majorant by rational interpolation. Its final output is checked again against the finite classification.

For independent numerical comparison of the full-menu risk price, `code/independent_price_lp.py` solves a finite-state linear program over continuous competitors. Its results are diagnostics. These finite computations do not replace the general-space and arbitrary-menu analytic proofs.
