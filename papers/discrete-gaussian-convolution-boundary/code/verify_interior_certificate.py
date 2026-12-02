"""Exact infinite-support mode certificate for the K5 centre (2,1,1,1,1).

The finite degree range is checked with integer perfect-matching counts.
The infinite complement is bounded by its entire Poisson degree-layer mass.
This proves one orbit of full-Jensen centres, not the full K5 conjecture.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
from math import factorial
from pathlib import Path
import json

@lru_cache(None)
def matching_count_sorted(d):
    assert tuple(sorted(d, reverse=True)) == d
    if min(d) < 0 or sum(d) % 2 or 2*d[0] > sum(d):
        return 0
    if d[0] == 0:
        return 1
    total = 0
    for j in range(1, 5):
        if d[j]:
            child = list(d)
            child[0] -= 1
            child[j] -= 1
            total += d[j]*matching_count_sorted(tuple(sorted(child, reverse=True)))
    return total

def coefficient(d):
    value = Fraction(matching_count_sorted(tuple(sorted(d, reverse=True))), 1)
    for degree in d:
        value /= factorial(degree)
    return value

def partitions(total, length, upper):
    """Every nonincreasing nonnegative length-tuple exactly once."""
    if not length:
        if total == 0:
            yield ()
        return
    lower = (total + length - 1)//length
    for first in range(min(total, upper), lower - 1, -1):
        for rest in partitions(total-first, length-1, first):
            yield (first,) + rest

def multiplicity(rest):
    result = factorial(len(rest))
    for n in Counter(rest).values():
        result //= factorial(n)
    return result

def main():
    target = (2, 1, 1, 1, 1)
    ratio = Fraction(3, 2)
    scale = Fraction(1, 2)
    cutoff = 14
    target_value = coefficient(target)*ratio**target[0]*scale**3
    assert target_value == Fraction(27, 16)
    activity_sum = 4*ratio*scale + 6*scale
    assert activity_sum == 6
    assert activity_sum**cutoff/Fraction(factorial(cutoff)) < 1 < target_value
    assert activity_sum/Fraction(cutoff+1) < 1
    records = []
    ties = []
    checked = 0
    represented = 0
    for r in range(cutoff):
        degree_mass = Fraction(0)
        degree_max = Fraction(0)
        reps = 0
        actual = 0
        for first in range(r+1):
            for rest in partitions(2*r-first, 4, r):
                d = (first,) + rest
                c = coefficient(d)
                assert c > 0
                value = c*ratio**first*scale**r
                assert value <= target_value, (d, c, value, target_value)
                copies = multiplicity(rest)
                degree_mass += copies*value
                degree_max = max(degree_max, value)
                reps += 1
                actual += copies
                if value == target_value:
                    ties.append(d)
        assert degree_mass == activity_sum**r/Fraction(factorial(r))
        checked += reps
        represented += actual
        records.append({"degree": r, "representatives": reps,
                        "represented_points": actual,
                        "maximum_tilted_coefficient": str(degree_max),
                        "entire_layer_mass": str(degree_mass)})
    assert ties == [target]

    # Independent generating-polynomial enumeration on a nontrivial prefix.
    edges = []
    for i, j in combinations(range(5), 2):
        e = [0]*5
        e[i] = e[j] = 1
        edges.append(tuple(e))
    table = {(0,)*5: 1}
    independent_checks = 0
    for r in range(7):
        for d, c in table.items():
            assert coefficient(d) == Fraction(c, factorial(r))
            independent_checks += 1
        if r == 6:
            break
        next_table = defaultdict(int)
        for d, c in table.items():
            for e in edges:
                next_table[tuple(x+y for x, y in zip(d, e))] += c
        table = dict(next_table)

    # A concrete wrong tilt must fail the intended global-mode check.
    wrong_target = coefficient(target)*ratio**target[0]
    negative_control = (4, 3, 3, 3, 3)
    wrong_competitor = coefficient(negative_control)*ratio**negative_control[0]
    assert wrong_competitor > wrong_target

    result = {
        "status": "PASS_exact_finite_certificate_with_analytic_infinite_tail",
        "full_K5_Jensen_proved": False,
        "verified_centres": [list(target)],
        "coordinate_permutations_also_valid": True,
        "target_coefficient": str(coefficient(target)),
        "tilt": {"vertex_1_ratio": str(ratio), "per_degree_scale": str(scale)},
        "target_tilted_mass": str(target_value),
        "finite_degrees": [0, cutoff-1],
        "finite_representatives_checked": checked,
        "finite_points_represented": represented,
        "equalities": [list(x) for x in ties],
        "infinite_tail": {
            "first_degree": cutoff,
            "entire_layer_mass_formula": "6^q/q!",
            "first_layer_mass": str(activity_sum**cutoff/Fraction(factorial(cutoff))),
            "successive_ratio_at_first_step": str(activity_sum/Fraction(cutoff+1)),
            "all_later_ratios_smaller": True,
        },
        "independent_polynomial_recurrence_max_degree": 6,
        "independent_coefficient_comparisons": independent_checks,
        "negative_control": {
            "wrong_per_degree_scale": "1",
            "competitor": list(negative_control),
            "target_mass": str(wrong_target),
            "competitor_mass": str(wrong_competitor),
            "wrong_claim_rejected": True,
        },
        "layers": records,
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "arithmetic": "Python exact integers and fractions.Fraction; no floating comparisons",
        "kernel_formalization": False,
    }
    output = Path(__file__).with_name("interior_certificate_result.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k:v for k,v in result.items() if k != "layers"}, indent=2))

if __name__ == "__main__":
    main()
