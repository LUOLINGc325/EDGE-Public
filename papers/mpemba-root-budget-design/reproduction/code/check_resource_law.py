#!/usr/bin/env python3
"""Exact finite diagnostics for research/resource_law.md.

Uses rational arithmetic throughout the primary checks. Independently
constructs the inverse path from sorted polynomial coefficients and compares
its rates with the closed energy-label formulas. No finite sample is used
as a substitute for a universal theorem.
"""

from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import math
import random


ROOT = Path(__file__).resolve().parents[1]


def polynomial(roots):
    coeff = [F(1)]
    for root in roots:
        out = [F(0)] * (len(coeff) + 1)
        for j, value in enumerate(coeff):
            out[j] -= root * value
            out[j + 1] += value
        coeff = out
    return coeff


def elem2(roots):
    return sum((roots[i] * roots[j]
                for i in range(len(roots)) for j in range(i)), F(0))


def pair_string(x):
    return f"{x.numerator}/{x.denominator}"


def single_valley(order):
    pos = order.index(0)
    return (all(order[i] > order[i + 1] for i in range(pos))
            and all(order[i] < order[i + 1]
                    for i in range(pos, len(order) - 1)))


def check_one(y, target, label, records):
    m = len(target)
    assert m >= 2
    assert F(0) < y < F(1)
    assert all(F(0) < r < F(1) and r != y for r in target)
    roots = [y] + list(target)
    e2 = elem2(roots)
    assert e2 < 1, (label, "not in admitted algebraic regime")
    coeff = polynomial(roots)
    d = m + 1
    b = [abs(v) for v in coeff]
    assert all(coeff[j] == (-1) ** (d - j) * b[j]
               and b[j] > 0 for j in range(d + 1))
    assert all(b[j - 2] < b[j] for j in range(2, d + 1))

    # Independent prefix completion in sorted-eigenfunction order.
    order = sorted(range(d + 1), key=coeff.__getitem__)
    assert all(coeff[order[i]] < coeff[order[i + 1]]
               for i in range(d))
    assert single_valley(order)
    edges = {tuple(sorted((order[i], order[i + 1])))
             for i in range(d)}
    expected_edges = {(0, 1)} | {(j - 2, j) for j in range(2, d + 1)}
    assert edges == expected_edges
    Z = sum((y ** j for j in range(d + 1)), F(0))
    pi = [y ** j / Z for j in range(d + 1)]
    assert sum((pi[j] * coeff[j] for j in range(d + 1)), F(0)) == 0
    rates_prefix = {}
    prefix = F(0)
    for index in range(d):
        left, right = order[index:index + 2]
        prefix += pi[left] * coeff[left]
        c = -prefix / (coeff[right] - coeff[left])
        assert c > 0
        rates_prefix[left, right] = c / pi[left]
        rates_prefix[right, left] = c / pi[right]

    # Closed resource formulas, without reusing the prefix calculation.
    t = [y / r for r in target]
    S = math.prod(1 + x for x in t)
    Q = S / (1 + y + sum(t))
    B = 1 / (1 - e2)
    R = {1: Q}
    for j in range(2, d + 1):
        numerator = sum((b[k] * y ** (k - j)
                         for k in range(j, d + 1, 2)), F(0))
        R[j] = numerator / (b[j] - b[j - 2])
    rates_closed = {(1, 0): Q, (0, 1): y * Q}
    for j in range(2, d + 1):
        rates_closed[j, j - 2] = R[j]
        rates_closed[j - 2, j] = y * y * R[j]
    assert rates_prefix == rates_closed
    assert R[d] == B
    assert R[m] < F(3, 2)

    # Stationarity, detailed balance and exact spectral-gap eigenpair.
    # Identifying this eigenvalue as the spectral gap still uses the proof.
    for (i, j), rate in rates_closed.items():
        assert pi[i] * rate == pi[j] * rates_closed[j, i]
    for i in range(d + 1):
        applied = sum((rate * (coeff[j] - coeff[i])
                       for (source, j), rate in rates_closed.items()
                       if source == i), F(0))
        assert applied == -coeff[i]

    values = list(rates_closed.values())
    max_rate, min_rate = max(values), min(values)
    D = max_rate / min_rate
    M = max(Q, B)
    assert M <= max_rate <= 6 * M
    assert y * y / 2 <= min_rate <= 3 * y * y / 2
    assert F(2, 3) * M / (y * y) <= D <= 12 * M / (y * y)
    assert D >= 1 / (y * y)

    records.append({
        "label": label,
        "target_count_with_multiplicity": m,
        "y": pair_string(y),
        "target_roots": [pair_string(x) for x in target],
        "E2": pair_string(e2),
        "Q": pair_string(Q),
        "B": pair_string(B),
        "path_energy_labels": order,
        "directed_rate_count": len(values),
        "dynamic_range": pair_string(D),
        "dynamic_range_approx": float(D),
        "D_over_resource_proxy_approx": float(D * y * y / M),
        "checks": "all_exact_pass",
    })
    return D


def main():
    records = []
    for m in range(2, 25):
        q = F(1, m)
        D = check_one(q * q, [q] * m,
                      f"quartic_m{m}", records)
        assert F(m ** 4, 162) <= D <= 24 * m ** 4

    for a in (2, 3, 4):
        for m in (2, 3, 5, 8, 12):
            q = F(1, 4 * m)
            D = check_one(q ** a, [q] * m,
                          f"hot_integer_a{a}_m{m}", records)
            assert D >= F(m ** 4, 162)

    # Rational a = 3/2 and 5/4, with perfect-power q.
    for denominator, numerator in ((2, 3), (4, 5)):
        for m in (2, 3, 5, 8, 12):
            base = F(1, 4 * m)
            q, y = base ** denominator, base ** numerator
            D = check_one(y, [q] * m,
                          f"hot_a{numerator}_{denominator}_m{m}", records)
            assert D >= F(m ** 4, 162)

    # Rational a = 1/2 and 3/4: inverse targets.
    for denominator, numerator in ((2, 1), (4, 3)):
        for m in (2, 3, 5, 8, 12):
            base = F(1, 4 * m)
            q, y = base ** denominator, base ** numerator
            D = check_one(y, [q] * m,
                          f"cold_a{numerator}_{denominator}_m{m}", records)
            assert D >= F(m ** 4, 162)

    rng = random.Random(20261129)
    for index in range(120):
        m = rng.randrange(2, 13)
        target = [F(rng.randrange(1, 51), 100 * m) for _ in range(m)]
        y = F(rng.randrange(1, 91), 100)
        if y in target:
            y = F(91, 101)
        # Root rescaling is deterministic and preserves exact arithmetic.
        while elem2([y] + target) >= F(99, 100):
            target = [r / 2 for r in target]
        check_one(y, target, f"heterogeneous_{index:03d}", records)

    # Exact boundary and a strict inadmissible example.
    boundary = [F(2, 3), F(3, 5), F(9, 19)]
    assert elem2(boundary) == 1
    bc = polynomial(boundary)
    assert bc[-1] == bc[-3]
    inadmissible = [F(7, 10), F(3, 5), F(1, 2)]
    assert elem2(inadmissible) > 1
    ic = polynomial(inadmissible)
    assert not single_valley(sorted(range(len(ic)), key=ic.__getitem__))

    report = {
        "schema_version": 1,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "arithmetic": "fractions.Fraction; approximate output is display only",
        "random_seed": 20261129,
        "exact_admissible_cases": len(records),
        "exact_boundary_cases": 1,
        "exact_inadmissible_cases": 1,
        "all_checks_passed": True,
        "universal_claims_proved_by_finite_checks": False,
        "implementation_comparison": "independent sorted-prefix completion versus closed energy-label formulas",
        "records": records,
    }
    out = ROOT / "results" / "resource_law_exact.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k != "records"},
                     indent=2))


if __name__ == "__main__":
    main()
