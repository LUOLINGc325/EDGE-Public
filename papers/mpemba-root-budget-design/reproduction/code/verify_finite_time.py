#!/usr/bin/env python3
"""Exact checks and non-certified numerical diagnostics for finite_time.md.

Run from any directory with Python, SymPy and NumPy. The output is written to
../results/finite_time_checks.json. Rational/algebraic checks are assertions;
floating-point data illustrate the proved asymptotic and are not certificates.
No random sampling, network access, or external writes are performed.
"""

from pathlib import Path
import json
import math

import numpy as np
import sympy as sp


def main():
    Q = sp.Rational
    pi = sp.Matrix([Q(2, 15), Q(8, 15), Q(4, 15), Q(1, 15)])
    energies = [2, 0, 1, 3]
    f = sp.Matrix([-Q(17, 10), -Q(9, 50), Q(24, 25), 1])
    c = [Q(17, 114), Q(242, 855), Q(5, 3)]
    L = sp.zeros(4)
    for i, ci in enumerate(c):
        L[i, i + 1] = ci / pi[i]
        L[i + 1, i] = ci / pi[i + 1]
    for i in range(4):
        L[i, i] = -sum(L[i, j] for j in range(4) if j != i)
    one = sp.ones(4, 1)
    V = sum(pi[i] * f[i] ** 2 for i in range(4))
    z, x = sp.symbols("z x")
    overlap_numerator = sum(f[i] * z ** energies[i] for i in range(4))
    expected_numerator = (z - Q(1, 2)) * (z - Q(3, 5)) ** 2
    characteristic = sp.factor((-L).charpoly(x).as_expr())
    expected_characteristic = x * (x - 1) * (
        23104 * x ** 2 - 767980 * x + 1285625
    ) / 23104
    pstar = sp.Matrix([Q(45, 272), Q(125, 272), Q(75, 272), Q(27, 272)])
    g = sp.Matrix([pstar[i] / pi[i] - 1 for i in range(4)])
    unknown_u = sp.Matrix(sp.symbols("u0:4"))
    solution = sp.solve(
        list((-L - sp.eye(4)) * unknown_u - g)
        + [(pi.T * unknown_u)[0],
           sum(pi[i] * f[i] * unknown_u[i] for i in range(4))],
        list(unknown_u),
    )
    u = unknown_u.subs(solution)
    D = [sp.simplify(-c[i] * (f[i + 1] - f[i])
                     * (u[i + 1] - u[i]) / sp.sqrt(V)) for i in range(3)]
    k = [sp.factor(c[i] * (f[i + 1] - f[i]) ** 2 / V) for i in range(3)]
    ratios = [sp.simplify(abs(D[i]) / k[i]) for i in range(3)]
    R = ratios[2]
    directed_rates = [L[i, j] for i in range(4) for j in range(4)
                      if i != j and L[i, j] > 0]
    exact_checks = {
        "row_sums_zero": L * one == sp.zeros(4, 1),
        "stationary_pi": pi.T * L == sp.zeros(1, 4),
        "detailed_balance": sp.diag(*pi) * L == L.T * sp.diag(*pi),
        "gap_function_mean_zero": (pi.T * f)[0] == 0,
        "gap_function_eigenvalue_one": L * f == -f,
        "gap_function_strictly_increasing": all(f[i + 1] > f[i] for i in range(3)),
        "gap_function_variance": V == Q(4469, 6250),
        "double_strong_root_factorization": sp.expand(overlap_numerator - expected_numerator) == 0,
        "characteristic_factorization": sp.expand(characteristic - expected_characteristic) == 0,
        "strong_state_mean_zero": (pi.T * g)[0] == 0,
        "strong_state_slow_orthogonality": sum(pi[i] * f[i] * g[i] for i in range(4)) == 0,
        "reduced_resolvent_equation": (-L - sp.eye(4)) * u == g,
        "resolvent_mean_zero": (pi.T * u)[0] == 0,
        "resolvent_slow_orthogonality": sum(pi[i] * f[i] * u[i] for i in range(4)) == 0,
        "common_scaling_sensitivity_zero": sp.simplify(sum(D)) == 0,
        "gap_derivatives_sum_to_gap": sum(k) == 1,
        "third_edge_maximizes_ratio": all(sp.simplify(R - ri) >= 0 for ri in ratios),
        "minimum_directed_rate": min(directed_rates) == Q(85, 304),
        "maximum_directed_rate": max(directed_rates) == 25,
        "normalized_minimum_rate": min(directed_rates) / max(directed_rates) == Q(17, 1520),
    }
    exact_checks = {name: bool(value) for name, value in exact_checks.items()}
    assert all(exact_checks.values()), exact_checks

    pi_n = np.array(pi, dtype=float).ravel()
    c_n = np.array(c, dtype=float)
    f_n = np.array(f, dtype=float).ravel() / math.sqrt(float(V))
    g_n = np.array(g, dtype=float).ravel()
    y_n = np.sqrt(pi_n) * g_n
    h2_n = np.sqrt(pi_n) * f_n
    D_n = np.array(D, dtype=float)
    k_n = np.array(k, dtype=float)

    def spectrum(relative_errors):
        conductances = c_n * (1 + np.asarray(relative_errors, dtype=float))
        S = np.zeros((4, 4))
        for i, ci in enumerate(conductances):
            b = np.zeros(4)
            b[i] = 1 / math.sqrt(pi_n[i])
            b[i + 1] = -1 / math.sqrt(pi_n[i + 1])
            S += ci * np.outer(b, b)
        eigenvalues, vectors = np.linalg.eigh(S)
        if vectors[:, 1] @ h2_n < 0:
            vectors[:, 1] *= -1
        return eigenvalues, vectors

    nominal_evals, nominal_vectors = spectrum([0, 0, 0])
    step = 1e-5
    derivative_diagnostics = []
    for i in range(3):
        xi_plus = np.zeros(3)
        xi_minus = np.zeros(3)
        xi_plus[i] = step
        xi_minus[i] = -step
        _, plus_vectors = spectrum(xi_plus)
        _, minus_vectors = spectrum(xi_minus)
        centered = (y_n @ plus_vectors[:, 1] - y_n @ minus_vectors[:, 1]) / (2 * step)
        derivative_diagnostics.append({
            "edge_one_based": i + 1,
            "exact_derivative_float": float(D_n[i]),
            "central_finite_difference": float(centered),
            "absolute_discrepancy": float(abs(centered - D_n[i])),
        })

    zeta = 0.2
    mu = 1 - zeta
    predicted_prefactor = float(R) / ((1 - zeta) * math.e)
    asymptotic_diagnostics = []
    edge = 2
    for t in [1000, 5000, 10000, 50000, 100000, 1000000]:
        xi = np.full(3, -zeta)
        v = 1 / (k_n[edge] * t)
        xi[edge] += v
        assert -zeta <= xi[edge] <= zeta
        eigenvalues, vectors = spectrum(xi)
        coefficients = vectors.T @ y_n
        # Skip the exactly zero equilibrium coefficient. Scale before exponentiation.
        scaled_norm = float(t * np.linalg.norm(
            coefficients[1:] * np.exp(-(eigenvalues[1:] - mu) * t)
        ))
        asymptotic_diagnostics.append({
            "time": t,
            "kinetic_errors": xi.tolist(),
            "corner_offset_on_third_edge": float(v),
            "scaled_norm_t_exp_mu_t": scaled_norm,
            "proved_global_supremum_limit": predicted_prefactor,
            "ratio_to_proved_limit": scaled_norm / predicted_prefactor,
        })

    norm_g = float(math.sqrt(sum(float(pi[i] * g[i] ** 2) for i in range(4))))
    lower_kappa = (4 * nominal_evals[1] * pi_n[0] * pi_n[-1]
                   * norm_g / (nominal_evals[-1] - nominal_evals[1]))
    output = {
        "scope": "Exact algebraic verification and illustrative numerical diagnostics; not a numerical proof of minimax optimality.",
        "exact_checks": exact_checks,
        "exact_data": {
            "energies": energies,
            "pi": [str(value) for value in pi],
            "f_unnormalized": [str(value) for value in f],
            "conductances": [str(value) for value in c],
            "generator": [[str(L[i, j]) for j in range(4)] for i in range(4)],
            "strong_state": [str(value) for value in pstar],
            "variance_f": str(V),
            "overlap_numerator": str(sp.factor(overlap_numerator)),
            "characteristic_polynomial": str(characteristic),
            "u_reduced_resolvent_in_function_coordinates": [str(value) for value in u],
            "D_relative_conductance_derivatives": [str(value) for value in D],
            "k_gap_derivatives": [str(value) for value in k],
            "abs_D_over_k": [str(value) for value in ratios],
            "R": str(R),
        },
        "numeric_diagnostics": {
            "nominal_eigenvalues": nominal_evals.tolist(),
            "strong_state_norm": norm_g,
            "absolute_alpha3": float(abs(nominal_vectors[:, 2] @ y_n)),
            "kappa": float(np.abs(D_n).sum()),
            "theorem_FT2_lower_bound_kappa": float(lower_kappa),
            "R": float(R),
            "finite_difference_step": step,
            "sensitivity_comparison": derivative_diagnostics,
            "fixed_zeta": zeta,
            "prefactor_note": "Each row is one admissible constant generator. The theorem proves the global supremum has the same limit; these rows alone supply only a lower-bound diagnostic.",
            "fixed_zeta_prefactor_sequence": asymptotic_diagnostics,
        },
        "runtime_versions": {"numpy": np.__version__, "sympy": sp.__version__},
    }
    destination = Path(__file__).resolve().parents[1] / "results" / "finite_time_checks.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({
        "output": str(destination),
        "exact_checks_passed": sum(exact_checks.values()),
        "exact_checks_total": len(exact_checks),
        "max_derivative_discrepancy": max(row["absolute_discrepancy"] for row in derivative_diagnostics),
        "final_prefactor_ratio": asymptotic_diagnostics[-1]["ratio_to_proved_limit"],
        "R": str(R),
    }, indent=2))


if __name__ == "__main__":
    main()
