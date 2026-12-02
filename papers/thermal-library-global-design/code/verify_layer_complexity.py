#!/usr/bin/env python3
"""Finite checks for Section 9; universal assertions are proved in the text.

Only Python's standard library is used. Exact rational identities and floating
diagnostics are recorded separately. No numeric output certifies a universal
theorem or an interval-enclosed optimum.
"""
from __future__ import annotations

from fractions import Fraction as F
from pathlib import Path
import json
import math
import random


def bisect_zero(fn, lo, hi, iterations=72):
    flo, fhi = fn(lo), fn(hi)
    assert flo * fhi <= 1e-28, (flo, fhi, lo, hi)
    increasing = flo <= fhi
    for _ in range(iterations):
        mid = (lo + hi) / 2
        fm = fn(mid)
        if (fm < 0) == increasing:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def primitive(t, n, eps):
    return t + eps * (1 - math.cos(2 * math.pi * n * t)) / (2 * math.pi * n)


def inverse_primitive(z, n, eps):
    # B(t)=t+e(t), with 0<=e(t)<=eps/(pi*n), globally on R.
    lo = z - eps / (math.pi * n) - 1e-14
    hi = z + 1e-14
    return bisect_zero(lambda t: primitive(t, n, eps) - z, lo, hi, 52)


def layer_endpoint(t, current, length, label, n, eps, reverse):
    delta = current * length * (1 if reverse else -1)
    if label == 0:
        return t + delta
    return inverse_primitive(primitive(t, n, eps) + delta, n, eps)


def stack_current(lengths, labels, n, eps, rho, reverse):
    contact = (len(lengths) - 1) * rho
    lo = 1 / (contact + 1 / (1 - eps))
    hi = 1 / (contact + 1 / (1 + eps))

    def endpoint(current):
        t = 0.0 if reverse else 1.0
        for index, (length, label) in enumerate(zip(lengths, labels)):
            t = layer_endpoint(t, current, length, label, n, eps, reverse)
            if index + 1 < len(lengths):
                t += current * rho * (1 if reverse else -1)
        return t - (1 if reverse else 0)

    # Slight padding allows harmless roundoff at an exactly attained endpoint.
    return bisect_zero(endpoint, lo * (1 - 1e-11), hi * (1 + 1e-11), 52)


def merged_count(labels):
    return 1 + sum(a != b for a, b in zip(labels, labels[1:]))


def exact_checks():
    pi_upper = F(22, 7)
    trigonometric_margin = 2 - pi_upper**2 / 98 - 4 * pi_upper / 7
    assert trigonometric_margin == F(248, 2401)
    assert trigonometric_margin > 0
    assert (1 + F(1, 13)) / (1 - F(1, 13)) == F(7, 6)
    assert (1 - F(3, 7)) / F(3, 7) == F(4, 3)
    assert 1 - F(1, 2)**2 / 4 == F(15, 16)
    assert F(16, 15) * F(6, 5) == F(32, 25)
    assert F(32, 25) / 2 < 1
    # The two contact bounds multiply to 8/(3*pi*rho*N).
    assert F(2, 1) * F(4, 3) == F(8, 3)
    return {
        "assertions": 8,
        "trigonometric_rational_margin": str(trigonometric_margin),
        "target_a": "1/13",
        "target_diodicity": "7/6",
        "base_strict_target": "4/3",
        "scope": "Exact rational algebra only; cos inequality and pi<22/7 are used as stated in the proof.",
    }


def diagnostics():
    eps = 0.5
    tau = bisect_zero(lambda t: primitive(t, 1, eps) + t - 1, 0.0, 0.5)
    jf, jr = 2 * (1 - tau), 2 * tau
    q = jf / jr
    assert tau < 3 / 7
    assert q > 4 / 3
    max_cell_error = 0.0
    replicated_cells = 0
    for n in [1, 2, 3, 5, 8, 16, 31, 64]:
        for cell in range(n):
            # Two physical layers per cell, each of length 1/(2*n).
            rtemps = [cell / n, (cell + tau) / n, (cell + 1) / n]
            ftemps = [(n - cell) / n, (n - 1 - cell + tau) / n, (n - 1 - cell) / n]
            rev_integrals = [rtemps[1] - rtemps[0], primitive(rtemps[2], n, eps) - primitive(rtemps[1], n, eps)]
            fwd_integrals = [ftemps[0] - ftemps[1], primitive(ftemps[1], n, eps) - primitive(ftemps[2], n, eps)]
            for value in rev_integrals:
                max_cell_error = max(max_cell_error, abs(value - jr / (2 * n)))
            for value in fwd_integrals:
                max_cell_error = max(max_cell_error, abs(value - jf / (2 * n)))
            replicated_cells += 1
    assert max_cell_error < 1e-13

    rng = random.Random(29112026)
    no_contact_cases = 0
    contact_cases = 0
    max_ratio_bound_violation = 0.0
    max_contact_bound_violation = 0.0
    for n in [1, 3, 11, 29]:
        for k in [1, 2, 3, 4, 6, 8]:
            for _ in range(2):
                nums = [rng.randint(1, 17) for _ in range(k)]
                lengths = [v / sum(nums) for v in nums]
                labels = [rng.randint(0, 1) for _ in range(k)]
                for rho in [0.0, 0.01, 0.2]:
                    fwd = stack_current(lengths, labels, n, eps, rho, False)
                    rev = stack_current(lengths, labels, n, eps, rho, True)
                    diode = max(fwd / rev, rev / fwd)
                    if rho == 0:
                        actual_layers = merged_count(labels)
                        a = (actual_layers // 2) * eps / (math.pi * n)
                        if a < 1:
                            upper = (1 + a) / (1 - a)
                            violation = diode - upper
                            max_ratio_bound_violation = max(max_ratio_bound_violation, violation)
                            assert violation < 2e-9
                        no_contact_cases += 1
                    else:
                        s = k - 1
                        phase_bound = 1 + 2 * s / (math.pi * n)
                        resistance_bound = 1 + 4 / (3 * rho * s + 2)
                        collapse_bound = 1 + math.sqrt(8 / (3 * math.pi * rho * n))
                        upper = min(phase_bound, resistance_bound, collapse_bound)
                        violation = diode - upper
                        max_contact_bound_violation = max(max_contact_bound_violation, violation)
                        assert violation < 2e-9
                        if k == 1:
                            assert abs(diode - 1) < 2e-9
                        contact_cases += 1

    return {
        "base_tau_approximation": tau,
        "base_forward_current_approximation": jf,
        "base_reverse_current_approximation": jr,
        "base_bilayer_ratio_approximation": q,
        "replicated_cells_checked": replicated_cells,
        "maximum_cell_integral_residual": max_cell_error,
        "no_contact_stacks_checked": no_contact_cases,
        "contact_stacks_checked": contact_cases,
        "maximum_no_contact_bound_violation": max_ratio_bound_violation,
        "maximum_contact_bound_violation": max_contact_bound_violation,
        "arithmetic": "Python binary64; diagnostic, not interval-certified or exact",
        "universal_proofs_replaced_by_samples": False,
    }


def main():
    record = {
        "schema": "task-local-section9-diagnostic-v1",
        "exact": exact_checks(),
        "diagnostic": diagnostics(),
        "status": "PASS",
        "formal_verification": False,
    }
    out = Path(__file__).resolve().parents[1]/"results"/"layer_complexity_verification.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
