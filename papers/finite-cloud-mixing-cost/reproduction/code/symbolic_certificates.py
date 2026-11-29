#!/usr/bin/env python3
"""Exact algebra for the specified scalar constructions, not a proof of optimality."""
from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


def main() -> None:
    out = Path(__file__).resolve().parents[1] / "results"
    out.mkdir(parents=True, exist_ok=True)
    a, b, z, t, T = sp.symbols("a b z t T", positive=True, real=True)
    ell = 4 * a - b
    # The assumptions for the tolerance construction are a>0 and 0<=b<=a.
    U_integral = (sp.integrate(sp.exp(z), (z, -a, 0))
                  + sp.integrate(sp.exp(z), (z, -a, a))
                  + sp.integrate(sp.exp(z), (z, b, a))) / ell
    V_integral = (sp.integrate(sp.exp(-z), (z, -a, 0))
                  + sp.integrate(sp.exp(-z), (z, -a, a))
                  + sp.integrate(sp.exp(-z), (z, b, a))) / ell
    U = (2 * sp.exp(a) + 1 - sp.exp(b) - 2 * sp.exp(-a)) / ell
    V = (2 * sp.exp(a) - 1 + sp.exp(-b) - 2 * sp.exp(-a)) / ell
    durations = [a / ell, 2 * a / ell, (a - b) / ell]
    speeds = [-ell, ell, -ell]
    endpoints = [sp.Integer(0)]
    for h, s in zip(durations, speeds):
        endpoints.append(sp.simplify(endpoints[-1] + h * s))

    checks: list[dict] = []

    def check(name: str, expression: sp.Expr) -> None:
        residual = sp.simplify(sp.expand(expression))
        ok = residual == 0
        checks.append({"name": name, "residual": str(residual), "passed": bool(ok)})
        if not ok:
            raise AssertionError(f"{name}: {residual}")

    check("tolerance_U_integral", U_integral - U)
    check("tolerance_V_integral", V_integral - V)
    check("three_durations_sum_one", sum(durations) - 1)
    check("first_endpoint_minus_a", endpoints[1] + a)
    check("second_endpoint_plus_a", endpoints[2] - a)
    check("third_endpoint_b", endpoints[3] - b)
    check("exact_strain_cost", sum(h * s**2 for h, s in zip(durations, speeds)) - ell**2)
    check("U_lower_bound_nonnegative_decomposition",
          ell * U - 2 * sp.sinh(a) - ((sp.exp(a) - sp.exp(b)) + (1 - sp.exp(-a))))
    check("V_lower_bound_nonnegative_decomposition",
          ell * V - 2 * sp.sinh(a) - ((sp.exp(a) - 1) + (sp.exp(-b) - sp.exp(-a))))

    U_free = (sp.exp(a) + 1 - 2 * sp.exp(-a)) / (3 * a)
    V_free = (2 * sp.exp(a) - 1 - sp.exp(-a)) / (3 * a)
    check("free_U_at_b_equals_a", U.subs(b, a) - U_free)
    check("free_V_at_b_equals_a", V.subs(b, a) - V_free)
    check("free_cost_9a_squared", ell.subs(b, a)**2 - 9 * a**2)
    check("free_zero_cost_limit_U", sp.limit(U_free, a, 0, dir="+") - 1)
    check("free_zero_cost_limit_V", sp.limit(V_free, a, 0, dir="+") - 1)
    check("return_U_at_b_equals_zero", U.subs(b, 0) - sp.sinh(a) / a)
    check("return_V_at_b_equals_zero", V.subs(b, 0) - sp.sinh(a) / a)
    check("return_cost_16a_squared", ell.subs(b, 0)**2 - 16 * a**2)
    check("return_zero_cost_limit", sp.limit(sp.sinh(a) / a, a, 0, dir="+") - 1)

    F = sp.diag(sp.exp(-z / 2), sp.exp(z / 2))
    H = sp.diag(sp.exp(z), sp.exp(-z))
    check("fundamental_matrix_determinant", F.det() - 1)
    for i in range(2):
        for j in range(2):
            check(f"pulled_back_matrix_identity_{i}{j}", (F.inv() * F.inv().T - H)[i, j])
    A = sp.diag(-ell / (2 * T), ell / (2 * T))
    check("trace_free_control", sp.trace(A))
    check("physical_strain_cost_normalization", 2 * T**2 * sp.trace(A**2) - ell**2)
    Hdot = sp.diag(ell * sp.exp(z), -ell * sp.exp(-z))
    check("hyperbolic_metric_energy_identity", sp.trace((H.inv() * Hdot)**2) / 2 - ell**2)
    check("true_return_F11", F[0, 0].subs(z, 0) - 1)
    check("true_return_F22", F[1, 1].subs(z, 0) - 1)

    manifest = {
        "kind": "exact_symbolic_construction_checks",
        "scope": "Specific piecewise diagonal paths and normalization identities only.",
        "not_a_full_proof": True,
        "assumptions": ["a > 0", "0 <= b <= a", "ell = 4a-b", "T > 0"],
        "sympy_version": sp.__version__,
        "python_version": platform.python_version(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "count": len(checks),
        "passed": sum(c["passed"] for c in checks),
        "checks": checks,
        "formulas": {"U": str(U), "V": str(V), "energy": str(ell**2),
                     "durations": [str(v) for v in durations],
                     "endpoints": [str(v) for v in endpoints]},
    }
    target = out / "symbolic_results.json"
    target.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"checks": len(checks), "passed": manifest["passed"],
                      "output": str(target)}))


if __name__ == "__main__":
    main()
