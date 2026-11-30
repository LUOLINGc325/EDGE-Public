# Relative-pole checks

The exact input files record the projected rows in the comparable chart, the six physical frame numerators and denominators for each of the four fast faces, and the seven reduced rows for the fast qga Frobenius chart. All exponents and coefficients are given explicitly.

Run the commands from the project root. Install the packages in [requirements.txt](../requirements.txt) and provide Singular for the characteristic-zero standard-basis checks.

```text
python -B reproduction/relative-poles/comparable_euler.py
python -B reproduction/relative-poles/qga_euler_divisor.py
python -B reproduction/relative-poles/qga_zero_euler.py --jet-only
python -B reproduction/relative-poles/qga_zero_euler.py
python -B reproduction/relative-poles/qga_unit_identity.py
python -B reproduction/relative-poles/qga_local_ideal.py
python -B reproduction/relative-poles/qga_nonzero_euler.py
python -B reproduction/relative-poles/qga_high_parameter.py
python -B reproduction/relative-poles/fast_qab_qgb_identity.py
python -B reproduction/relative-poles/verify_direct_ideals.py
```

- [Comparable rows](comparable_projected_rows.json) give the two velocity rows and the monic terminal row, with their variable order and common denominators.
- [Physical frame rows](fast_four_faces_physical.json) give the four sets of six physical polynomials. Each term contains an integer numerator and an exponent vector in the indicated twenty variables. The two velocities are given as numerator-denominator pairs.
- [Comparable Euler check](comparable_euler.py) verifies the comparable divisor and zero-Euler charts using the three coefficient rows.
- [Effective profiles and Euler law](qga_euler_divisor.py) derives the two effective profiles from the full physical frame, proves the Euler law by differentiation and verifies normalized leading terms in the finite and infinite charts.
- [Zero Euler recurrence](qga_zero_euler.py) computes \(E=16xty_*\) through order six, checks the Euler cofactor law and derives \(4E_2=4P-32c-8d-64Q-9G+Gd\). The default run also computes the terminal series to order twelve, solves linearly for \(H\) and reduces in the quadratic \(c\)-module to regenerate all seven [canonical rows](qga_rows.json).
- [Zero Euler ideal](qga_unit_identity.py) specializes the zero Euler law, reduces the six remaining rows against the quadratic and checks the full integer identity. The [index](qga-unit/index.json) defines the format of the 34 coefficient files. The product uses 1,593 nonzero multipliers, 1,660 supported monomials and a positive denominator of 6,658 decimal digits.
- [Local ideal](qga_local_ideal.py) translates the seven exact qga rows to \(c=-1/8,d=-1/2,Q=G=P=0\), verifies the rational linear remainders and obtains rank 18 with determinant 291 modulo 1009 as a check of the local quadratic truncation.
- [Nonzero Euler large-slope branch](qga_nonzero_euler.py) constructs the effective physical rows, eliminates the homogeneous first variation with a degree-17 resultant, tests all 896 negative rational-root candidates, and checks the first-order obstruction modulo 11. The same program checks the three vanishing-center chart formulas and the finite nonzero Euler terminal coefficient for \(p>2\).
- [High-parameter qga check](qga_high_parameter.py) obtains the weighted bounds and checks the finite normal centers using the seven Frobenius rows, exact characteristic-zero coefficients and residues modulo 1009.
- [Fast \(qab,qgb\) membership](fast_qab_qgb_identity.py) checks the original exact cofactors against the [six reduced templates](fast_qab_qgb_templates.json) for each face. The [cofactor data](fast_qab_qgb_certificate.json) record 237 and 137 multiplier terms, respectively. Those identities certify the characteristic-zero membership of primitive \(qH\) in the reduced ideal.
- [Direct ideal checks](verify_direct_ideals.py) call Singular `std(I)` in characteristic zero for the comparable zero chart and the four fast charts. Use a repeated `--chart` option to select `zero`, `qab`, `qgb`, `gab` or `qga`. This is a standard-basis path for the chart ideals. The alternate geometric reductions in the proof apply to the actual algebraic curve.

The [branch data](qga_expected.json) record the coefficient polynomials and rank checks for the additional nonzero Euler, low-boundary and high-parameter charts. [Algorithm notes](algorithms.md) describe the corresponding reductions and the relation between the different exact arithmetic paths.
