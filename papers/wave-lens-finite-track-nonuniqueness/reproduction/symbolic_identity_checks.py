"""Exact algebra diagnostics for quadratic_continuum_endpoint.md.

These checks do not prove the entire-function, density, or physical existence
arguments, which are established in the accompanying written proof.
"""

import json
from pathlib import Path

import sympy as sp


def main():
    r, eps, b, c, a1, a2, y = sp.symbols(
        "r eps b c a1 a2 y", nonzero=True, real=True
    )

    def f(a, x):
        return x - a * (eps * x * x + b * x + c)

    def center(a):
        return (1 - a * b) / (2 * a * eps)

    checks = {}
    for a, name in ((a1, "first"), (a2, "second")):
        checks[name + "_reflection"] = (
            sp.simplify(f(a, 2 * center(a) - r) - f(a, r)) == 0
        )
        checks[name + "_vertical_real"] = (
            sp.simplify(f(a, center(a) + sp.I * y) - f(a, center(a)) - a * eps * y * y)
            == 0
        )
    checks["period"] = (
        sp.simplify(2 * (center(a2) - center(a1)) - (1 / a2 - 1 / a1) / eps) == 0
    )
    z, h = sp.symbols("z h", nonzero=True, real=True)
    expansion = sp.series((sp.exp(-sp.I * z * h) - 1) / (-sp.I * z), h, 0, 4).removeO()
    checks["normalized_second_order"] = (
        sp.simplify(expansion.coeff(h, 2) + sp.I * z / 2) == 0
    )
    checks["normalized_third_order"] = (
        sp.simplify(expansion.coeff(h, 3) + z * z / 6) == 0
    )

    result = {
        "scope": "Seven exact algebraic identities only; not a proof of analytic density or continuum estimates.",
        "sympy_version": sp.__version__,
        "checks": checks,
        "passed": all(checks.values()),
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    (Path(__file__).resolve().parent / "continuous_band_symbolic.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    assert result["passed"]


if __name__ == "__main__":
    main()
