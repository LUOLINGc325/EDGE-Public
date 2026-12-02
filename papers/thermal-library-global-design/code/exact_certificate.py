#!/usr/bin/env python3
"""Portable exact arithmetic certificate; Python standard library only.

Run: python exact_certificate.py --output results
The output certifies finite rational identities and strict inequalities.  The
accompanying paper supplies the analytic shooting and universal-bound arguments.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
import json
from pathlib import Path

# Polynomials use ascending coefficients and exact fractions.
def trim(p):
    q = [F(a) for a in p]
    while len(q) > 1 and q[-1] == 0:
        q.pop()
    return tuple(q)


def add(p, q):
    r = [F(0)] * max(len(p), len(q))
    for i, a in enumerate(p):
        r[i] += a
    for i, a in enumerate(q):
        r[i] += a
    return trim(r)


def scale(a, p):
    return trim([F(a) * b for b in p])


def sub(p, q):
    return add(p, scale(-1, q))


def mul(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return trim(r)


def square(p):
    return mul(p, p)


def derivative(p):
    return trim([i * p[i] for i in range(1, len(p))] or [0])


def evaluate(p, t):
    value = F(0)
    for a in reversed(p):
        value = value * t + a
    return value


def rational_list(values):
    return [str(a) for a in values]


def build_certificate():
    one, t = (F(1),), (F(0), F(1))
    half_shift = (F(-1, 2), F(1))
    three_quarter_shift = (F(-3, 4), F(1))
    c = F(2000, 807)
    p = mul(mul(t, sub(one, t)), square(half_shift))
    b = sub(t, scale(c, p))
    k = derivative(b)
    checks = []

    def check(label, truth):
        if not truth:
            raise AssertionError(label)
        checks.append({"claim": label, "passed": True})

    # Identity 1 proves k(T)>=307/807 for 0<=T<=1.
    positivity_left = sub(k, (F(307, 807),))
    positivity_right = scale(
        F(1000, 807),
        mul(t, add(scale(8, square(three_quarter_shift)), (F(1, 2),))),
    )
    check("positive-conductivity identity: exact coefficient equality",
          positivity_left == positivity_right)

    # Identity 2, together with the product defining P, proves 0<=P<=1/64.
    upper_identity = sub(
        (F(1, 64),), square(sub(square(half_shift), (F(1, 8),)))
    )
    check("quartic-envelope identity: exact coefficient equality", p == upper_identity)
    check("primitive endpoints B(0)=0 and B(1)=1",
          evaluate(b, F(0)) == 0 and evaluate(b, F(1)) == 1)
    check("strictly positive conductivity floor", F(307, 807) > 0)

    def B(q):
        return evaluate(b, q)

    u, v = F(1, 4), F(4, 5)
    alpha_left, alpha_right = (1-u)/B(u), v/(1-B(v))
    check("unequal-interface bilayer length match",
          alpha_left == alpha_right == F(1076, 317))
    ratio = (1-u)/v
    check("unequal-interface directional ratio 15/16", ratio == F(15, 16))
    check("reflected bilayer diodicity 16/15", 1/ratio == F(16, 15))
    check("coincident interface at 1/2 is feasible and nonrectifying",
          B(F(1, 2)) == F(1, 2))

    dmax = c/F(64)
    upper = (1+dmax)/(1-dmax)
    check("primitive deficit bound below one", 0 < dmax < 1)
    check("universal bilayer upper bound reduced fraction",
          upper == F(3353, 3103))

    reverse = [F(0), F(7, 40), F(1, 2), F(13, 15), F(1)]
    lengths = [B(reverse[1]), reverse[2]-reverse[1],
               B(reverse[3])-B(reverse[2]), reverse[4]-reverse[3]]
    check("four positive layer lengths", all(a > 0 for a in lengths))
    check("reverse current exactly one in each layer",
          lengths == [F(47243, 344320), F(13, 40),
                      F(214511, 653670), F(2, 15)])
    q = F(23, 20)
    first_lower = F(7, 8)
    second_lower = first_lower - q*lengths[1]
    last_drop = q*lengths[3]
    gap1 = 1-q*lengths[0]-B(first_lower)
    gap3 = B(second_lower)-q*lengths[2]-B(last_drop)
    check("first-layer strictly positive rational residual",
          gap1 == F(36711, 6886400) and gap1 > 0)
    check("third-layer strictly positive rational residual",
          gap3 == F(24613820381, 2677432320000) and gap3 > 0)
    check("trial intermediate bounds lie inside reservoir interval",
          0 < last_drop < second_lower < first_lower < 1)
    check("strict architectural separation", q-upper == F(4309, 62060) > 0)

    return {
        "schema": "thermal-library-exact-certificate-v1",
        "verification_kind": "exact rational coefficient and inequality checks",
        "interpretation": (
            "The rational computations support the proof in the accompanying text. "
            "The universal bilayer and shooting conclusions also use those analytic arguments. "
            "No numerical optimality or interval enclosure is claimed."
        ),
        "conductivity_floor": "307/807",
        "polynomials_ascending_coefficients": {
            "P": rational_list(p), "B": rational_list(b), "k1": rational_list(k)
        },
        "identities": [
            {
                "formula": "k1(T)-307/807=(1000/807)*T*(8*(T-3/4)^2+1/2)",
                "left_coefficients": rational_list(positivity_left),
                "right_coefficients": rational_list(positivity_right),
            },
            {
                "formula": "P(T)=1/64-((T-1/2)^2-1/8)^2",
                "left_coefficients": rational_list(p),
                "right_coefficients": rational_list(upper_identity),
            },
        ],
        "bilayer_counterexample": {
            "forward_interface": str(u), "reverse_interface": str(v),
            "length_ratio": str(alpha_left), "forward_to_reverse": str(ratio),
            "reflected_diodicity": str(1/ratio),
            "unique_coincident_interface": "1/2", "coincident_diodicity": "1",
        },
        "universal_bilayer_bound": {
            "deficit_maximum": str(dmax), "upper_bound": str(upper),
            "formula": "D=(1+d(v))/(1-d(w))<=(1+dmax)/(1-dmax), w=1-u",
            "scope": "Both material orders, all positive layer lengths; one-material limits have D=1.",
        },
        "four_layer_certificate": {
            "material_order": [1, 0, 1, 0],
            "reverse_interfaces": rational_list(reverse),
            "lengths": rational_list(lengths),
            "length_sum": str(sum(lengths)),
            "length_fractions": rational_list([a/sum(lengths) for a in lengths]),
            "reverse_current": "1",
            "strict_diodicity_lower_bound": str(q),
            "first_forward_lower_bound": str(first_lower),
            "second_forward_lower_bound": str(second_lower),
            "last_layer_temperature_drop": str(last_drop),
            "positive_first_residual": str(gap1),
            "positive_third_residual": str(gap3),
            "strict_separation_margin": str(q-upper),
        },
        "checks": checks,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("results"),
                        help="Output directory (default: results relative to the working directory)")
    args = parser.parse_args()
    certificate = build_certificate()
    args.output.mkdir(parents=True, exist_ok=True)
    target = args.output / "exact_certificate.json"
    target.write_text(json.dumps(certificate, indent=2) + "\n", encoding="utf-8")
    print(f"Exact certificate saved: {target}")
    print("All exact coefficient comparisons and rational inequality checks passed.")


if __name__ == "__main__":
    main()
