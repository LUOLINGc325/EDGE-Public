#!/usr/bin/env python3
"""Independent k=ell=1 integral diagnostic for endpoint coefficients.

This is high-precision floating-point evidence, not interval arithmetic and
not a proof of any general-budget theorem.  The closed scalar contact
equations are evaluated directly, without a discretized multicapacity flow.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import mpmath as mp


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--digits", type=int, default=80)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    if args.digits < 50:
        parser.error("At least 50 digits are required for this diagnostic.")
    mp.mp.dps = args.digits

    def rho(c: mp.mpf, r: mp.mpf) -> mp.mpf:
        return 1 - c + c * (r + 1) * mp.exp(-r)

    def horizon(c: mp.mpf) -> mp.mpf:
        return mp.quad(lambda r: c * mp.exp(-r) / rho(c, r), [0, 1, 4, mp.inf])

    lo, hi = mp.mpf("0.7"), mp.mpf("0.8")
    assert horizon(lo) < 1 < horizon(hi)
    for _ in range(4 * args.digits):
        mid = (lo + hi) / 2
        if horizon(mid) < 1:
            lo = mid
        else:
            hi = mid
    c = (lo + hi) / 2

    normalizer = 1 + mp.quad(
        lambda r: c * (1 - mp.exp(-r)) * mp.exp(-r) / rho(c, r) ** 2,
        [0, 1, 4, mp.inf],
    )
    a = 1 / normalizer

    def body(r: mp.mpf) -> mp.mpf:
        return a * c * mp.quad(
            lambda s: mp.exp(-s) / rho(c, s) ** 2, [r, r + 5, mp.inf]
        )

    def initial_time(r: mp.mpf) -> mp.mpf:
        return mp.quad(
            lambda s: c * mp.exp(-s) / rho(c, s), [r, r + 5, mp.inf]
        )

    total_mass = a * c * mp.quad(
        lambda r: r * mp.exp(-r) / rho(c, r) ** 2, [0, 1, 4, mp.inf]
    )
    A0 = a / (1 - c)
    tail_coefficient = a * c / (1 - c) ** 2
    rows = []
    for r_int in (5, 10, 20, 40):
        r = mp.mpf(r_int)
        v = body(r)
        t = initial_time(r)
        rows.append(
            {
                "rank": r_int,
                "body": mp.nstr(v, 45),
                "time_to_go": mp.nstr(t, 45),
                "body_over_predicted_tail": mp.nstr(
                    v / (tail_coefficient * mp.exp(-r)), 45
                ),
                "first_marginal_over_A0_t": mp.nstr(v / (A0 * t), 45),
            }
        )

    residuals = {
        "horizon_minus_one": mp.nstr(horizon(c) - 1, 15),
        "top_height_minus_c": mp.nstr(body(mp.mpf(0)) - c, 15),
        "A0_minus_escape_plus_body_mass": mp.nstr(A0 - a - total_mass, 15),
    }
    tolerance = mp.mpf("1e-45")
    assert abs(horizon(c) - 1) < tolerance
    assert abs(body(mp.mpf(0)) - c) < tolerance
    assert abs(A0 - a - total_mass) < tolerance
    assert abs(mp.mpf(rows[-1]["body_over_predicted_tail"]) - 1) < mp.mpf("1e-14")
    assert abs(mp.mpf(rows[-1]["first_marginal_over_A0_t"]) - 1) < mp.mpf("1e-14")

    report = {
        "status": "PASS_HIGH_PRECISION_DIAGNOSTIC_NOT_CERTIFIED_INTERVALS",
        "scope": "k=ell=1 closed scalar contact equations only",
        "method": "mpmath quadrature and bisection; no multicapacity grid",
        "precision_decimal_digits": args.digits,
        "total_reward_ratio_c": mp.nstr(c, 65),
        "escape_a": mp.nstr(a, 65),
        "initial_slope_A0": mp.nstr(A0, 65),
        "terminal_remaining_probability": mp.nstr(1 - c, 65),
        "predicted_tail_coefficient": mp.nstr(tail_coefficient, 65),
        "independent_identity_residuals": residuals,
        "tail_convergence": rows,
        "general_budget_proof_replaced_by_numerics": False,
        "global_novelty_certified": False,
    }
    text = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
