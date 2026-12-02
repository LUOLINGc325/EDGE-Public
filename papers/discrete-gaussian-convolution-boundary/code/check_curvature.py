#!/usr/bin/env python3
"""Exact finite checks and explicitly numerical diagnostics for curvature.md.

No numerical item is a substitute for the universal written proofs.
Run from this directory: python check_curvature.py
"""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
from random import Random

import mpmath as mp
import numpy as np
from scipy.optimize import brentq


def convolution(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def law(us):
    masses = [F(1)]
    for u in us:
        masses = convolution(masses, [u / 2, 1 - u, u / 2])
    return masses


def central_ratio(us):
    masses = law(us)
    n = len(us)
    assert masses[n - 1] == masses[n + 1] > 0
    assert sum(masses) == 1
    assert sum((i - n) ** 2 * x for i, x in enumerate(masses)) == sum(us)
    return masses[n] / masses[n + 1]


def concentrated(us):
    v = sum(us)
    m = int(2 * v)
    r = v - F(m, 2)
    return [F(1, 2)] * m + ([r] if r else [])


def lower_ratio(v):
    m = int(2 * v)
    r = v - F(m, 2)
    return (m + 1 - r) * (m + 2) / (m * (m + 2) + r * (1 - m))


def mp_fraction(x):
    return mp.mpf(x.numerator) / x.denominator


def gaussian(q, c):
    grid = np.arange(-12, 13, dtype=float)
    logw = -q * (grid - c) ** 2 / 2
    probs = np.exp(logw - logw.max())
    probs /= probs.sum()
    mean = float(grid @ probs)
    variance = float(((grid - mean) ** 2) @ probs)
    return probs, mean, variance


def main():
    rng = Random(202611270313)
    mp.mp.dps = 80
    counts = {
        "exact_lower_envelope": 0,
        "exact_extremizer_formula": 0,
        "exact_pair_monotonicity": 0,
        "bessel_upper_numeric_80_digit": 0,
        "fixed_variance_gaussian_numeric": 0,
    }
    min_upper_ratio_gap = mp.inf
    for n in range(1, 21):
        for _ in range(30):
            us = [F(rng.randint(1, 30), 60) for _ in range(n)]
            v = sum(us)
            actual = central_ratio(us)
            low = lower_ratio(v)
            assert actual >= low
            counts["exact_lower_envelope"] += 1
            assert central_ratio(concentrated(us)) == low
            counts["exact_extremizer_formula"] += 1
            up = mp.besseli(0, mp_fraction(v)) / mp.besseli(1, mp_fraction(v))
            gap = up - mp_fraction(actual)
            assert gap > 0
            min_upper_ratio_gap = min(min_upper_ratio_gap, gap)
            counts["bessel_upper_numeric_80_digit"] += 1
            if n > 1:
                a, b = us[0], us[1]
                s = a + b
                replacement = [s, F(0)] if s <= F(1, 2) else [F(1, 2), s - F(1, 2)]
                other = [u for u in replacement + us[2:] if u]
                assert central_ratio(other) <= actual
                counts["exact_pair_monotonicity"] += 1

    # Exact half-integer junction checks and elementary low-variance formula.
    for m in range(1, 25):
        v = F(m, 2)
        assert lower_ratio(v) == F(m + 1, m)
        preceding_endpoint = (m - F(1, 2)) * (m + 1) / ((m - 1) * (m + 1) + F(1, 2) * (2 - m))
        assert preceding_endpoint == lower_ratio(v)
        counts["exact_extremizer_formula"] += 1
    for v in [F(1, 100), F(1, 10), F(1, 3), F(1, 2)]:
        assert lower_ratio(v) == 2 * (1 - v) / v
        counts["exact_extremizer_formula"] += 1

    diagnostics = []
    for u in (0.02, 0.1, 0.25, 0.49, 0.5):
        # At the u=1/2 endpoint, q=64 tail corrections are below double
        # precision; use q<=32 so the strict endpoint bracket is visible.
        for q in ((16.0, 24.0, 32.0) if u == 0.5 else (16.0, 32.0, 64.0)):
            target = u / 2
            assert gaussian(q, 0)[2] < target < gaussian(q, 0.5)[2]
            c = brentq(lambda z: gaussian(q, z)[2] - target, 0, 0.5, xtol=1e-14)
            probs, mean, var = gaussian(q, c)
            pair = np.convolve(probs, probs[::-1])
            center = len(probs) - 1
            ratio = pair[center] / pair[center + 1]
            limiting_ratio = 2 * (1 - u) / u
            assert abs(2 * var - u) < 2e-12
            assert ratio > limiting_ratio - 5e-11
            diagnostics.append({"u": u, "q": q, "c": c, "pair_variance": 2 * var,
                                "central_ratio": float(ratio), "limit_ratio": limiting_ratio,
                                "absolute_ratio_gap": float(ratio - limiting_ratio)})
            counts["fixed_variance_gaussian_numeric"] += 1

    here = Path(__file__).resolve().parent
    report = {
        "kind": "finite_exact_checks_and_numerical_diagnostics",
        "written_proof": "Part IV of paper.md",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "seed": 202611270313,
        "counts": counts,
        "failures": 0,
        "minimum_numeric_bessel_ratio_gap": str(min_upper_ratio_gap),
        "gaussian_diagnostics": diagnostics,
        "limitations": [
            "Finite checks do not establish the universal inequalities or novelty.",
            "Bessel comparisons use 80-digit mpmath arithmetic and are not interval certificates.",
            "Gaussian diagnostics truncate to [-12,12] and use floating point root finding; the exact fixed-variance existence theorem is proved in Part IV of the manuscript.",
            "No nonsymmetric full-variance envelope is asserted.",
        ],
    }
    (here / "curvature_checks.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"counts": counts, "failures": 0, "output": "curvature_checks.json"}, indent=2))


if __name__ == "__main__":
    main()
