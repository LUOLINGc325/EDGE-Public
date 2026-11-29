"""Independent numerical diagnostics for the scalar compound identity.

The universal proof is in DERIVATION.md. These finite checks are not a proof.
Requires numpy and scipy. Writes an auditable JSON report next to the script.
"""
from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm, solve_continuous_lyapunov
from scipy.optimize import brentq


def exterior_compound(matrix: np.ndarray):
    """Use the exterior definition, independently of the transition list."""
    n = len(matrix)
    pairs = list(itertools.combinations(range(n), 2))
    where = {pair: k for k, pair in enumerate(pairs)}
    result = np.zeros((len(pairs), len(pairs)))
    for col, (i, j) in enumerate(pairs):
        for k in range(n):
            if k != j:
                pair = tuple(sorted((k, j)))
                sign = 1 if k < j else -1
                result[where[pair], col] += sign * matrix[k, i]
            if i != k:
                pair = tuple(sorted((i, k)))
                sign = 1 if i < k else -1
                result[where[pair], col] += sign * matrix[k, j]
    return result, where


def critical_gain(rates: np.ndarray):
    """First negative-feedback imaginary-axis crossing, used only for samples."""
    target = lambda w: float(np.arctan(w / rates).sum() - math.pi)
    upper = float(max(rates))
    while target(upper) <= 0:
        upper *= 2
    frequency = brentq(target, 0, upper, xtol=1e-13)
    return float(np.sqrt(rates**2 + frequency**2).prod())


def run_case(rates: np.ndarray, fraction: float):
    n = len(rates)
    gain = fraction * critical_gain(rates)
    matrix = -np.diag(rates)
    for k in range(n - 1):
        matrix[k + 1, k] = 1
    matrix[0, -1] = -gain
    comp, where = exterior_compound(matrix)
    offdiag = comp - np.diag(np.diag(comp))
    assert offdiag.min() >= 0
    spectral_margin = -float(np.linalg.eigvals(matrix).real.max())
    compound_margin = -float(np.linalg.eigvals(comp).real.max())
    assert spectral_margin > 0 and compound_margin > 0

    source = np.zeros(len(comp))
    source[where[(0, 1)]] = 1
    response = np.linalg.solve(-comp, source)
    u_compound = gain * float(response[where[(1, n - 1)]])

    def integrand(w):
        s = 1j * w
        r = np.prod(s + rates[2:])
        d = (s + rates[0]) * (s + rates[1]) * r + gain
        return 2 * gain / math.pi * w * r.imag / abs(d)**2

    u_frequency, quadrature_error = quad(
        integrand, 0, np.inf, epsabs=2e-11, epsrel=2e-11, limit=500
    )

    # Independent time-domain moment route: x_2'=row_2(A) x, input at e_1.
    diffusion = np.zeros_like(matrix)
    diffusion[0, 0] = 2
    gramian = solve_continuous_lyapunov(matrix, -diffusion)
    derivative_row = matrix[1, :]
    j2 = float(derivative_row @ gramian @ derivative_row)
    u_moment = (rates[0] + rates[1]) * j2 - 1

    # Direct Wronskian and compound semigroup check at one nonzero time.
    t = 0.7
    column = expm(matrix * t)[:, 0]
    derivative = matrix @ column
    wronskian = column[1] * derivative[-1] - column[-1] * derivative[1]
    wedge_entry = expm(comp * t)[where[(1, n - 1)], where[(0, 1)]]

    a, b = float(rates[0]), float(rates[1])
    alpha = 0.0
    for split in range(2, n):
        first = np.prod(a + rates[1 : split + 1])
        second = np.prod(b + rates[split:])
        alpha += 1 / (first * second)
    if abs(a - b) > 1e-12:
        alpha_closed = (
            1 / np.prod(a + rates[2:]) - 1 / np.prod(b + rates[2:])
        ) / (b*b - a*a)
    else:
        alpha_closed = float(np.sum(1 / (a + rates[2:]))) / (
            2 * a * np.prod(a + rates[2:])
        )
    lam = max(rates[i] + rates[j] for i in range(n) for j in range(i + 1, n))
    uniform_lower = (n - 2) * gain / lam**n
    path_lower = gain * alpha

    error_frequency = abs(u_compound - u_frequency)
    error_moment = abs(u_compound - u_moment)
    scale = max(1.0, abs(u_compound))
    assert error_frequency < 2e-8 * scale
    assert error_moment < 2e-8 * scale
    assert abs(wronskian - wedge_entry) < 2e-10
    assert abs(alpha - alpha_closed) < 2e-10 * max(1.0, abs(alpha))
    assert u_compound + 1e-10 >= path_lower >= uniform_lower - 1e-10

    return {
        "n": n,
        "rates": rates.tolist(),
        "gain_fraction_of_first_crossing": fraction,
        "K": gain,
        "spectral_margin": spectral_margin,
        "compound_margin": compound_margin,
        "u_compound": u_compound,
        "u_frequency": u_frequency,
        "frequency_quadrature_error_estimate": quadrature_error,
        "u_independent_lyapunov_moment": u_moment,
        "absolute_frequency_error": error_frequency,
        "absolute_moment_error": error_moment,
        "wronskian_at_t_0_7": float(wronskian),
        "compound_entry_at_t_0_7": float(wedge_entry),
        "alpha_path_sum": float(alpha),
        "alpha_closed_formula": float(alpha_closed),
        "path_lower_bound": float(path_lower),
        "uniform_lower_bound": float(uniform_lower),
    }


def main():
    cases = []
    for n in [3, 4, 5, 6, 7, 9, 12]:
        patterns = [
            np.ones(n),
            np.array([0.7 + ((3 * k + n) % 9) / 10 for k in range(n)]),
        ]
        for rates in patterns:
            for fraction in [0.05, 0.6]:
                cases.append(run_case(rates, fraction))
    report = {
        "status": "pass",
        "purpose": "independent finite diagnostics, not a universal proof",
        "normalization": "whole real frequency axis with 1/pi; Q=2d",
        "case_count": len(cases),
        "max_absolute_frequency_error": max(c["absolute_frequency_error"] for c in cases),
        "max_absolute_moment_error": max(c["absolute_moment_error"] for c in cases),
        "cases": cases,
    }
    output = Path(__file__).with_name("compound_diagnostics.json")
    output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({k: v for k, v in report.items() if k != "cases"}, indent=2))


if __name__ == "__main__":
    main()
