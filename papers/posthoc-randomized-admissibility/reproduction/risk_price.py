#!/usr/bin/env python3
"""Exact finite risk price and admissible majorant from manuscript Section 9.

The computational construction uses only fractions.Fraction and the standard
library. Optional SciPy LP comparisons are separate floating-point diagnostics.
The general minimum-risk theorem is an analytic result, not proved by this code.
"""
from __future__ import annotations

import argparse
from bisect import bisect_left
from fractions import Fraction
import json
from pathlib import Path
import random
from typing import Any

from finite_certifier import FiniteModel, InputError, analyze, certify, strings, total


ZERO, ONE = Fraction(0), Fraction(1)
EXAMPLES = Path(__file__).with_name("finite_examples.json")


def overlap(a: Fraction, b: Fraction, c: Fraction, d: Fraction) -> Fraction:
    return max(ZERO, min(b, d) - max(a, c))


def likelihood_groups(model: FiniteModel):
    indices = {}
    for i, ratio in enumerate(model.r):
        indices.setdefault(ratio, []).append(i)
    result = []
    cumulative = ZERO
    for ratio in sorted(indices):
        rows = indices[ratio]
        p_mass = total(model.p[i] for i in rows)
        q_mass = total(model.q[i] for i in rows)
        result.append({"r": ratio, "p": p_mass, "q": q_mass,
                       "indices": rows, "left": cumulative,
                       "right": cumulative + q_mass})
        cumulative += q_mass
    if cumulative != ONE:
        raise RuntimeError("Likelihood group masses do not sum to one")
    return result


def endpoint_projection(model: FiniteModel):
    grid = (ZERO, *model.losses)
    masses = [ZERO for _ in grid]
    for probability, value in zip(model.q, model.e):
        upper = bisect_left(grid, value)
        if grid[upper] == value:
            masses[upper] += probability
        else:
            lower = upper - 1
            a, b = grid[lower], grid[upper]
            masses[lower] += probability * (b - value) / (b - a)
            masses[upper] += probability * (value - a) / (b - a)
    if total(masses) != ONE or any(mass < ZERO for mass in masses):
        raise RuntimeError("Endpoint projection is not a probability law")
    for loss in model.losses:
        old_cap = total(q * min(e, loss) for q, e in zip(model.q, model.e))
        projected_cap = total(mass * min(value, loss) for value, mass in zip(grid, masses))
        if old_cap != projected_cap:
            raise RuntimeError("Endpoint projection changed an original menu cap")
    return grid, tuple(masses)


def cumulative(masses):
    result = [ZERO]
    for mass in masses:
        result.append(result[-1] + mass)
    return result


def quantile_allocation(model, grid, base_masses, groups, theta=ZERO):
    if not ZERO <= theta <= ONE:
        raise ValueError("theta must lie in [0,1]")
    masses = [(ONE - theta) * mass for mass in base_masses]
    masses[-1] += theta
    boundaries = cumulative(masses)
    group_means = []
    matrix = []
    price = ZERO
    envelope = [ZERO for _ in model.e]
    for group in groups:
        overlaps = [overlap(group["left"], group["right"], a, b)
                    for a, b in zip(boundaries, boundaries[1:])]
        if total(overlaps) != group["q"]:
            raise RuntimeError("Quantile intervals do not partition a likelihood group")
        integral = total(value * length for value, length in zip(grid, overlaps))
        mean = integral / group["q"]
        group_means.append(mean)
        matrix.append(overlaps)
        price += integral / group["r"]
        for i in group["indices"]:
            envelope[i] = mean
    if model.budget(envelope) != price:
        raise RuntimeError("Quantile price and original-space attained budget disagree")
    return price, tuple(envelope), group_means, matrix


def compare_powers(model, envelope):
    rows = []
    for loss in model.losses:
        old, new = model.power(model.e, loss), model.power(envelope, loss)
        rows.append({"loss": str(loss), "original": str(old),
                     "attained": str(new), "gain": str(new - old)})
        if new < old:
            raise RuntimeError("Constructed envelope loses power at an original menu loss")
    return rows


def normal_form_of(model, envelope):
    candidate = FiniteModel(model.p, model.q, tuple(envelope), model.losses)
    normal = analyze(candidate)[0]
    if not all(normal[key] for key in ("J", "O", "G")):
        raise RuntimeError("Quantile conditional averaging failed J/O/G")
    return {key: normal[key] for key in ("budget_sharp", "J", "O", "G")}


def breakpoint_grid(base_masses, groups):
    endpoints = {ZERO, ONE}
    cdf = cumulative(base_masses)
    for t in cdf[1:-1]:
        if t > ZERO:
            for group in groups[:-1]:
                candidate = ONE - group["right"] / t
                if ZERO <= candidate <= ONE:
                    endpoints.add(candidate)
    return sorted(endpoints)


def solve(payload: Any) -> dict[str, Any]:
    result = {"schema_version": 1, "arithmetic": "exact fractions.Fraction",
              "scope": "finite rational positive-probability model; finite positive menu; canonical 0<=E<=max(L)"}
    try:
        model = FiniteModel.parse(payload)
    except InputError as exc:
        result.update(decision="invalid_input", error=str(exc))
        return result
    groups = likelihood_groups(model)
    grid, masses = endpoint_projection(model)
    price, h0, group_means, overlaps = quantile_allocation(model, grid, masses, groups)
    if price > model.budget(model.e):
        raise RuntimeError("Minimum-risk formula exceeds the feasible original budget")
    cdf = cumulative(masses)
    result.update(
        decision="computed", input=model.as_json(), original_risk=str(model.budget(model.e)),
        original_safe=model.budget(model.e) <= ONE,
        projected_Q_law=[{"value": str(value), "mass": str(mass), "cdf": str(cdf[j + 1])}
                         for j, (value, mass) in enumerate(zip(grid, masses))],
        likelihood_groups=[{"R": str(g["r"]), "P_mass": str(g["p"]), "Q_mass": str(g["q"]),
                            "Q_interval": strings([g["left"], g["right"]]), "indices": g["indices"]}
                           for g in groups],
        minimum_risk={"kappa": str(price), "h0": strings(h0),
                      "group_means": strings(group_means),
                      "quantile_overlap_matrix": [strings(row) for row in overlaps],
                      "power_comparison": compare_powers(model, h0),
                      "normal_form": normal_form_of(model, h0),
                      "qualification": "Exact evaluation and attainment of the manuscript's analytic minimum-risk formula; the lower-bound theorem is not proved by this computation."})

    if model.budget(model.e) > ONE:
        result["admissible_majorant"] = {
            "status": "not_requested_for_unsafe_benchmark",
            "reason": "The risk price is computed for arbitrary canonical benchmarks, but the safe-family improvement routine requires original risk <=1."}
        return result

    if model.maximum <= ONE:
        envelope = tuple(model.maximum for _ in model.e)
        result["admissible_majorant"] = {
            "status": "all_reject_trivial_menu", "theta": None,
            "h": strings(envelope), "risk": str(model.budget(envelope)),
            "normal_form": normal_form_of(model, envelope),
            "power_comparison": compare_powers(model, envelope),
            "qualification": "At max(L)<=1, all-reject is admissible; risk need not be one."}
        return result

    points = breakpoint_grid(masses, groups)
    costs = [quantile_allocation(model, grid, masses, groups, point)[0] for point in points]
    segments = []
    theta = ZERO if price == ONE else None
    for a, b, left, right in zip(points, points[1:], costs, costs[1:]):
        if right < left:
            raise RuntimeError("Mixture risk is not nondecreasing")
        segments.append({"theta_left": str(a), "theta_right": str(b),
                         "risk_left": str(left), "risk_right": str(right),
                         "slope": str((right - left) / (b - a))})
        # An exact midpoint check catches missing implementation breakpoints.
        midpoint_cost = quantile_allocation(model, grid, masses, groups, (a + b) / 2)[0]
        if midpoint_cost != (left + right) / 2:
            raise RuntimeError("Claimed affine segment is not affine at its exact midpoint")
        if theta is None and left <= ONE <= right:
            theta = a if left == ONE else a + (ONE - left) * (b - a) / (right - left)
    if theta is None or costs[0] > ONE or costs[-1] != model.maximum:
        raise RuntimeError("Failed to bracket the target budget one")
    attained, envelope, means, overlap_matrix = quantile_allocation(model, grid, masses, groups, theta)
    if attained != ONE:
        raise RuntimeError("Exact rational interpolation did not attain budget one")
    candidate = model.as_json()
    candidate["E"] = strings(envelope)
    checked = certify(candidate)
    if not checked["accepted"]:
        raise RuntimeError("Final majorant failed the independent finite certifier")
    comparisons = compare_powers(model, envelope)
    strict = [row["loss"] for row in comparisons if Fraction(row["gain"]) > ZERO]
    original_classification = certify(model.as_json())["decision"]
    if bool(strict) != (original_classification == "strictly_dominated"):
        raise RuntimeError("Global improvement strictness disagrees with the exact normal form")
    result["admissible_majorant"] = {
        "status": "strictly_improves" if strict else "power_equivalent",
        "theta": str(theta), "h": strings(envelope), "risk": str(attained),
        "group_means": strings(means), "normal_form": normal_form_of(model, envelope),
        "quantile_overlap_matrix": [strings(row) for row in overlap_matrix],
        "breakpoints": strings(points), "affine_segments": segments,
        "power_comparison": comparisons, "strict_losses": strict,
        "independent_finite_certifier_accepted": checked["accepted"]}
    return result


def demo():
    examples = json.loads(EXAMPLES.read_text())["examples"]
    extras = [
        {"name": "ordered_mixture_with_nonmenu_tie_values", "input": {
            "p": ["1/4"] * 4, "q": ["1/16", "3/16", "5/16", "7/16"],
            "E": [0, "1/2", "5/4", "9/4"], "L": ["3/4", "3/2", "9/4", 3]}},
        {"name": "wrong_input_order_prefixes", "input": {
            "p": ["1/2", "1/8", "1/8", "1/4"], "q": ["4/17", "2/17", "3/17", "8/17"],
            "E": [0, 1, 1, 3], "L": [2, 3, 4]}}]
    return {"schema_version": 1, "examples": [{"name": row["name"], "result": solve(row["input"])}
                                               for row in [*examples, *extras]],
            "qualification": "Exact finite constructions; mathematical optimality uses the manuscript's proved lower bound."}


def lp_minimum_risk(model: FiniteModel):
    import numpy as np
    from scipy.optimize import linprog

    n, m = len(model.e), len(model.losses)
    variables = n + n * m
    objective = np.zeros(variables)
    objective[:n] = [float(p) for p in model.p]
    constraints, rhs = [], []
    bounds = [(0.0, float(model.maximum)) for _ in range(n)]
    for j, loss in enumerate(model.losses):
        row = np.zeros(variables)
        for i in range(n):
            z = n + j * n + i
            row[z] = -float(model.q[i])
            relation = np.zeros(variables)
            relation[z], relation[i] = 1.0, -1.0
            constraints.append(relation)
            rhs.append(0.0)
            bounds.append((0.0, float(loss)))
        constraints.append(row)
        rhs.append(-float(total(q * min(e, loss) for q, e in zip(model.q, model.e))))
    result = linprog(objective, A_ub=np.asarray(constraints), b_ub=np.asarray(rhs),
                     bounds=bounds, method="highs")
    if not result.success:
        raise RuntimeError("Diagnostic LP failed: " + result.message)
    return float(result.fun)


def random_model(rng: random.Random, number: int):
    n = rng.randint(2, 7)
    raw_p = [rng.randint(1, 9) for _ in range(n)]
    p = [Fraction(value, sum(raw_p)) for value in raw_p]
    raw_r = [rng.randint(1, 6) for _ in range(n)]
    if number % 7 == 0:
        raw_r = [1] * n
    normalizer = total(pp * rr for pp, rr in zip(p, raw_r))
    q = [pp * rr / normalizer for pp, rr in zip(p, raw_r)]
    maximum = Fraction(rng.randint(3, 10), 2)
    pool = [Fraction(i, 2) for i in range(1, int(2 * maximum))]
    losses = sorted({maximum, *rng.sample(pool, min(len(pool), rng.randint(0, 4)))})
    e = [maximum * Fraction(rng.randint(0, 8), 8) for _ in range(n)]
    risk = total(pp * value for pp, value in zip(p, e))
    target = ONE if number % 3 else Fraction(rng.randint(1, 3), 4)
    if risk > ZERO:
        factor = min(target / risk, maximum / max(e))
        e = [value * factor for value in e]
    return {"p": strings(p), "q": strings(q), "E": strings(e), "L": strings(losses)}


def self_test(count: int, seed: int, check_lp: bool):
    bundled = demo()
    by_name = {row["name"]: row["result"] for row in bundled["examples"]}
    expected = {
        "inverse_likelihood_order": ("1/3", ["0", "2/3"], "2/7", ["0", "2"]),
        "distinct_likelihoods_in_one_gap": ("5/6", ["0", "5/3"], "1/11", ["0", "2"]),
        "unused_null_budget": ("1/2", ["0", "1"], "3/13", ["0", "2"]),
        "identical_measures_kink_crossing": ("1", ["1", "1"], "0", ["1", "1"]),
    }
    for name, (price, h0, theta, h) in expected.items():
        actual = by_name[name]
        observed = (actual["minimum_risk"]["kappa"], actual["minimum_risk"]["h0"],
                    actual["admissible_majorant"]["theta"], actual["admissible_majorant"]["h"])
        if observed != (price, h0, theta, h):
            raise AssertionError(f"Hand-derived exact construction mismatch for {name}: {observed}")
    rng = random.Random(seed)
    random_rows = []
    maximum_error = 0.0
    strict_cases = 0
    zero_theta_strict_cases = 0
    for number in range(count):
        payload = random_model(rng, number)
        result = solve(payload)
        price = Fraction(result["minimum_risk"]["kappa"])
        majorant = result["admissible_majorant"]
        strict_cases += majorant["status"] == "strictly_improves"
        zero_theta_strict_cases += majorant["status"] == "strictly_improves" and majorant["theta"] == "0"
        row = {"case": number, "input": payload, "kappa": str(price),
               "h0": result["minimum_risk"]["h0"], "theta": majorant["theta"],
               "h": majorant["h"], "status": majorant["status"],
               "budget": majorant["risk"], "JOG": majorant["normal_form"],
               "strict_losses": majorant["strict_losses"]}
        if check_lp:
            optimum = lp_minimum_risk(FiniteModel.parse(payload))
            error = abs(optimum - float(price))
            maximum_error = max(maximum_error, error)
            if error > 1e-8:
                raise AssertionError(f"LP/exact risk-price disagreement at random case {number}: {error}")
            row.update(lp_optimum=optimum, lp_absolute_error=error)
        random_rows.append(row)
    return {"status": "passed", "seed": seed, "bundled_cases": len(bundled["examples"]),
            "hand_derived_exact_comparisons": len(expected), "random_cases": count,
            "random_exact_JOG_budget_dominance_checks_passed": count,
            "strictly_improved_random_cases": strict_cases,
            "zero_theta_but_strictly_improved_cases": zero_theta_strict_cases,
            "lp_cases": count if check_lp else 0,
            "maximum_absolute_LP_error": maximum_error if check_lp else None,
            "random_results": random_rows,
            "qualification": "All constructed budgets and powers are exact rational checks. SciPy LP comparisons, when requested, are floating-point diagnostics only; finite tests do not prove the general theorem."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--input", type=Path)
    mode.add_argument("--demo", action="store_true")
    mode.add_argument("--self-test", action="store_true")
    parser.add_argument("--random-cases", type=int, default=300)
    parser.add_argument("--seed", type=int, default=20261125)
    parser.add_argument("--check-lp", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.self_test:
        if args.random_cases < 0:
            parser.error("--random-cases must be nonnegative")
        result = self_test(args.random_cases, args.seed, args.check_lp)
    elif args.demo:
        result = demo()
    else:
        result = solve(json.loads(args.input.read_text()))
    encoded = json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded)
        summary = {key: result[key] for key in ("status", "bundled_cases", "random_cases", "lp_cases", "maximum_absolute_LP_error") if key in result}
        if "examples" in result:
            summary["examples"] = len(result["examples"])
        print(json.dumps({"output": str(args.output), **summary}))
    else:
        print(encoded, end="")


if __name__ == "__main__":
    main()
