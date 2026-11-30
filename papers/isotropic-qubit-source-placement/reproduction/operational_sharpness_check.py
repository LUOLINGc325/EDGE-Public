#!/usr/bin/env python3
"""Reproduce the sharp source-placement family at 100-digit precision.

These are diagnostic checks, not computer-assisted proofs. The proof, including
global branch selection and uniform Taylor remainders, is in operational_attack.md.
Requires sympy and mpmath. Run from any directory; results are saved beside script.
"""

from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp
import sympy as sp


def symbolic_identities() -> dict[str, bool]:
    A, C, e, t, d = sp.symbols("A C e t d", positive=True)
    a, b = 1 - A * e / 2, A * e / 2
    alpha, beta = 1 - e, e - C * e**2
    k2 = (1 - A * e) ** 2 * e * (1 - e + C * e**2)
    u0, u1 = a * beta, b * (1 - beta)
    v0, v1 = b * (1 - alpha), a * alpha
    A0, A1, B0, B1 = u0 + v0, u1 + v1, u0 - v0, u1 - v1

    def eq(left, right):
        return sp.factor(left - right) == 0

    scaled_rad = sp.cancel(((B0 + B1 * e * t) ** 2 + 4 * k2 * e * t) / e**2)
    rad_first = sp.expand(scaled_rad).coeff(e, 1)
    derived_h = rad_first / (2 * (1 + t)) + C + t
    h = 2 * C * t / (1 + t) - A * (1 + t)
    neg_first = sp.expand(((d * e**2 + a * alpha) * (d * e**2 + a * beta)) / e)
    neg_second = sp.expand(((d * e**2 + b * (1 - beta)) * (d * e**2 + b * (1 - alpha))) / e**3)
    checks = {
        "A0_exact": eq(A0, e - C * e**2 + A * C * e**3 / 2),
        "A1_exact": eq(A1, 1 - e + A * C * e**3 / 2),
        "B0_exact": eq(B0, e - (C + A) * e**2 + A * C * e**3 / 2),
        "B1_exact": eq(B1, -1 + (1 + A) * e - A * e**2 + A * C * e**3 / 2),
        "endpoint_det_leading": eq(sp.expand(k2 - A0 * A1).coeff(e, 2), C - 2 * A),
        "concavity_leading": eq(sp.expand(k2 + B0 * B1).coeff(e, 2), C),
        "x1_radical_square": eq((B0 + B1) ** 2 + 4 * k2, (1 - A * e) ** 2 * (1 + C * e**2) ** 2),
        "x1_value": eq((1 - A * e) * (1 + C * e**2) - A0 - A1, -A * e + 2 * C * e**2 - 2 * A * C * e**3),
        "scaled_radical_constant": eq(scaled_rad.subs(e, 0), (1 + t) ** 2),
        "processed_h": eq(derived_h, h),
        "processed_h_derivative": eq(sp.diff(h, t), 2 * C / (1 + t) ** 2 - A),
        "neg_first_constant": eq(neg_first.coeff(e, 0), 1),
        "neg_first_linear": eq(neg_first.coeff(e, 1), d - A - 1 - C),
        "neg_second_constant": eq(neg_second.coeff(e, 0), A * (A + 2 * d) / 4),
        "k_squared_linear": eq(sp.expand(k2 / e).coeff(e, 1), -1 - 2 * A),
    }
    assert all(checks.values()), checks
    return checks


def bisect_increasing(function, lo, hi, iterations=360):
    assert function(lo) <= 0 <= function(hi)
    for _ in range(iterations):
        mid = (lo + hi) / 2
        if function(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def quadratic_minimum(c0, c1, c2):
    values = [c0, c0 + c1 + c2]
    if c2 > 0:
        vertex = -c1 / (2 * c2)
        if 0 < vertex < 1:
            values.append(c0 + c1 * vertex + c2 * vertex**2)
    return min(values)


def evaluate(A_text, C_text, epsilon_text, slack_text="0"):
    A, C, e = map(mp.mpf, (A_text, C_text, epsilon_text))
    q, alpha, beta = 1 - A * e, 1 - e, e - C * e**2
    slack = mp.mpf(slack_text)
    kappa2 = (1 - alpha) * (1 - beta) - slack * e**3
    assert 0 < q < 1 and 0 < alpha < 1 and 0 < beta < 1 and kappa2 > 0
    assert (1 - alpha) * (1 - beta) - kappa2 >= 0
    a, b, k = (1 + q) / 2, (1 - q) / 2, q * mp.sqrt(kappa2)
    u0, u1, v0, v1 = a * beta, b * (1 - beta), b * (1 - alpha), a * alpha
    A0, A1, B0, B1 = u0 + v0, u1 + v1, u0 - v0, u1 - v1
    assert k**2 + B0 * B1 > 0

    def branch(x, reverse=False):
        aa, bb, cc, dd = (B1, B0, A1, A0) if reverse else (B0, B1, A0, A1)
        return mp.sqrt((aa + bb * x) ** 2 + 4 * k**2 * x) - cc - dd * x

    def branch_derivative(x, reverse=False):
        aa, bb, _, dd = (B1, B0, A1, A0) if reverse else (B0, B1, A0, A1)
        return (bb * (aa + bb * x) + 2 * k**2) / mp.sqrt((aa + bb * x) ** 2 + 4 * k**2 * x) - dd

    def branch_maximum(reverse):
        points = [mp.mpf(0), mp.mpf(1)]
        if branch_derivative(0, reverse) > 0 > branch_derivative(1, reverse):
            points.append(bisect_increasing(lambda x: -branch_derivative(x, reverse), mp.mpf(0), mp.mpf(1)))
        return max((branch(x, reverse), x) for x in points)

    g0max, xstar = branch_maximum(False)
    g1max, _ = branch_maximum(True)
    deltaM = max(mp.mpf(0), g0max, g1max) / 4
    determinant = k**2 - A0 * A1
    assert determinant > 0
    deltaE = determinant / (mp.sqrt((A0 - A1) ** 2 + 4 * k**2) + A0 + A1)
    nE = determinant / (A0 + A1 + 2 * k)
    n_function = lambda n: mp.sqrt((n + a * alpha) * (n + a * beta)) + mp.sqrt((n + b * (1 - beta)) * (n + b * (1 - alpha))) - k
    nM = bisect_increasing(n_function, mp.mpf(0), mp.mpf("0.5"))
    assert deltaM > 0 and nM > 0 and 0 < xstar < 1 and g1max < 0
    assert deltaE / deltaM < 2 and nE / nM < 2

    # Independent finite quadratic-positivity evaluation of baseline P19b/P19c.
    def minimum_certificate(eta):
        minima = []
        for uu0, uu1, vv0, vv1 in ((u0, u1, v0, v1), (u1, u0, v1, v0)):
            c0 = (uu0 + 2 * eta) * (vv0 + 2 * eta)
            c1 = uu1 * (vv0 + 2 * eta) + vv1 * (uu0 + 2 * eta) - k**2
            c2 = uu1 * vv1
            minima.append(quadratic_minimum(c0, c1, c2))
        return min(minima)

    upper_min = minimum_certificate(deltaM * (1 + mp.mpf("1e-25")))
    lower_min = minimum_certificate(deltaM * (1 - mp.mpf("1e-25")))
    assert upper_min > 0 > lower_min
    dstar = C - mp.sqrt(2 * A * C)
    ratio_limit = 1 + mp.sqrt(2 * A / C)
    tstar = mp.sqrt(2 * C / A) - 1
    raw = {
        "A": A, "C": C, "epsilon": e, "CP_slack_coefficient": slack, "q": q, "alpha": alpha, "beta": beta,
        "kappa_squared": kappa2, "delta_endpoint": deltaE, "delta_midpoint": deltaM,
        "negativity_endpoint": nE, "negativity_midpoint": nM,
        "delta_ratio": deltaE / deltaM, "negativity_ratio": nE / nM,
        "common_ratio_limit": ratio_limit,
        "delta_endpoint_scaled": deltaE / e**2,
        "delta_endpoint_scaled_limit": (C - 2 * A) / 2,
        "delta_midpoint_scaled": deltaM / e**2,
        "delta_midpoint_scaled_limit": dstar / 2,
        "negativity_endpoint_scaled": nE / e**2,
        "negativity_endpoint_scaled_limit": C - 2 * A,
        "negativity_midpoint_scaled": nM / e**2,
        "negativity_midpoint_scaled_limit": dstar,
        "x_over_epsilon": xstar / e, "x_over_epsilon_limit": tstar,
        "reverse_branch_maximum": g1max,
        "quadratic_certificate_upper_min": upper_min,
        "quadratic_certificate_lower_min": lower_min,
        "negativity_root_residual": n_function(nM),
    }
    return {key: mp.nstr(value, 45) for key, value in raw.items()}


def main():
    mp.mp.dps = 100
    symbolic = symbolic_identities()
    inputs = [("1", C, e) for C in ("3", "2.25", "2.01", "2.0001") for e in ("1e-3", "1e-7", "1e-11")]
    inputs.append(("1", "2.000001", "1e-14"))
    inputs.extend([("1", "2.01", "1e-7", "1"), ("1", "2.000001", "1e-14", "1")])
    rows = [evaluate(*parameters) for parameters in inputs]
    result = {
        "status": "diagnostic checks passed; mathematical proof is in operational_attack.md",
        "decimal_precision": mp.mp.dps,
        "symbolic_identities": symbolic,
        "data": rows,
        "limitations": "High precision floating point is not rigorous interval arithmetic; no numerical output replaces the analytic proof.",
    }
    print(json.dumps(result, indent=2))
    print(f"Exact symbolic identities: {sum(symbolic.values())}/{len(symbolic)}")
    print(f"Finite branch, quadratic upper/lower and negativity root checks: {len(rows)}/{len(rows)}")
    print("C             epsilon       CP slack       delta ratio     negativity ratio   common limit")
    for row in rows:
        print("  ".join(f"{mp.nstr(mp.mpf(row[key]), 12):>15}" for key in ("C", "epsilon", "CP_slack_coefficient", "delta_ratio", "negativity_ratio", "common_ratio_limit")))


if __name__ == "__main__":
    main()
