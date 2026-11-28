#!/usr/bin/env python3
"""Exact monomial-support certificates; no SU(7) optimization claim.

Primary finite certificate: all 7! permutation graphs, evaluated by an
independent additive-cube predicate. A separately written correlation-bin
implementation checks all 120 output-affine representatives and weighted
Gaussian-integer phase examples. Floating FFT values are diagnostics only.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations
from pathlib import Path
import json
import math

import numpy as np


def graph_numerator(f, weights=None, phase_quarters=None):
    """Integer numerator of F for Gaussian-integer phased graph amplitudes."""
    p = len(f)
    weights = [1] * p if weights is None else list(weights)
    phase_quarters = [0] * p if phase_quarters is None else list(phase_quarters)
    total = 0
    for a in range(p):
        for v in range(p):
            bins = defaultdict(lambda: [0, 0])
            for j in range(p):
                ja, jv, jav = (j+a) % p, (j+v) % p, (j+a+v) % p
                c, d = (f[ja]-f[j]) % p, (f[jv]-f[j]) % p
                if (f[jav]-f[j]-c-d) % p:
                    continue
                q = (phase_quarters[j]-phase_quarters[ja]
                     - phase_quarters[jv]+phase_quarters[jav]) % 4
                w = weights[j]*weights[ja]*weights[jv]*weights[jav]
                if q == 0:
                    bins[c, d][0] += w
                elif q == 1:
                    bins[c, d][1] += w
                elif q == 2:
                    bins[c, d][0] -= w
                else:
                    bins[c, d][1] -= w
            total += sum(x*x+y*y for x, y in bins.values())
    return total


def cube_predicate_indices(p):
    j, a, b, c = np.indices((p, p, p, p), dtype=np.int64).reshape(4, -1)
    return [(j+s) % p for s in (0, a, b, c, a+b, a+c, b+c, a+b+c)]


def independent_cube_count(f, indices):
    """Count affine cubes in the graph directly; no bins/correlations."""
    vals = np.asarray(f, dtype=np.int64)
    x, xa, xb, xc, xab, xac, xbc, xabc = (vals[i] for i in indices)
    p = len(f)
    good = ((xab-xa-xb+x) % p == 0)
    good &= ((xac-xa-xc+x) % p == 0)
    good &= ((xbc-xb-xc+x) % p == 0)
    good &= ((xabc-xa-xb-xc+2*x) % p == 0)
    return int(np.count_nonzero(good))


def legendre(a, p):
    r = pow(a % p, (p-1)//2, p)
    return -1 if r == p-1 else r


def inverse_permutation(p):
    return (0,) + tuple(pow(x, -1, p) for x in range(1, p))


def fft_original_value(f, weights, quarters):
    p = len(f)
    A = np.zeros((p, p), dtype=np.complex128)
    for j in range(p):
        A[j, f[j]] = weights[j] * (1j ** quarters[j])
    A /= np.linalg.norm(A)
    value = 0.0
    for a in range(p):
        for c in range(p):
            B = A*np.conjugate(np.roll(A, (-a, -c), axis=(0, 1)))
            value += float(np.sum(np.abs(np.fft.fft2(B))**4))/(p*p)
    return value


def main():
    p = 7
    indices = cube_predicate_indices(p)
    all_values = {}
    for f in permutations(range(p)):
        all_values[f] = independent_cube_count(f, indices)
    histogram = Counter(all_values.values())
    expected = {2401: 42, 433: 294, 385: 882, 337: 882,
                261: 1764, 241: 588, 205: 588}
    if histogram != expected:
        raise AssertionError((histogram, expected))
    normalized = [(0, 1)+tail for tail in permutations(range(2, p))]
    primary_histogram = Counter()
    for f in normalized:
        primary = graph_numerator(f)
        if primary != all_values[f]:
            raise AssertionError((f, primary, all_values[f]))
        primary_histogram[primary] += 1
    if any(histogram[t] != 42*c for t, c in primary_histogram.items()):
        raise AssertionError("output-affine reduction failed")
    affine = {tuple((a*x+b) % p for x in range(p))
              for a in range(1, p) for b in range(p)}
    if {f for f, n in all_values.items() if n == p**4} != affine:
        raise AssertionError("affine equality classification failed")
    inv = inverse_permutation(p)
    inverse_orbit = {tuple((a*inv[(x-b) % p]+c) % p for x in range(p))
                     for a in range(1, p) for b in range(p) for c in range(p)}
    top_nonaffine = {f for f, n in all_values.items() if n == 433}
    if inverse_orbit != top_nonaffine or len(inverse_orbit) != 294:
        raise AssertionError("non-affine equality classification failed")

    weights_examples = [list(range(1, 8)), [1, 1, 2, 2, 3, 3, 4],
                        [1, 2, 1, 3, 1, 4, 1], [1]*7, [0, 1, 0, 2, 1, 0, 1]]
    phase_examples = [[0]*7, [0, 1, 2, 3, 0, 2, 1]]
    weighted_checks = 0
    for weights in weights_examples:
        H = graph_numerator(tuple(range(7)), weights)
        for f in normalized:
            for phase in phase_examples:
                actual = graph_numerator(f, weights, phase)
                if actual > H:
                    raise AssertionError((f, weights, phase, actual, H))
                if f not in affine and H-actual < 1968*min(weights)**8:
                    raise AssertionError("sharp minimum-amplitude bound failed")
                weighted_checks += 1

    reciprocal = []
    for prime in [5, 7, 11, 13, 17, 19, 23, 29, 31]:
        actual = graph_numerator(inverse_permutation(prime))
        formula = 6*prime**2+8*prime-13+16*(prime-1)*legendre(-3, prime)
        if actual != formula:
            raise AssertionError((prime, actual, formula))
        reciprocal.append({"p": prime, "chi_minus_three": legendre(-3, prime),
                           "exact_numerator": actual,
                           "normalized_value": str(Fraction(actual, prime**4))})

    rng = np.random.default_rng(20261125)
    fft_diagnostics = []
    for i in range(12):
        f = tuple(int(x) for x in rng.permutation(7))
        weights = [int(x) for x in rng.integers(1, 8, size=7)]
        quarters = [int(x) for x in rng.integers(0, 4, size=7)]
        exact = Fraction(graph_numerator(f, weights, quarters), sum(w*w for w in weights)**4)
        floating = fft_original_value(f, weights, quarters)
        error = abs(float(exact)-floating)
        if error > 2e-12:
            raise AssertionError((i, exact, floating))
        fft_diagnostics.append({"permutation": f, "weights": weights,
                                "phase_quarters": quarters, "exact": str(exact),
                                "fft_error": error})
    report = {
        "scope": "Monomial local unitaries only; not arbitrary SU(7) local unitaries.",
        "exact_all_permutations": math.factorial(7),
        "independent_cube_count_histogram": dict(sorted(histogram.items())),
        "correlation_bin_representatives": len(normalized),
        "normalized_histogram": dict(sorted(primary_histogram.items())),
        "all_affine_equalizers": len(affine),
        "best_nonaffine_numerator": 433,
        "best_nonaffine_value": "433/2401",
        "best_nonaffine_count": len(top_nonaffine),
        "inverse_affine_orbit_exactly_equals_maximizers": True,
        "inverse_canonical": list(inv),
        "sharp_minimum_amplitude_gap_constant": 1968,
        "weighted_gaussian_integer_phase_checks": weighted_checks,
        "reciprocal_formula_diagnostics": reciprocal,
        "original_weyl_fft_diagnostics": fft_diagnostics,
        "finite_numerics_are_universal_proof": False,
        "general_theorem_evidence": "Written correlation-bin and elementary finite-field proofs in MONOMIAL_THEOREMS.md.",
    }
    target = Path(__file__).with_name("monomial_certificate.json")
    target.write_text(json.dumps(report, indent=2, ensure_ascii=False)+"\n")
    print(json.dumps({k: report[k] for k in ["exact_all_permutations", "independent_cube_count_histogram", "best_nonaffine_value", "best_nonaffine_count", "sharp_minimum_amplitude_gap_constant", "weighted_gaussian_integer_phase_checks"]}, indent=2))


if __name__ == "__main__":
    main()
