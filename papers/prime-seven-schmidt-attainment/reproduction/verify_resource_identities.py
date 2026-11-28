"""Exact symbolic checks for the smaller-outlier resource profile.

This checks polynomial identities only; the global optimization theorem is
proved in NEGATIVE_OUTLIER_THEOREM.md. No numerical optimization or floating
point arithmetic enters these checks.
"""
from pathlib import Path
import json
import sympy as sp


def main():
    r, d, z = sp.symbols("r d z")
    delta = r - 1
    numerator = (
        delta**8 + 8 * delta**7 + 28 * delta**6 + 56 * delta**5
        + (58 + 12 * d) * delta**4 + 56 * d * delta**3
        + 28 * d**2 * delta**2 + 8 * d**3 * delta + d**4
    )
    denominator_base = r**2 + d - 1
    derivative_numerator = sp.expand(
        sp.diff(numerator, r) * denominator_base - 8 * r * numerator
    )
    proposed_factorization = (
        8 * (d - 1) * (r - 1) * ((r - 1)**2 - d)
        * ((d - 3)**2 + (5 * d - 13) * r + d * r**2 + 3 * r**3 + r**4)
    )
    assert sp.expand(derivative_numerator - proposed_factorization) == 0
    endpoint_numerator = (d - 1) * (d**3 - 7 * d**2 + 21 * d - 23)
    assert sp.expand(numerator.subs(r, 0) - endpoint_numerator) == 0
    endpoint_fourth_moment = sp.cancel(numerator.subs(r, 0) / (d - 1)**4)
    assert endpoint_fourth_moment.subs(d, 5) == sp.Rational(1, 2)
    assert endpoint_fourth_moment.subs(d, 7) == sp.Rational(31, 54)
    entropy_series = sp.series(-sp.log(endpoint_fourth_moment.subs(d, 1 / z)), z, 0, 4)
    assert sp.expand(entropy_series.removeO() - 4 * z - 2 * z**2 + sp.Rational(32, 3) * z**3) == 0
    result = {
        "purpose": "Exact algebraic consequences of the proved one-smaller-outlier optimum",
        "derivative_factorization_passed": True,
        "endpoint_factorization_passed": True,
        "endpoint_fourth_moments": {"d5": "1/2", "d7": "31/54"},
        "entropy_asymptotic": "4/d + 2/d^2 - 32/(3*d^3) + O(d^-4)",
        "uses_floating_point": False,
        "sympy_version": sp.__version__,
    }
    text = json.dumps(result, indent=2) + "\n"
    (Path(__file__).resolve().parent / "resource_identities_exact.json").write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
