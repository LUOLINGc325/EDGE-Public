#!/usr/bin/env python3
"""Certify the eight-node example using integer and Fraction arithmetic only.

The numerical solver supplies candidates; correctness of its exit status is
irrelevant to this certificate. Feasibility, the channel, and every logarithm
bound are checked again independently. For x = 2**k * y, 1 <= y < 2, put
z = (y-1)/(y+1). The first N terms of 2*atanh(z) are a lower bound for log(y),
with remainder at most 2*z**(2*N+1)/((2*N+1)*(1-z*z)). The identical formula
at z=1/3 encloses log(2). Signed multiplication handles negative k.

The finite primal/dual inequalities of Section 8 then give an interval for
the original continuous-input capacity. All printed decimal endpoints are
rounded outwards using integer division. No floating point is used.
"""

from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "results/atomization_checks.json"
TARGET = ROOT / "results/capacity_interval_certificate.json"
N = 60
MASS_DIGITS = 36
OUTPUT_DIGITS = 45


def atanh_log_bounds(z):
    assert F(0) <= z <= F(1, 3)
    z2 = z * z
    power = z
    total = F(0)
    for n in range(N):
        total += 2 * power / (2 * n + 1)
        power *= z2
    remainder = 2 * power / ((2 * N + 1) * (1 - z2))
    return total, total + remainder


LOG2 = atanh_log_bounds(F(1, 3))


@lru_cache(maxsize=None)
def log_bounds(x):
    assert x > 0
    y, k = x, 0
    while y >= 2:
        y /= 2
        k += 1
    while y < 1:
        y *= 2
        k -= 1
    low, high = atanh_log_bounds((y - 1) / (y + 1))
    if k >= 0:
        return low + k * LOG2[0], high + k * LOG2[1]
    return low + k * LOG2[1], high + k * LOG2[0]


def decimal_bound(x, digits, upward=False):
    scale = 10 ** digits
    num = x.numerator * scale
    q = -((-num) // x.denominator) if upward else num // x.denominator
    sign = "-" if q < 0 else ""
    q = abs(q)
    return f"{sign}{q // scale}.{q % scale:0{digits}d}"


def main():
    raw = SOURCE.read_bytes()
    source = json.loads(raw)
    ex = source["eight_node_example"]
    A, d, b, budget = F(1), F(ex["d"]), F(ex["breakpoint"]), F(ex["budget"])
    grid = list(map(F, ex["grid"]))
    expected_grid = sorted({a + k*d for a in [F(0), b, A]
                            for k in range(-10, 11) if 0 <= a+k*d <= A})
    assert grid == expected_grid
    assert all(x+d in grid for x in grid if x+d <= A)
    assert all(x-d in grid for x in grid if x-d >= 0)
    cost = [abs(x-b) for x in grid]
    assert cost == list(map(F, ex["costs"]))
    # Every open grid cell is on a single affine branch of abs(x-b).
    assert b in grid
    endpoints = sorted(set(grid) | {x+d for x in grid})
    bins = list(zip(endpoints, endpoints[1:]))
    matrix = [[(v-u)/d if x <= (u+v)/2 <= x+d else F(0)
               for x in grid] for u, v in bins]
    assert matrix == [list(map(F, row)) for row in ex["finite_channel_matrix"]]
    assert all(sum(row[i] for row in matrix) == 1 for i in range(len(grid)))
    assert all(any(w > 0 for w in row) for row in matrix)

    initial = list(map(F, ex["exact_feasible_masses"]))
    assert sum(initial) == 1 and min(initial) >= 0
    assert sum(p*c for p, c in zip(initial, cost)) <= budget
    cheapest = grid.index(b)
    scale = 10 ** MASS_DIGITS
    p = [F((x.numerator*scale)//x.denominator, scale) if i != cheapest else F(0)
         for i, x in enumerate(initial)]
    p[cheapest] = 1-sum(p)
    assert sum(p) == 1 and min(p) >= 0
    actual_cost = sum(x*c for x, c in zip(p, cost))
    assert actual_cost <= budget
    Q = [sum(w*x for w, x in zip(row, p)) for row in matrix]
    assert sum(Q) == 1 and min(Q) > 0
    lam = F(ex["dual_lambda"])
    assert lam >= 0

    divergences = []
    for i in range(len(grid)):
        low, high = F(0), F(0)
        for row, q in zip(matrix, Q):
            w = row[i]
            if w:
                a, z = log_bounds(w/q)
                low += w*a
                high += w*z
        assert low <= high
        divergences.append((low, high))
    lower = sum(p[i]*divergences[i][0] for i in range(len(grid)))
    upper = lam*budget + max(divergences[i][1]-lam*cost[i] for i in range(len(grid)))
    assert 0 < lower <= upper
    assert upper-lower < F(1, 10**32)
    low_decimal = decimal_bound(lower, OUTPUT_DIGITS)
    high_decimal = decimal_bound(upper, OUTPUT_DIGITS, upward=True)
    assert F(low_decimal) <= lower <= upper <= F(high_decimal)
    width = F(high_decimal)-F(low_decimal)
    assert width < F(1, 10**32)

    result = {
        "schema": "rational-capacity-interval-v1",
        "status": "certified",
        "arithmetic": "Python integer and fractions.Fraction only; no floating point",
        "source_sha256": sha256(raw).hexdigest(),
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "input": {"A": str(A), "d": str(d), "cost": "abs(x-1/3)",
                  "budget": str(budget), "grid": list(map(str, grid))},
        "method": {"logarithm": "2*atanh series with rational positive-tail bound",
                   "terms": N, "mass_decimal_digits": MASS_DIGITS,
                   "output_decimal_digits": OUTPUT_DIGITS,
                   "lower": "sum_i p_i D(W_i || Wp), using lower log bounds",
                   "upper": "lambda*B + max_i(D(W_i || Q)-lambda*c_i), using upper log bounds",
                   "continuous_domain_transfer": "translation-closed grid; cost is affine on each cell"},
        "feasibility": {"probability_sum": str(sum(p)), "all_nonnegative": min(p) >= 0,
                        "actual_cost": str(actual_cost), "budget_slack": str(budget-actual_cost),
                        "all_output_rows_positive": min(Q) > 0},
        "candidate": {"masses": list(map(str, p)), "costs": list(map(str, cost)),
                      "channel": [[str(w) for w in row] for row in matrix],
                      "output": list(map(str, Q)), "lambda": str(lam)},
        "capacity_nats": {"lower_outward": low_decimal, "upper_outward": high_decimal,
                          "outward_interval_width": str(width),
                          "width_less_than": "1/10^32"},
        "distinct_log_arguments": log_bounds.cache_info().currsize,
        "solver_status_dependency": False,
        "scope": "The certificate encloses capacity; it does not assert the candidate is exactly optimal or constitute a Lean proof."
    }
    TARGET.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n")
    print(json.dumps({"status": result["status"], "capacity_nats": result["capacity_nats"],
                      "distinct_log_arguments": result["distinct_log_arguments"]}, indent=2))


if __name__ == "__main__":
    main()
