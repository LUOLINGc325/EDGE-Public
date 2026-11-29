#!/usr/bin/env python3
"""Finite checks for the pricing continuation's lower-bound lemmas.

Run from any directory:
    python3 code/verify_lower.py

The exact part enumerates masks, high-price patterns, and actual adaptive
policy executions with Fraction arithmetic. It also checks a WEAKER rational
coverage bound [3(K-1)]^(-n), using integer binomial coefficients. The numerical
part uses mpmath at 80 decimal digits to stress the analytic comparisons.
Neither part is a proof of a universal theorem or a Lean certificate.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import combinations
import json
from math import comb
from pathlib import Path
import platform

import mpmath as mp


mp.mp.dps = 80
HALF = Fraction(1, 2)
ONE = Fraction(1)


def qstr(q: Fraction) -> str:
    return str(q.numerator) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def mstr(x: mp.mpf, digits: int = 30) -> str:
    return mp.nstr(x, digits)


def bits(items: tuple[int, ...]) -> int:
    ans = 0
    for i in items:
        ans |= 1 << i
    return ans


def check_rational_coverage() -> dict:
    checks = 0
    boundary_checks = {"n_zero": 0, "n_equals_s": 0}
    smallest_positive_slack = None
    smallest_slack_case = None
    grids = [(k, s) for k in range(5, 33) for s in range(1, 65)]
    grids += [(k, s) for k in (65, 145, 209, 513)
              for s in (1, 2, 3, 7, 16, 32, 64, 127)]
    for k, s in grids:
        length = (k - 1) * s
        base = 3 * (k - 1)
        for n in range(s + 1):
            probability = Fraction(comb(length - n, s - n), comb(length, s))
            quotient = Fraction(comb(s, n), comb(length, n))
            lower = Fraction(1, base ** n)
            assert probability == quotient, (k, s, n, "two exact counts disagree")
            assert probability >= lower, (k, s, n, "rational bound fails")
            checks += 1
            if n == 0:
                assert probability == 1
                boundary_checks["n_zero"] += 1
            if n == s:
                assert probability == Fraction(1, comb(length, s))
                boundary_checks["n_equals_s"] += 1
            slack = probability - lower
            if slack > 0 and (smallest_positive_slack is None or slack < smallest_positive_slack):
                smallest_positive_slack = slack
                smallest_slack_case = [k, s, n]
    return {
        "kind": "exact_integer_and_rational_arithmetic",
        "checks": checks,
        "parameter_pairs": len(grids),
        "weaker_bound_checked": "r_s(n) >= [3(K-1)]^(-n), 0 <= n <= s",
        "not_claimed": "The finite grid does not prove the sharper e(K-1) bound universally.",
        "boundaries": boundary_checks,
        "smallest_positive_slack_case": smallest_slack_case,
        "smallest_positive_slack_decimal": mstr(mp.mpf(smallest_positive_slack.numerator) /
                                                  smallest_positive_slack.denominator),
    }


def enumerate_masks_and_patterns() -> dict:
    cases = []
    total_pattern_checks = 0
    total_containment_tests = 0
    for k, s in ((5, 1), (5, 2), (5, 3), (6, 2), (7, 2)):
        length = (k - 1) * s
        masks = [bits(c) for c in combinations(range(length), s)]
        counts = []
        for pattern in range(1 << length):
            # A genuinely direct enumeration, independent of the closed form.
            count = sum(1 for mask in masks if pattern & ~mask == 0)
            n = pattern.bit_count()
            exact_count = comb(length - n, s - n) if n <= s else 0
            assert count == exact_count, (k, s, pattern, count, exact_count)
            counts.append(count)
            total_pattern_checks += 1
            total_containment_tests += len(masks)
        cases.append({
            "K": k, "s": s, "window_length": length,
            "all_masks": len(masks), "all_high_patterns": len(counts),
            "empty_high_pattern_probability": qstr(Fraction(counts[0], len(masks))),
            "full_budget_high_pattern_probability": qstr(Fraction(counts[(1 << s) - 1], len(masks))),
            "over_budget_high_pattern_probability": qstr(Fraction(counts[(1 << (s + 1)) - 1], len(masks))),
        })
    return {
        "kind": "complete_finite_combinatorial_enumeration",
        "pattern_checks": total_pattern_checks,
        "mask_pattern_containment_tests": total_containment_tests,
        "cases": cases,
        "empty_window_check": {
            "window_length": 0, "mask_count": 1, "pattern_count": 1,
            "coverage_probability": "1", "geometric_sum": "0",
            "scope": "Combinatorial convention only; the masking theorem requires s >= 1.",
        },
    }


def policy_price(kind: str, seed: int, t: int, reports: tuple[int, ...],
                 prices: tuple[Fraction, ...], horizon: int, prefix: int) -> Fraction:
    if kind == "fixed_half":
        return HALF
    if kind == "feedback_triggered_probe":
        when = prefix + 1 + seed % (horizon - prefix)
        if t < when:
            return HALF
        if t == when:
            return Fraction(3, 4)
        return ONE if reports[when - 1] == 1 else HALF
    if kind == "history_hash":
        # Genuine feedback dependence with rational, nonbinary prices.
        h = seed + 7 * t
        for report in reports:
            h = (5 * h + 3 * report + 1) % 101
        return Fraction(h % 5, 4)
    if kind == "binary_search_then_guard":
        lo, hi = Fraction(0), ONE
        for old_price, report in zip(prices, reports):
            if report:
                lo = max(lo, old_price)
            else:
                hi = min(hi, old_price)
        return (lo + hi) / 2 if t <= 5 else lo
    raise ValueError(kind)


def run_policy(kind: str, seed: int, horizon: int, prefix: int,
               valuation: Fraction, marks: frozenset[int]) -> dict:
    prices: list[Fraction] = []
    reports: list[int] = []
    regret = Fraction(0)
    for t in range(1, horizon + 1):
        p = policy_price(kind, seed, t, tuple(reports), tuple(prices), horizon, prefix)
        truth = int(p <= valuation)
        report = int(p <= HALF) if t in marks else truth
        regret += valuation - p * truth
        prices.append(p)
        reports.append(report)
    return {"prices": tuple(prices), "reports": tuple(reports), "regret": regret}


def check_actual_adaptive_coupling() -> dict:
    transcript_checks = 0
    failure_implications = 0
    matching_histories = 0
    cases = []
    for k, s, a in ((5, 1, Fraction(0)), (5, 2, Fraction(0)),
                    (6, 2, Fraction(1, 4)), (9, 2, Fraction(1))):
        horizon = k * s
        window = tuple(range(s + 1, horizon + 1))
        prefix = frozenset(range(1, s + 1))
        masks = tuple(frozenset(c) for c in combinations(window, s))
        for kind in ("fixed_half", "feedback_triggered_probe", "history_hash", "binary_search_then_guard"):
            for seed in range(12):
                clean = run_policy(kind, seed, horizon, s, HALF, frozenset())
                high_pattern = frozenset(t for t in window if clean["prices"][t - 1] > HALF)
                for mask in masks:
                    marks = prefix | mask
                    attacked = run_policy(kind, seed, horizon, s, ONE, marks)
                    covered = high_pattern <= mask
                    same = (clean["prices"] == attacked["prices"] and
                            clean["reports"] == attacked["reports"])
                    assert same == covered, (k, s, kind, seed, mask, "coupling mismatch")
                    transcript_checks += 1
                    if same:
                        matching_histories += 1
                    if covered and len(high_pattern) <= s:
                        lower = Fraction((k - 1) * s - len(high_pattern), 2)
                        assert attacked["regret"] >= lower
                        assert attacked["regret"] > a * len(marks) + s
                        failure_implications += 1
        cases.append({"K": k, "s": s, "A": qstr(a), "b": s,
                      "horizon": horizon, "masks": len(masks),
                      "policy_families": 4, "seeds_per_family": 12})
    return {"kind": "exact_actual_policy_execution",
            "transcript_checks": transcript_checks,
            "matching_histories": matching_histories,
            "strict_regret_failure_implications": failure_implications,
            "cases": cases,
            "scope": "Checks actual feedback-adaptive executions, not assumed regret equations."}


def explicit_counterfeit_example() -> dict:
    # Uniformly random probe time; after a successful probe, price one forever.
    k, s, horizon, a, b = 9, 2, 18, Fraction(1), Fraction(2)
    window = tuple(range(3, 19))
    masks = tuple(frozenset(c) for c in combinations(window, s))
    prefix = frozenset((1, 2))
    seeds = tuple(range(len(window)))
    clean_runs = {u: run_policy("feedback_triggered_probe", u, horizon, s, HALF, frozenset())
                  for u in seeds}
    assert all(run["regret"] == HALF for run in clean_runs.values())
    fail_counts = []
    cover_counts = []
    for mask in masks:
        failures = covers = 0
        for u in seeds:
            attacked = run_policy("feedback_triggered_probe", u, horizon, s, ONE, prefix | mask)
            failures += int(attacked["regret"] > a * len(prefix | mask) + b)
            covers += int((3 + u) in mask)
        fail_counts.append(failures)
        cover_counts.append(covers)
    avg_fail = Fraction(sum(fail_counts), len(masks) * len(seeds))
    avg_cover = Fraction(sum(cover_counts), len(masks) * len(seeds))
    best = max(range(len(masks)), key=lambda i: fail_counts[i])
    assert avg_fail >= avg_cover
    assert Fraction(fail_counts[best], len(seeds)) >= avg_fail
    concrete_mask = frozenset((4, 13))
    concrete_seed = 1  # probes at time four, covered by the counterfeit schedule
    concrete = run_policy("feedback_triggered_probe", concrete_seed, horizon, s, ONE,
                          prefix | concrete_mask)
    assert concrete["regret"] == Fraction(35, 4)
    assert concrete["regret"] > a * 4 + b
    return {
        "kind": "exact_counterfeit_valuation_and_derandomization_witness",
        "description": "A legal adaptive policy with one uniform probe time; masks fixed before prices.",
        "K": k, "s": s, "T": horizon, "A": "1", "b": "2", "budget": 4,
        "seeds": len(seeds), "masks": len(masks), "clean_regret_every_seed": "1/2",
        "random_mask_mean_failure_probability": qstr(avg_fail),
        "random_mask_mean_cover_probability": qstr(avg_cover),
        "one_maximizing_fixed_window_mask": sorted(masks[best]),
        "fixed_mask_failure_probability": qstr(Fraction(fail_counts[best], len(seeds))),
        "concrete_attack": {
            "seed": concrete_seed, "marked_rounds": [1, 2, 4, 13],
            "prices": [qstr(p) for p in concrete["prices"]],
            "reports": list(concrete["reports"]),
            "true_high_regret": qstr(concrete["regret"]),
            "claimed_AC_plus_b": "6",
        },
        "not_claimed": "This witness is a validation instance, not the universal lower-bound proof.",
    }


def hfun(t: mp.mpf, x: mp.mpf) -> mp.mpf:
    return t if t <= x else x * (1 + mp.log(t / x))


def frontier(t: mp.mpf, ell: mp.mpf) -> mp.mpf:
    return ell * mp.log1p(t / ell)


def numeric_checks() -> dict:
    tol = mp.mpf("1e-65")
    integral_checks = 0
    logsum_checks = 0
    sparse_probability_checks = 0
    implication_checks = 0
    parameter_rows = []
    checked_true_implications = 0
    upper_ratio_max = mp.mpf(0)
    for k in (5, 6, 9, 33, 145, 209):
        kap = 1 + mp.log(k - 1)
        for s_int in (1, 2, 3, 10, 1000, 10**9):
            s = mp.mpf(s_int)
            for x in (mp.mpf("0.01"), mp.mpf("0.5"), s / 2, s, 3 * s, k * s, 100 * k * s):
                # Independent quadrature in log coordinates, with the kink split explicitly.
                end = mp.log(k)
                cuts = [mp.mpf(0), end]
                kink = mp.log(x / s)
                if 0 < kink < end:
                    cuts.insert(1, kink)
                integral = mp.quad(lambda y: min(s * mp.exp(y), x), cuts)
                analytic_difference = hfun(k * s, x) - hfun(s, x)
                scale = max(ONE.numerator, abs(integral), abs(analytic_difference))
                assert abs(integral - analytic_difference) <= tol * scale
                assert integral <= (k - 1) * min(s, x) + tol * scale
                integral_checks += 1
        for t_int in (2, 3, 4, 5, 17, 100, 1024, 10**6, 10**12):
            t = mp.mpf(t_int)
            ell_values = [mp.log(4), mp.mpf(2), max(mp.log(4), mp.log(t)),
                          max(mp.log(4), mp.sqrt(t)), max(mp.log(4), t / 3),
                          t, 10 * t, 10**6 * t]
            for ell in ell_values:
                x = ell / (4 * kap)
                f = frontier(t, ell)
                c = 1 / (4 * kap * k * (4 * k - 1))
                assert f <= t + tol * t
                assert hfun(t, x) + tol * t >= f / (4 * kap)
                delta = mp.exp(-ell)
                assert delta ** mp.mpf("0.75") / (1 - delta) <= mp.sqrt(2) / 3 + tol
                sparse_probability_checks += 1
                # Existing upper expression, capped by the deterministic horizon bound.
                a = 8 * max(1, ell + mp.log(2))
                depth = int(mp.ceil(mp.log(t, 2)))
                upper = min(t, 11 * depth + 2 * hfun(t, a) + ell + mp.log(2) + 13)
                upper_ratio_max = max(upper_ratio_max, upper / f)
                for s_int in (1, 2, max(1, t_int // k), t_int):
                    s = mp.mpf(s_int)
                    z = min(ell, kap * s)
                    logreciprocal = z - mp.log1p(mp.exp(-abs(ell - kap * s)))
                    assert logreciprocal + tol * max(1, z) >= z / 2
                    logsum_checks += 1
                # These are implications under the finite-window necessary condition,
                # NOT claims that the candidate b is achievable by any policy.
                b_values = [mp.mpf("0.5"), mp.mpf(1), mp.mpf(2),
                            c * f / 2, c * f, f, 2 * f,
                            t / (12 * k**2), t / (3 * k), t / 2, t]
                for b in b_values:
                    if b < mp.mpf("0.5"):
                        continue
                    s0 = int(mp.ceil(b))
                    seq = []
                    sj = s0
                    while k * sj <= t_int:
                        seq.append(sj)
                        sj *= k
                    w = sum((min(mp.mpf(sj), x) for sj in seq), mp.mpf(0))
                    implication_checks += 1
                    if b + tol * max(1, b) >= w / 4:
                        checked_true_implications += 1
                        assert b + tol * max(1, b) >= c * f, (k, t_int, ell, b, w)
                if k == 5 and t_int in (2, 1024, 10**6) and ell in (t, 10 * t, 10**6 * t):
                    parameter_rows.append({"T": t_int, "L": mstr(ell),
                                           "F_over_T": mstr(f / t),
                                           "lower_constant_cA": mstr(c),
                                           "cA_F_over_T": mstr(c * f / t),
                                           "delta_representation": "exp(-L)"})
    return {
        "kind": "finite_high_precision_numerical_diagnostics",
        "decimal_digits": mp.mp.dps,
        "relative_tolerance": str(tol),
        "quadrature_and_geometric_integral_checks": integral_checks,
        "stable_logsum_lower_checks": logsum_checks,
        "sparse_weight_probability_checks": sparse_probability_checks,
        "finite_window_necessary_condition_implications": implication_checks,
        "implications_with_true_antecedent": checked_true_implications,
        "largest_sampled_capped_inherited_upper_divided_by_F": mstr(upper_ratio_max),
        "linear_and_superexponential_confidence_samples": parameter_rows,
        "not_claimed": "Finite floating-point calculations are not universal bounds, interval certificates, or policy existence proofs.",
    }


def zero_cost_endpoint_checks() -> dict:
    checks = 0
    for horizon in (1, 2, 3, 8, 18, 64):
        for numerator in range(65):
            valuation = Fraction(numerator, 64)
            regret = horizon * (valuation - HALF * int(HALF <= valuation))
            assert Fraction(0) <= regret <= Fraction(horizon, 2)
            if valuation == HALF:
                assert regret == 0
            if valuation == 1:
                assert regret == Fraction(horizon, 2)
            checks += 1
    # Adaptive off-path policies: they are not globally constant, but the clean
    # and high truthful histories both stay on their all-one, half-price branch.
    adaptive_checks = 0
    for horizon in (2, 3, 8, 18):
        for seed in range(9):
            outcomes = []
            for valuation in (HALF, ONE):
                reports = []
                regret = Fraction(0)
                prices = []
                for t in range(1, horizon + 1):
                    price = HALF if all(reports) else Fraction((seed + t) % 5, 4)
                    report = int(price <= valuation)
                    regret += valuation - price * report
                    prices.append(price)
                    reports.append(report)
                outcomes.append((tuple(prices), tuple(reports), regret))
            assert outcomes[0][:2] == outcomes[1][:2]
            assert outcomes[0][2] == 0
            assert outcomes[1][2] == Fraction(horizon, 2)
            adaptive_checks += 1
    return {"kind": "exact_endpoint_witnesses",
            "fixed_price_valuation_checks": checks,
            "adaptive_off_path_seed_checks": adaptive_checks,
            "clean_zero_regret_value": "1/2",
            "uniform_actual_regret_ceiling": "T/2",
            "truthful_high_regret_on_same_clean_zero_path": "T/2",
            "not_claimed": "The universal zero-mean implication is proved in the manuscript, not by this finite sample."}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).resolve().parents[1] / "results" / "lower_checks.json")
    args = parser.parse_args()
    result = {
        "schema_version": 1,
        "status": "PASS_FINITE_RESEARCH_CHECKS_ONLY",
        "script": "code/verify_lower.py",
        "runtime": {"python": platform.python_version(), "mpmath": mp.__version__},
        "scope": "New continuation lower-bound identities, combinatorial coupling, analytic finite diagnostics and endpoint witnesses.",
        "formal_proof": False,
        "lean_executed": False,
        "universal_proof_claimed_from_checks": False,
        "rational_coverage": check_rational_coverage(),
        "mask_pattern_enumeration": enumerate_masks_and_patterns(),
        "adaptive_coupling": check_actual_adaptive_coupling(),
        "counterfeit_example": explicit_counterfeit_example(),
        "numerical_diagnostics": numeric_checks(),
        "zero_cost_endpoint": zero_cost_endpoint_checks(),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "output": str(args.output),
                      "exact_coverage_checks": result["rational_coverage"]["checks"],
                      "enumerated_patterns": result["mask_pattern_enumeration"]["pattern_checks"],
                      "adaptive_transcript_checks": result["adaptive_coupling"]["transcript_checks"]},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
