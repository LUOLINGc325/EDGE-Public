"""Finite exact identities and floating-point checks for the coupled modes.

The exact checks cover coordinate, Gibbs, and first-order identities. The
numerical branch solves are diagnostic examples, not a universal proof or
validated interval certification of a finite positive-t solution.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import root
import sympy as sp


def diag(seq):
    return sp.diag(*seq)


def is_zero(a):
    return all(sp.cancel(x) == 0 for x in a)


def example(k: int, complete: bool):
    theta = [sp.Rational(i + 1, 4 * k + 1) for i in range(k)]
    tau = 1 / (2 * sum(1 / (1 + t * t) for t in theta))
    alpha = sp.Matrix([tau * (1 + t) / (1 + t * t) for t in theta])
    beta = sp.Matrix([tau * (1 - t) / (1 + t * t) for t in theta])
    m = alpha + beta
    d = sp.Matrix([a * a / tau - a for a in alpha])
    h = sp.Matrix([d[i] / alpha[i] for i in range(k)])
    nu0 = h.copy()
    L = sp.zeros(k)
    edges = []
    for i in range(k):
        for j in range(i + 1, k):
            if complete or j == i + 1:
                b = sp.Rational(1, 10 * (i + j + 2))
                L[i, i] += b
                L[j, j] += b
                L[i, j] -= b
                L[j, i] -= b
                edges.append((i, j, b))
    M = diag(m)
    T = diag([beta[i] / m[i] for i in range(k)])
    A00 = M.inv() * L
    A01 = M.inv() * L * T
    A10 = diag(alpha).inv() * L
    A11 = diag(alpha).inv() * L * T
    D0 = diag(nu0)
    Y0 = -D0.inv() * A10
    w = sp.Matrix([h[i] / nu0[i] ** 2 for i in range(k)])
    q = M.inv() * L * w
    nuprime = sp.Matrix([(q[i] - q[k - 1]) / w[i] for i in range(k)])
    Yprime = -D0.inv() * (
        diag(nuprime) * Y0 + A11 * Y0 - Y0 * A00
    )
    J = L[:k - 1, :k - 1] * diag(list(w)[:k - 1])
    checks = {
        "total_probability_one": sp.cancel(sum(m) - 1) == 0,
        "gibbs_normalizer": sp.cancel(sum(x * x for x in list(alpha) + list(beta)) - tau) == 0,
        "pairwise_gibbs_balance": is_zero(sp.Matrix([
            alpha[i] ** 2 + beta[i] ** 2 - tau * m[i] for i in range(k)
        ])),
        "negative_leaf_deviation": is_zero(sp.Matrix([
            beta[i] ** 2 / tau - beta[i] + d[i] for i in range(k)
        ])),
        "all_probabilities_distinct": len(set(list(alpha) + list(beta))) == 2 * k,
        "positive_target_and_rates": all(d[i] > 0 and d[i] < beta[i] and nu0[i] > 0 for i in range(k)),
        "core_target_amplitudes_distinct": len(set(h)) == k,
        "zero_order_riccati": is_zero(D0 * Y0 + A10),
        "zero_order_cancellation": is_zero(Y0.T * d),
        "constant_in_slow_graph": is_zero(Y0 * sp.ones(k, 1)),
        "grounded_jacobian_positive": J.det() > 0,
        "first_order_riccati": is_zero(D0 * Yprime + diag(nuprime) * Y0 + A11 * Y0 - Y0 * A00),
        "first_order_cancellation": is_zero(Yprime.T * d),
        "fixed_last_rate": nuprime[k - 1] == 0,
    }
    assert all(checks.values()), checks
    f = lambda x: np.asarray(x, dtype=float)
    a, b, masses, dd = [f(v).reshape(-1) for v in (alpha, beta, m, d)]
    hh = f(h).reshape(-1)
    blocks = [f(v) for v in (A00, A01, A10, A11)]
    B00, B01, B10, B11 = blocks
    start_y = f(Y0)
    start_nu = f(nu0).reshape(-1)
    nu_prime = f(nuprime).reshape(-1)
    y_prime = f(Yprime)
    rhs_scale = max(np.linalg.norm(B10), 1.0)
    d_scale = np.linalg.norm(dd)
    pi = np.concatenate([a, b])
    delta = np.concatenate([dd, -dd])
    gt = delta / np.sqrt(pi)
    gamma = 2 * a * b / masses
    Gh = float(np.dot(gamma, hh))
    bstar = float(np.min(hh) / Gh)
    mu_max = float(np.linalg.eigvalsh(np.diag(masses ** -0.5) @ f(L) @ np.diag(masses ** -0.5))[-1])
    rows = []
    for t in (0.01, 0.003, 0.001, 0.0003, 0.0001):
        def equations(x):
            Y = x[:k * k].reshape(k, k)
            nu = np.concatenate([x[k * k:], start_nu[-1:]])
            residual = np.diag(nu) @ Y + B10 + t * (B11 @ Y - Y @ B00) - t * t * Y @ B01 @ Y
            cancel = (Y.T @ dd)[:k - 1]
            return np.concatenate([residual.reshape(-1) / rhs_scale, cancel / d_scale])

        start = np.concatenate([(start_y + t * y_prime).reshape(-1), (start_nu + t * nu_prime)[:k - 1]])
        solved = root(equations, start, tol=1e-11)
        Y = solved.x[:k * k].reshape(k, k)
        nu = np.concatenate([solved.x[k * k:], start_nu[-1:]])
        residual = float(np.linalg.norm(equations(solved.x), ord=np.inf))
        assert residual < 1e-9 and np.min(nu) > 0
        private_c = a * b * nu / masses
        Lfull = np.zeros((2 * k, 2 * k))
        conductances = []
        for i in range(k):
            conductances.append((i, k + i, float(private_c[i])))
        for i, j, ce in edges:
            conductances.append((i, j, t * float(ce)))
        for i, j, ce in conductances:
            Lfull[i, i] += ce
            Lfull[j, j] += ce
            Lfull[i, j] -= ce
            Lfull[j, i] -= ce
        Hsym = np.diag(pi ** -0.5) @ Lfull @ np.diag(pi ** -0.5)
        evals, evecs = np.linalg.eigh(Hsym)
        leakage = float(np.linalg.norm(evecs[:, :k].T @ gt) / np.linalg.norm(gt))
        scalar_fit = float(gt @ Hsym @ gt / (gt @ gt))
        not_eigen_residual = float(np.linalg.norm(Hsym @ gt - scalar_fit * gt) / np.linalg.norm(gt))
        activity = 2 * sum(c for _, _, c in conductances)
        assert evals[k - 1] > 0 and evals[k] > evals[k - 1]
        assert leakage < 1e-9 and not_eigen_residual > 1e-4
        rows.append({
            "t": t,
            "solver_reported_success": bool(solved.success),
            "scaled_system_infinity_residual": residual,
            "private_pair_rates": [float(x) for x in nu],
            "smallest_fast_rate": float(evals[k]),
            "largest_slow_rate": float(evals[k - 1]),
            "spectral_ratio": float(evals[k] / evals[k - 1]),
            "relative_slow_leakage": leakage,
            "target_single_eigenvector_residual": not_eigen_residual,
            "activity": float(activity),
            "unit_activity_fast_rate": float(evals[k] / activity),
            "predicted_unit_activity_fast_limit": bstar,
            "relative_fast_limit_error": float(abs(evals[k] / activity / bstar - 1)),
            "ratio_times_t": float(t * evals[k] / evals[k - 1]),
            "predicted_ratio_times_t_limit": float(np.min(hh) / mu_max),
        })
    return {
        "k": k,
        "core_graph": "complete" if complete else "path",
        "theta": [str(x) for x in theta],
        "tau": str(tau),
        "alpha": [str(x) for x in alpha],
        "beta": [str(x) for x in beta],
        "d": [str(x) for x in d],
        "exact_checks": {key: bool(val) for key, val in checks.items()},
        "grounded_jacobian_determinant": str(J.det()),
        "rate_derivative": [str(x) for x in nuprime],
        "finite_numeric_diagnostics": rows,
    }


def main():
    examples = [example(3, False), example(4, False), example(4, True), example(5, False)]
    data = {
        "exact_scope": "rational Gibbs, coordinate, grounded-Jacobian and first-order implicit identities in four examples",
        "floating_scope": "20 coupled polynomial branch solves and independent symmetric eigendecompositions",
        "versions": {"numpy": np.__version__, "scipy": scipy.__version__, "sympy": sp.__version__},
        "exact_check_count": sum(len(e["exact_checks"]) for e in examples),
        "numeric_case_count": sum(len(e["finite_numeric_diagnostics"]) for e in examples),
        "all_exact_checks_passed": all(all(e["exact_checks"].values()) for e in examples),
        "max_scaled_system_residual": max(r["scaled_system_infinity_residual"] for e in examples for r in e["finite_numeric_diagnostics"]),
        "max_relative_slow_leakage": max(r["relative_slow_leakage"] for e in examples for r in e["finite_numeric_diagnostics"]),
        "examples": examples,
    }
    path = Path(__file__).with_name("multimode_diagnostics.json")
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: v for k, v in data.items() if k != "examples"}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
