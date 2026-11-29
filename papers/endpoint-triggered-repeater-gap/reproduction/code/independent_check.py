#!/usr/bin/env python3
"""Independent exact finite checks for the heterogeneous weighted-graph sequel.

Only Python's standard library is used. Fractions are exact. The tests compare
two implementations of cone integrals, two implementations of exponential-max
means, every fixed seed set against ratio-prefix search, and rigorous series
enclosures for finite-r rewards. They are finite diagnostics, not a proof of
any statement quantified over all graphs, rates, policies or dimensions.

Run from any directory:
    python3 independent_check.py [--output ../results/independent_check.json]
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from pathlib import Path
import random
from fractions import Fraction as F


SEED = 20261129
COUNTS: dict[str, int] = {}


def checked(name, condition):
    if not condition:
        raise AssertionError(name)
    COUNTS[name] = COUNTS.get(name, 0) + 1


def fs(x):
    x = F(x)
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def subset(mask, n):
    return tuple(i for i in range(n) if mask >> i & 1)


def cuts(n, edges):
    full = (1 << n) - 1
    out = {}
    for mask in range(1, full):
        out[mask] = sum((w for u, v, w in edges
                         if bool(mask >> u & 1) != bool(mask >> v & 1)), F(0))
        checked("connected_positive_cut", out[mask] > 0)
    return out


def cone_dp(n, edges, rates, r=F(0)):
    """Return all root integrals and their negative r derivatives at this r.

    This implementation iterates masks in decreasing cardinality. M is -I'.
    The integral excludes the exponential-density factor r**m*prod(a_j).
    """
    full = (1 << n) - 1
    cut = cuts(n, edges)
    integrals, moments = {full: F(1)}, {full: F(0)}
    for size in range(n - 1, 0, -1):
        for chosen in itertools.combinations(range(n), size):
            mask = sum(1 << v for v in chosen)
            remaining = tuple(v for v in range(n) if not mask >> v & 1)
            q = sum((rates[v] for v in remaining), F(0))
            denominator = cut[mask] + r * q
            numerator = sum((integrals[mask | 1 << v] for v in remaining), F(0))
            integrals[mask] = numerator / denominator
            moments[mask] = (
                sum((moments[mask | 1 << v] for v in remaining), F(0))
                + q * integrals[mask]
            ) / denominator
    return ([integrals[1 << i] for i in range(n)],
            [moments[1 << i] for i in range(n)])


def cone_permutations(n, edges, rates, root, r=F(0)):
    """Separate implementation: integrate all ordered-gap cones directly."""
    others = [v for v in range(n) if v != root]
    value, moment = F(0), F(0)
    for order in itertools.permutations(others):
        occupied = {root}
        product, log_derivative = F(1), F(0)
        for arriving in order:
            boundary = sum((weight for u, v, weight in edges
                            if (u in occupied) != (v in occupied)), F(0))
            remaining_rate = sum((rates[v] for v in range(n)
                                  if v not in occupied), F(0))
            factor = boundary + r * remaining_rate
            product /= factor
            log_derivative += remaining_rate / factor
            occupied.add(arriving)
        value += product
        moment += product * log_derivative
    return value, moment


def exponential_max_inclusion(rates):
    ans = F(0)
    for k in range(1, len(rates) + 1):
        sign = 1 if k % 2 else -1
        for values in itertools.combinations(rates, k):
            ans += sign / sum(values, F(0))
    return ans


def exponential_max_race(rates):
    """Mean time until all independent exponential clocks ring: race recursion."""
    means = {0: F(0)}
    for size in range(1, len(rates) + 1):
        for indices in itertools.combinations(range(len(rates)), size):
            mask = sum(1 << j for j in indices)
            total = sum((rates[j] for j in indices), F(0))
            means[mask] = F(1) / total + sum(
                (rates[j] * means[mask ^ (1 << j)] / total for j in indices), F(0)
            )
    return means[(1 << len(rates)) - 1]


def root_data(n, edges, rates):
    z, moments = cone_dp(n, edges, rates)
    h = []
    for i in range(n):
        remaining = [rates[j] for j in range(n) if j != i]
        hi = exponential_max_inclusion(remaining)
        checked("max_mean_positive", hi > 0)
        checked("max_mean_two_routes", hi == exponential_max_race(remaining))
        h.append(hi)
    mu = max(moments[i] / z[i] for i in range(n))
    crude = max(rates) * (n - 1) ** 2 / min(w for _, _, w in edges)
    checked("moment_crude_bound", F(0) < mu <= crude)
    product = math.prod(rates)
    v = [product * z[i] / rates[i] for i in range(n)]
    return {"z": z, "moments": moments, "h": h, "mu": mu,
            "mu_crude": crude, "v": v, "product": product}


def seed_coefficients(rates, data):
    n = len(rates)
    ans = []
    for mask in range(1, 1 << n):
        indices = subset(mask, n)
        A = sum((rates[i] for i in indices), F(0))
        D = 1 + sum((rates[i] * data["h"][i] for i in indices), F(0))
        N = sum((rates[i] * data["v"][i] for i in indices), F(0))
        ans.append({"seed": indices, "A": A, "D": D, "N": N,
                    "time": D / A, "zbar": N / A,
                    "bin": N / D, "pool": N * N / (A * D)})
    return ans


def best_sets(rows, metric):
    maximum = max(row[metric] for row in rows)
    return maximum, [list(row["seed"]) for row in rows if row[metric] == maximum]


def check_prefix(rates, data, rows):
    order = sorted(range(len(rates)),
                   key=lambda i: (-data["z"][i] / (rates[i] * data["h"][i]), i))
    prefixes = {tuple(sorted(order[:k])) for k in range(1, len(order) + 1)}
    prefix_best = max(row["bin"] for row in rows if row["seed"] in prefixes)
    checked("bin_ratio_prefix_exhaustive", prefix_best == max(row["bin"] for row in rows))
    return order


def pool_candidate_search(rates, data, rows):
    """Exact positive-ratio arrangement; no root integration is hidden here.

    Crossings and one rational representative from each open interval suffice
    to enumerate the ratio orderings. At exact ties, index order is fixed.
    Candidate seed sets are prefixes of those orderings.
    """
    n = len(rates)
    b = [data["product"] * data["z"][i] for i in range(n)]
    c = [rates[i] * data["h"][i] for i in range(n)]
    crossings = set()
    identical_pairs = 0
    parallel_pairs = 0
    for i in range(n):
        for j in range(i + 1, n):
            slope = b[i] * rates[j] - b[j] * rates[i]
            intercept = b[j] * c[i] - b[i] * c[j]
            if slope:
                at = intercept / slope
                if at > 0:
                    crossings.add(at)
            elif not intercept:
                identical_pairs += 1
            else:
                parallel_pairs += 1
    crossings = sorted(crossings)
    if crossings:
        representatives = [crossings[0] / 2]
        representatives += [(left + right) / 2 for left, right in zip(crossings, crossings[1:])]
        representatives += [crossings[-1] + 1]
    else:
        representatives = [F(1)]
    parameters = sorted(set(crossings + representatives))
    candidates = set()
    orderings = set()
    for u in parameters:
        order = tuple(sorted(range(n), key=lambda i: (-b[i] / (c[i] + u * rates[i]), i)))
        orderings.add(order)
        for length in range(1, n + 1):
            candidates.add(tuple(sorted(order[:length])))
    checked("pool_crossing_count_bound", len(crossings) <= n * (n - 1) // 2)
    checked("pool_candidate_count_bound", len(candidates) <= n * (2 * len(crossings) + 1))
    maximum = max(row["pool"] for row in rows if row["seed"] in candidates)
    full_maximum, full_sets = best_sets(rows, "pool")
    checked("pool_arrangement_equals_exhaustive", maximum == full_maximum)
    # Check the scalar variational identity without square roots: at u=D/A,
    # (2 sqrt(u) N / (D+uA))^2 equals N^2/(A D) exactly.
    for row in rows:
        u = row["D"] / row["A"]
        checked("pool_variational_identity", 4 * u * row["N"] ** 2 /
                (row["D"] + u * row["A"]) ** 2 == row["pool"])
    return {"n": n, "positive_crossings": [fs(u) for u in crossings],
            "rational_parameter_count": len(parameters), "distinct_orderings": len(orderings),
            "distinct_prefix_candidates": len(candidates),
            "n_times_two_crossings_plus_one": n * (2 * len(crossings) + 1),
            "identical_ratio_pairs": identical_pairs, "parallel_unequal_ratio_pairs": parallel_pairs,
            "all_seed_sets": len(rows), "maximum": fs(maximum),
            "exhaustive_maximizers": full_sets,
            "candidate_maximizers": [list(row["seed"]) for row in rows
                                      if row["seed"] in candidates and row["pool"] == maximum]}


def conditional_coherence(n, edges, rates, r):
    integral, _ = cone_dp(n, edges, rates, r)
    product = math.prod(rates)
    return [r ** (n - 1) * product * integral[i] / rates[i] for i in range(n)]


def natural_entropy_interval(c, terms=6):
    """Enclose ln(2)*f(c) by its positive power series; c is rational."""
    checked("coherence_open_unit_interval", F(0) < c < 1)
    lower = sum((c ** (2 * j) / ((2 * j) * (2 * j - 1))
                 for j in range(1, terms + 1)), F(0))
    next_coefficient = F(1, (2 * terms + 2) * (2 * terms + 1))
    tail = next_coefficient * c ** (2 * terms + 2) / (1 - c * c)
    return lower, lower + tail


def bin_intervals(n, edges, rates, r, terms=48):
    """Enclose ln(2)*Y_i, including the positive tail, for every root."""
    lower = [F(0) for _ in range(n)]
    for j in range(1, terms + 1):
        c = conditional_coherence(n, edges, rates, r / (2 * j))
        for i in range(n):
            lower[i] += c[i] / ((2 * j) * (2 * j - 1))
    cnext = conditional_coherence(n, edges, rates, r / (2 * terms + 2))
    # C(r/(2j)) decreases in j. Sum_{j>J} 1/[2j(2j-1)] <= 1/(2J).
    upper = [lower[i] + cnext[i] / (2 * terms) for i in range(n)]
    return lower, upper


def k_interval(m, terms=48):
    """Enclose ln(2)*K_m by exact partial sum plus a positive tail bound."""
    lower = sum((F(1, (2 * j) ** (m + 1) * (2 * j - 1))
                 for j in range(1, terms + 1)), F(0))
    tail = F(1, (2 * terms + 2) ** m * 2 * terms)
    return lower, lower + tail


def decimal_bound(q, places, upper=False):
    scale = 10 ** places
    scaled = q * scale
    k = -((-scaled.numerator) // scaled.denominator) if upper else scaled.numerator // scaled.denominator
    sign = "-" if k < 0 else ""
    k = abs(k)
    return sign + str(k // scale) + "." + str(k % scale).zfill(places)


def interval_record(interval, places=22):
    lo, hi = interval
    raw = fs(lo) + "\n" + fs(hi)
    return {"lower_outward_decimal": decimal_bound(lo, places),
            "upper_outward_decimal": decimal_bound(hi, places, True),
            "exact_interval_sha256": hashlib.sha256(raw.encode()).hexdigest()}


def finite_r_checks(n, edges, rates, data, rows, r, terms=48):
    m = n - 1
    conditional = conditional_coherence(n, edges, rates, r)
    binlo, binhi = bin_intervals(n, edges, rates, r, terms)
    klo, khi = k_interval(m, terms)
    output = []
    for row in rows:
        indices, A, D = row["seed"], row["A"], row["D"]
        C = sum((rates[i] * conditional[i] for i in indices), F(0)) / A
        scale = r ** m * row["zbar"]
        checked("finite_r_coherence_two_sided", scale * (1 - data["mu"] * r) <= C <= scale)
        Ylo = sum((rates[i] * binlo[i] for i in indices), F(0)) / A
        Yhi = sum((rates[i] * binhi[i] for i in indices), F(0)) / A
        # Strong certification: the computed interval itself lies inside the
        # asymptotic theorem's interval despite bounding the unknown K_m.
        checked("finite_r_bin_lower_certified", scale * (1 - data["mu"] * r / 2) * khi <= Ylo)
        checked("finite_r_bin_upper_certified", Yhi <= scale * klo)
        Elo, Ehi = natural_entropy_interval(C)
        time = D / A
        checked("bin_jensen_finite_certificate", Ehi <= Ylo)
        output.append({"seed": list(indices), "C": C,
                       "bin_rate": (Ylo / time, Yhi / time),
                       "pool_rate": (Elo / time, Ehi / time)})
    return output


def serialized_seed(row):
    return {key: list(value) if key == "seed" else fs(value)
            for key, value in row.items()}


def special_example(name, rates, expected_bin, expected_pool):
    n = len(rates)
    edges = [(i, i + 1, F(1)) for i in range(n - 1)]
    data = root_data(n, edges, rates)
    rows = seed_coefficients(rates, data)
    order = check_prefix(rates, data, rows)
    pool_search = pool_candidate_search(rates, data, rows)
    bin_value, bin_sets = best_sets(rows, "bin")
    pool_value, pool_sets = best_sets(rows, "pool")
    checked("example_exact_bin_optimizer", bin_sets == expected_bin)
    checked("example_exact_pool_optimizer", pool_sets == expected_pool)
    r = F(1, 1000)
    finite = finite_r_checks(n, edges, rates, data, rows, r, terms=64)
    finite_winners = {}
    for metric, expected in (("bin_rate", expected_bin), ("pool_rate", expected_pool)):
        winner = next(row for row in finite if row["seed"] == expected[0])
        certified = all(winner[metric][0] > row[metric][1]
                        for row in finite if row["seed"] != expected[0])
        checked("example_finite_r_unique_optimizer", certified)
        finite_winners[metric] = winner["seed"]
    return {"name": name, "vertex_labels": "zero-based", "graph": "unit-edge path",
            "rates": [fs(a) for a in rates], "z": [fs(z) for z in data["z"]],
            "h": [fs(h) for h in data["h"]], "moments": [fs(v) for v in data["moments"]],
            "mu": fs(data["mu"]), "prefix_order": order, "pool_candidate_search": pool_search,
            "bin_best": {"coefficient": fs(bin_value), "seeds": bin_sets},
            "pool_best": {"coefficient": fs(pool_value), "seeds": pool_sets},
            "all_seed_coefficients": [serialized_seed(row) for row in rows],
            "finite_r": fs(r), "series_terms": 64,
            "finite_rate_units": "ln(2) times rate, with base link-rate scale lambda=1",
            "finite_r_certified_unique_winners": finite_winners,
            "finite_seed_certificates": [{"seed": row["seed"], "C_exact": fs(row["C"]),
                "bin_rate": interval_record(row["bin_rate"]),
                "pool_rate": interval_record(row["pool_rate"])} for row in finite]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default = Path(__file__).resolve().parents[1] / "results" / "independent_check.json"
    parser.add_argument("--output", type=Path, default=default)
    args = parser.parse_args()
    formulas = []
    for n in range(2, 10):
        rates = [F(1)] * n
        path = [(i, i + 1, F(1)) for i in range(n - 1)]
        star = [(0, i, F(1)) for i in range(1, n)]
        complete = [(i, j, F(1)) for i in range(n) for j in range(i + 1, n)]
        zp, _ = cone_dp(n, path, rates)
        zs, _ = cone_dp(n, star, rates)
        zc, _ = cone_dp(n, complete, rates)
        m = n - 1
        for i in range(n):
            expected_path = F(math.comb(2 * i, i), 2 ** i) * F(math.comb(2 * (m - i), m - i), 2 ** (m - i))
            checked("path_closed_formula", zp[i] == expected_path)
            checked("star_closed_formula", zs[i] == (F(1) if i == 0 else F(2 ** m - 1, m)))
            checked("complete_closed_formula", zc[i] == F(1, math.factorial(m)))
        formulas.append({"n": n, "path_z": [fs(x) for x in zp],
                         "star_z": [fs(x) for x in zs], "complete_z": [fs(x) for x in zc]})

    rng = random.Random(SEED)
    values = [F(1, 3), F(1, 2), F(2, 3), F(1), F(3, 2), F(2), F(3)]
    random_cases = []
    pool_checks = []
    for n in range(2, 7):
        for rep in range(10):
            edge_map = {(rng.randrange(v), v): rng.choice(values) for v in range(1, n)}
            for u in range(n):
                for v in range(u + 1, n):
                    if (u, v) not in edge_map and rng.random() < 0.35:
                        edge_map[u, v] = rng.choice(values)
            edges = [(u, v, w) for (u, v), w in sorted(edge_map.items())]
            rates = [rng.choice(values) for _ in range(n)]
            data = root_data(n, edges, rates)
            for r in [F(0), F(1, 13), F(2, 5)]:
                dp, moment_dp = cone_dp(n, edges, rates, r)
                for i in range(n):
                    direct, moment_direct = cone_permutations(n, edges, rates, i, r)
                    checked("cone_dp_equals_permutation", dp[i] == direct)
                    checked("moment_dp_equals_permutation", moment_dp[i] == moment_direct)
            rows = seed_coefficients(rates, data)
            order = check_prefix(rates, data, rows)
            pool_check = pool_candidate_search(rates, data, rows)
            pool_checks.append({"source": "weighted_graph", "rep": rep, **pool_check})
            finite_count = 0
            if rep < 2:
                rsmall = 1 / (16 * data["mu"])
                finite = finite_r_checks(n, edges, rates, data, rows, rsmall)
                finite_count = len(finite)
            best_b, seeds_b = best_sets(rows, "bin")
            best_p, seeds_p = best_sets(rows, "pool")
            random_cases.append({"n": n, "rep": rep,
                "edges": [[u, v, fs(w)] for u, v, w in edges],
                "rates": [fs(a) for a in rates], "z": [fs(x) for x in data["z"]],
                "h": [fs(x) for x in data["h"]], "mu": fs(data["mu"]),
                "mu_crude": fs(data["mu_crude"]), "prefix_order": order,
                "seed_sets_enumerated": len(rows), "finite_r_seed_checks": finite_count,
                "best_bin": {"coefficient": fs(best_b), "seeds": seeds_b},
                "best_pool": {"coefficient": fs(best_p), "seeds": seeds_p}})

    # The ratio arrangement only requires positive z,a,h. These stress cases
    # deliberately do not claim each triple arises from a physical graph.
    for n in range(2, 8):
        for rep in range(20):
            a = [rng.choice(values) for _ in range(n)]
            z = [rng.choice(values) for _ in range(n)]
            h = [rng.choice(values) for _ in range(n)]
            if rep == 0:
                a = z = h = [F(1)] * n
            elif rep == 1:
                a = [F(1)] * n
            elif rep == 2:
                h = [F(1)] * n
            elif rep == 3:
                z = [F(1)] * n
            elif rep == 4:
                a = [F(min(i, n - i - 1) + 1) for i in range(n)]
                z = [F(1, min(i, n - i - 1) + 1) for i in range(n)]
                h = [F(2)] * n
            elif rep == 5:
                # z_i/a_i and h_i both constant: every ratio is identical.
                z = a[:]
                h = [F(3, 2)] * n
            data = {"z": z, "h": h, "product": math.prod(a)}
            data["v"] = [data["product"] * z[i] / a[i] for i in range(n)]
            rows = seed_coefficients(a, data)
            pool_checks.append({"source": "arbitrary_positive_constants", "rep": rep,
                "a": [fs(x) for x in a], "z": [fs(x) for x in z], "h": [fs(x) for x in h],
                **pool_candidate_search(a, data, rows)})

    # An exact positive crossing at u=2, with fixed deterministic tie handling.
    a = [F(1), F(4)]
    data = {"product": F(4), "z": [F(1), F(2)], "h": [F(4), F(1)],
            "v": [F(4), F(2)]}
    tie_check = pool_candidate_search(a, data, seed_coefficients(a, data))
    checked("positive_crossing_exact_tie", "2" in tie_check["positive_crossings"])
    pool_checks.append({"source": "explicit_positive_crossing_tie", **tie_check})

    examples = [
        special_example("unique_single_endpoint", [F(1, 2), F(1), F(1)], [[0]], [[0]]),
        special_example("unique_single_interior", [F(1), F(1, 3), F(1)], [[1]], [[1]]),
        special_example("pooled_and_binned_optimizers_differ", [F(1), F(1, 2), F(1)], [[0, 1, 2]], [[1]]),
    ]
    result = {"schema": "heterogeneous-graph-independent-fraction-check-v1",
        "status": "passed", "checker_role": "independent scientific computation; contributor, not final non-author audit",
        "limitations": ["Finite exact diagnostics do not prove any universal theorem.",
                        "All comparisons enumerate fixed seed policies only; no adaptive-policy theorem is tested.",
                        "The integral F has no r^m product(a_j) density prefactor; coherence includes it.",
                        "Finite rewards use exact positive-series bounds, not unquantified numerical truncation.",
                        "Rate intervals are scaled by ln(2); lambda=1 fixes time units only."],
        "random_seed": SEED, "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "counts": COUNTS, "random_graph_cases": len(random_cases),
        "closed_formula_checks": formulas, "random_cases": random_cases, "examples": examples,
        "pool_candidate_algorithm": {
            "scope": "given positive root constants only; integration/root computation may remain exponential",
            "cases": pool_checks,
            "standalone_case_count": len(pool_checks),
            "including_three_physical_examples": len(pool_checks) + len(examples)}}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"status": result["status"], "random_graph_cases": len(random_cases),
        "assertions": sum(COUNTS.values()), "checks_by_kind": COUNTS,
        "pool_arrangement_cases": len(pool_checks) + len(examples),
        "examples": [{"name": e["name"], "rates": e["rates"],
                      "bin_best": e["bin_best"], "pool_best": e["pool_best"],
                      "finite_r_winners": e["finite_r_certified_unique_winners"]} for e in examples],
        "output": str(args.output)}, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
