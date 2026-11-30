"""Exact scope check in the original successive-sampling model.

This independently replays the known N=4, m=3, two-heavy-rate example.
It is a source-consistency check, not a novelty claim or a numerical theorem.
Only Python's standard library is used.
"""
from fractions import Fraction
from itertools import permutations
import json


def hit_probability(p, m):
    assert sum(p) == 1 and all(x > 0 for x in p)
    result = Fraction(0)
    for sequence in permutations(range(len(p)), m):
        probability = Fraction(1)
        selected_mass = Fraction(0)
        for index in sequence:
            probability *= p[index] / (1 - selected_mass)
            selected_mass += p[index]
        result += probability * selected_mass
    return result


def main():
    tied = tuple(map(Fraction, ("9/20", "9/20", "1/20", "1/20")))
    spread = tuple(map(Fraction, ("46/100", "44/100", "5/100", "5/100")))
    a, b = sorted(spread, reverse=True), sorted(tied, reverse=True)
    partial_differences = [sum(a[:k]) - sum(b[:k]) for k in range(1, len(a))]
    assert all(x >= 0 for x in partial_differences)
    ht, hs = hit_probability(tied, 3), hit_probability(spread, 3)
    assert hs < ht
    assert ht == Fraction(3919, 4180)
    assert hs == Fraction(1335487091, 1424430000)
    assert hs - ht == -Fraction(13499, 15668730000)
    print(json.dumps({
        "model": "exact successive sampling without replacement",
        "N": 4, "m": 3,
        "tied": list(map(str, tied)), "spread": list(map(str, spread)),
        "majorization_partial_sum_differences": list(map(str, partial_differences)),
        "hit_tied": str(ht), "hit_spread": str(hs),
        "hit_difference_spread_minus_tied": str(hs - ht),
        "strict_counterexample": True,
        "interpretation": "Version-specific caution for the 1998 preprint's m=3 positive statement; does not establish what the 1999 published article says.",
        "novelty": "None claimed. The two-heavy family is present in Makowski–Vanichpun (2004), Section 13.1."
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
