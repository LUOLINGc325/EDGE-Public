#!/usr/bin/env python3
"""Exact author diagnostics for the dyadic cautious warm-start lemma.

Finite checks only; not a proof, independent review, or Lean certificate.
No third-party packages. All clean comparisons and regret use Fraction.
"""
from fractions import Fraction
from pathlib import Path
import json
import random


def parameters(T):
    D = (T - 1).bit_length()
    grid = 1 << D
    J = 0
    while (1 << (1 << J)) ** 2 < T:
        J += 1
    assert (1 << J) <= D
    steps = [1 << (D - (1 << (j + 1))) for j in range(J)] + [1]
    maximum_rounds = 1 + sum(1 << (1 << j) for j in range(J)) + (1 << (D - (1 << J)))
    assert (maximum_rounds - 1) ** 2 < 16 * T
    return D, grid, J, steps, maximum_rounds


def clean(T, v):
    D, grid, J, steps, maximum_rounds = parameters(T)
    quotes = []
    regret = Fraction(0)

    def quote(x):
        nonlocal regret
        p = Fraction(x, grid)
        assert 0 <= p <= 1
        sale = p <= v
        regret += v - (p if sale else 0)
        quotes.append(x)
        return sale

    first = grid // 2
    lo, hi = (first, grid) if quote(first) else (0, first)
    for j, step in enumerate(steps):
        assert (hi - lo) % step == 0
        origin = lo
        for p in range(origin + step, hi + 1, step):
            if not quote(p):
                lo, hi = p - step, p
                if j == J:
                    assert step == 1
                    leaf = lo
                    break
                break
        else:
            leaf = min(hi, grid - 1)
            break
        if j == J:
            break
    assert len(quotes) <= maximum_rounds
    assert 0 <= leaf < grid
    assert Fraction(leaf, grid) <= v
    assert v < Fraction(leaf + 1, grid) or (leaf == grid - 1 and v == 1)
    assert regret <= 2 * J + 4
    return len(quotes), regret


def all_reports(T):
    """Enumerate all distinct stopping histories, without exponential padding.

    Within a scan, only the first zero matters; all earlier bits are one.
    A terminal history is represented by its first bit and first-zero indices.
    """
    D, grid, J, steps, maximum_rounds = parameters(T)
    stats = {"terminal_histories": 0, "maximum_rounds": 0, "legal_leaves": set()}

    def finish(leaf, used):
        assert 0 <= leaf < grid
        assert used <= maximum_rounds
        stats["terminal_histories"] += 1
        stats["maximum_rounds"] = max(stats["maximum_rounds"], used)
        stats["legal_leaves"].add(leaf)

    def explore(lo, hi, j, used):
        step = steps[j]
        assert (hi - lo) % step == 0
        m = (hi - lo) // step
        finish(min(hi, grid - 1), used + m)  # all answers are one
        for k in range(1, m + 1):
            upper = lo + k * step
            lower = upper - step
            if j == J:
                finish(lower, used + k)
            else:
                explore(lower, upper, j + 1, used + k)

    explore(0, grid // 2, 0, 1)
    explore(grid // 2, grid, 0, 1)
    assert stats["legal_leaves"] == set(range(grid))
    stats["legal_leaf_count"] = len(stats.pop("legal_leaves"))
    return stats


def main():
    horizons = list(range(2, 65)) + [127, 128, 129, 255, 256, 257,
                                    1023, 1024, 1025, 4096, 4097, 65536]
    rng = random.Random(20261129)
    rows = []
    total_clean = 0
    total_histories = 0
    for T in horizons:
        D, grid, J, steps, maximum_rounds = parameters(T)
        if grid <= 2048:
            valuations = [Fraction(k, 2 * grid) for k in range(2 * grid + 1)]
        else:
            fixed = {0, 1, 2, grid - 2, grid - 1, grid, grid + 1,
                     2 * grid - 2, 2 * grid - 1, 2 * grid}
            sampled = {rng.randrange(2 * grid + 1) for _ in range(512)}
            valuations = [Fraction(k, 2 * grid) for k in sorted(fixed | sampled)]
        checks = [clean(T, v) for v in valuations]
        arbitrary = all_reports(T)
        max_regret = max(r for _, r in checks)
        rows.append({
            "T": T, "D": D, "J": J,
            "clean_valuations": len(valuations),
            "clean_max_regret_fraction": str(max_regret),
            "clean_bound": 2 * J + 4,
            "clean_max_rounds": max(n for n, _ in checks),
            "theoretical_max_rounds": maximum_rounds,
            "all_report_histories": arbitrary,
            "checks": "PASS"
        })
        total_clean += len(valuations)
        total_histories += arbitrary["terminal_histories"]
    result = {
        "kind": "author_exact_diagnostics_not_proof",
        "scope": "dyadic cautious-search endpoint, runtime, clean loss, and all stopping-report branches for listed finite horizons",
        "horizons": len(horizons),
        "clean_valuations_checked": total_clean,
        "arbitrary_report_terminal_histories_checked": total_histories,
        "arithmetic": "Python integers and fractions.Fraction",
        "random_seed_for_large_grid_subsamples": 20261129,
        "uniform_oracle_proof": False,
        "independent_audit": False,
        "lean_compilation": False,
        "result": "PASS",
        "rows": rows
    }
    output = Path(__file__).resolve().parent.parent / "results" / "warmstart_checks.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: result[k] for k in ["result", "horizons", "clean_valuations_checked", "arbitrary_report_terminal_histories_checked"]}))


if __name__ == "__main__":
    main()
