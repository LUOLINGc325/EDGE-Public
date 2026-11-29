#!/usr/bin/env python3
"""Exact rational certificates for catalytic power lifting.

Only Python's standard library is used. No numerical root solver, tolerance,
floating-point feasibility test, or proof-assistant verification is involved.
Run this file from any directory. Its JSON contains every constructed rate and
the exact intended and reconstructed polynomial coefficients in ascending order.

The mathematical statements certified for each listed finite example are:
  * the smallest positive integer q in the prescribed power family;
  * all coarse and fine reversible-channel feasibility inequalities;
  * the complete coefficient identity for -prod(x**q - z_i**q);
  * the split into the two fixed reservoirs with nonnegative finite rates;
  * each prescribed root and its exact nonzero, correctly signed derivative.
The factorization and q>0 identify all positive roots. General theorems are
proved in research/capacity_agent.md; this script is a reproducible supplement.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
from random import Random


def text_fraction(x: F) -> str:
    x = F(x)
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def vector(xs: list[F]) -> list[str]:
    return [text_fraction(x) for x in xs]


def multiply(a: list[F], b: list[F]) -> list[F]:
    out = [F(0) for _ in range(len(a) + len(b) - 1)]
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    out[i + j] += ai * bj
    return out


def evaluate(coefficients: list[F], x: F) -> F:
    value = F(0)
    for coefficient in reversed(coefficients):
        value = value * x + coefficient
    return value


def derivative(coefficients: list[F]) -> list[F]:
    return [F(i) * coefficients[i] for i in range(1, len(coefficients))]


def budgets(a: F, b: F, roots: list[F], q: int) -> tuple[F, F]:
    assert q >= 1
    return sum(((a / z) ** q for z in roots), F(0)), sum(((z / b) ** q for z in roots), F(0))


def is_feasible(a: F, b: F, roots: list[F], q: int) -> bool:
    left, right = budgets(a, b, roots, q)
    return left <= 1 and right <= 1


def least_power(a: F, b: F, roots: list[F]) -> int:
    """Terminating exact search; every base in each budget belongs to (0,1)."""
    assert 0 < a < roots[0] < roots[-1] < b
    lo, hi = 0, 1
    while not is_feasible(a, b, roots, hi):
        lo, hi = hi, 2 * hi
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if is_feasible(a, b, roots, mid):
            hi = mid
        else:
            lo = mid
    assert is_feasible(a, b, roots, hi)
    if hi > 1:
        assert not is_feasible(a, b, roots, hi - 1)
    return hi


def fiber_endpoint(d: list[F], beta: list[F], a: F, b: F, q: int, lower: bool) -> list[F]:
    fine = []
    for dj, bj in zip(d, beta):
        for ell in range(q):
            if lower:
                fine.append(max(bj / b ** (ell + 1), a ** (q - 1 - ell) * dj))
            else:
                fine.append(min(bj / a ** (ell + 1), b ** (q - 1 - ell) * dj))
    return fine


def one_certificate(name: str, a: F, b: F, roots: list[F], clearance_ratio: F | None = None) -> dict:
    n = len(roots)
    assert n >= 3 and n % 2 == 1
    assert all(roots[i] < roots[i + 1] for i in range(n - 1))
    assert a < roots[0] and roots[-1] < b
    if clearance_ratio is not None:
        assert clearance_ratio > 1
        assert all(roots[i + 1] / roots[i] == clearance_ratio for i in range(n - 1))
    q = least_power(a, b, roots)
    # Coarse drift -prod(y-z_i^q), with its original leading coefficient -1.
    coarse_g = [F(-1)]
    for z in roots:
        coarse_g = multiply(coarse_g, [-z ** q, F(1)])
    assert len(coarse_g) == n + 1 and coarse_g[-1] == -1 and coarse_g[0] > 0
    # Saturated-root least traffic from the manuscript's Theorem 8.1.
    coarse_c = [-coarse_g[j + 1] if j % 2 == 0 else F(0) for j in range(n)]
    coarse_alpha = [coarse_g[j] + (coarse_c[j - 1] if j else F(0)) for j in range(n)]
    assert all(x >= 0 for x in coarse_c)
    assert all(a ** q * coarse_c[j] <= coarse_alpha[j] <= b ** q * coarse_c[j] for j in range(n))
    fine_c = fiber_endpoint(coarse_c, coarse_alpha, a, b, q, lower=True)
    degree = n * q
    intended = [F(0) for _ in range(degree + 1)]
    for j, coefficient in enumerate(coarse_g):
        intended[q * j] = coefficient
    # Separately multiply the actual fine factors; this checks the substitution.
    independently_factored = [F(-1)]
    for z in roots:
        factor = [-z ** q] + [F(0)] * (q - 1) + [F(1)]
        independently_factored = multiply(independently_factored, factor)
    assert independently_factored == intended
    fine_alpha = [intended[i] + (fine_c[i - 1] if i else F(0)) for i in range(degree)]
    bath_a = []
    bath_b = []
    reconstructed = [F(0) for _ in range(degree + 1)]
    for i, (ci, alphai) in enumerate(zip(fine_c, fine_alpha)):
        assert ci >= 0 and a * ci <= alphai <= b * ci
        ka = (b * ci - alphai) / (b - a)
        kb = (alphai - a * ci) / (b - a)
        assert ka >= 0 and kb >= 0
        assert ka + kb == ci and a * ka + b * kb == alphai
        assert (ci == 0) == (alphai == 0)
        reconstructed[i] += a * ka + b * kb
        reconstructed[i + 1] -= ka + kb
        bath_a.append(ka)
        bath_b.append(kb)
    assert reconstructed == intended
    assert fine_c[-1] == 1
    assert all(fine_c[q * j + q - 1] == coarse_c[j] for j in range(n))
    root_checks = []
    dp = derivative(intended)
    for i, z in enumerate(roots):
        value = evaluate(intended, z)
        slope = evaluate(dp, z)
        factored_slope = -F(q) * z ** (q - 1)
        for j, other in enumerate(roots):
            if j != i:
                factored_slope *= z ** q - other ** q
        assert value == 0 and slope == factored_slope and slope != 0
        stable = i % 2 == 0
        assert (slope < 0) == stable
        root_checks.append({"root": text_fraction(z), "drift": text_fraction(value), "derivative": text_fraction(slope), "stable": stable})
    left, right = budgets(a, b, roots, q)
    previous = None
    if q > 1:
        old_left, old_right = budgets(a, b, roots, q - 1)
        previous = {"q": q - 1, "left_budget": text_fraction(old_left), "right_budget": text_fraction(old_right), "feasible": False}
    result = {
        "name": name,
        "reservoirs": {"a": text_fraction(a), "b": text_fraction(b), "ratio": text_fraction(b / a)},
        "roots": vector(roots),
        "stable_roots": vector(roots[::2]),
        "number_of_stable_roots": (n + 1) // 2,
        "number_of_positive_roots": n,
        "q": q,
        "polynomial_degree": degree,
        "maximal_catalytic_order": degree - 1,
        "q_minimal_in_this_power_family": True,
        "minimality_reason": "Both budget sums strictly decrease because every positive summand has base strictly below one; q is feasible and q-1 (if positive) is infeasible.",
        "left_budget": text_fraction(left),
        "right_budget": text_fraction(right),
        "previous_power": previous,
        "leading_coefficient": "-1",
        "coarse_polynomial_coefficients_ascending": vector(coarse_g),
        "coarse_least_reverse_coefficients": vector(coarse_c),
        "coarse_forward_coefficients": vector(coarse_alpha),
        "fine_reverse_coefficients": vector(fine_c),
        "fine_forward_coefficients": vector(fine_alpha),
        "bath_a_reverse_coefficients": vector(bath_a),
        "bath_b_reverse_coefficients": vector(bath_b),
        "bath_a_forward_coefficients": vector([a * k for k in bath_a]),
        "bath_b_forward_coefficients": vector([b * k for k in bath_b]),
        "intended_polynomial_coefficients_ascending": vector(intended),
        "reconstructed_polynomial_coefficients_ascending": vector(reconstructed),
        "root_and_stability_checks": root_checks,
        "all_positive_roots_accounted_for": True,
        "positive_root_completeness_reason": "Exact identity -prod_i(x^q-z_i^q), q a positive integer, z_i distinct positive rationals; each factor has exactly one positive root, z_i.",
        "all_coefficient_identities_exact": True,
        "all_channel_inequalities_exact": True,
        "both_reservoir_splits_nonnegative": True,
        "occupied_bath_channels": sum(x > 0 for x in bath_a) + sum(x > 0 for x in bath_b),
        "absent_bath_channels_allowed": True,
        "ratio_below_27_over_2": b / a < F(27, 2),
        "scope": "Finite exact example and minimal q within the power family; no claim of smallest catalytic order among all drifts, optimal barriers, or Lean verification."
    }
    if clearance_ratio is not None:
        result["consecutive_root_ratio"] = text_fraction(clearance_ratio)
        result["all_consecutive_root_ratios_exact"] = True
        result["unrestricted_affinity_infimum_ratio"] = text_fraction(clearance_ratio ** (n - 1))
        assert b / a > clearance_ratio ** (n - 1)
    return result


def exact_fiber_sweep() -> dict:
    """Reproduce the 1,440 endpoint checks cited in the author research note."""
    rng = Random(9074)
    a, b = F(2, 3), F(5, 2)
    checked = 0
    for q in range(1, 7):
        for degree in range(1, 7):
            for _ in range(20):
                d = [F(rng.randint(0, 10), rng.randint(1, 10)) for _ in range(degree)]
                d[-1] = F(rng.randint(1, 10), rng.randint(1, 10))
                beta = [dj * (a ** q + (b ** q - a ** q) * F(rng.randint(0, 100), 100)) for dj in d]
                g = [beta[j] - (d[j - 1] if j else F(0)) for j in range(degree)] + [-d[-1]]
                for lower in (True, False):
                    fine = fiber_endpoint(d, beta, a, b, q, lower)
                    for i, ci in enumerate(fine):
                        alphai = (g[i // q] if i % q == 0 else F(0)) + (fine[i - 1] if i else F(0))
                        assert a * ci <= alphai <= b * ci
                    assert fine[-1] == d[-1]
                    assert all(fine[q * j + q - 1] == d[j] for j in range(degree))
                    checked += 1
    assert checked == 1440
    return {"seed": 9074, "q_range": [1, 6], "coarse_degree_range": [1, 6], "samples_per_pair": 20, "endpoints_per_sample": 2, "exact_endpoint_realizations_checked": checked, "result": "pass", "scope": "Author-side finite algebra check; not the general proof or an independent review."}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[1] / "results" / "power_lift_certificate.json")
    args = parser.parse_args()
    cases = [
        one_certificate("three_stable_states_ratio_2", F(1), F(2), [F(6, 5), F(7, 5), F(3, 2), F(8, 5), F(9, 5)]),
        one_certificate("three_stable_states_ratio_6_over_5", F(1), F(6, 5), [F(21, 20), F(43, 40), F(11, 10), F(9, 8), F(23, 20)]),
        one_certificate("fixed_geometric_clearance_ratio_11_over_10", F(1), F(2), [F(7, 5) * F(11, 10) ** i for i in range(-2, 3)], F(11, 10)),
    ]
    sweep = exact_fiber_sweep()
    report = {
        "schema": "thermodynamic-power-lift-fraction-certificate-v1",
        "arithmetic": "Python standard-library fractions.Fraction; all asserted mathematical comparisons are exact",
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "polynomial_order": "ascending coefficients",
        "fraction_encoding": "exact integer or numerator/denominator string",
        "root_factorization": "-product_i (x^q-z_i^q)",
        "cases": cases,
        "block_fiber_sweep": sweep,
        "all_checks_passed": True,
        "external_peer_review": False,
        "proof_assistant_verified": False,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"result": "pass", "output": str(args.output), "bytes": args.output.stat().st_size, "cases": [{"name": c["name"], "q": c["q"], "maximal_catalytic_order": c["maximal_catalytic_order"], "stable_roots": c["stable_roots"], "ratio": c["reservoirs"]["ratio"]} for c in cases], "exact_fiber_endpoints_checked": sweep["exact_endpoint_realizations_checked"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
