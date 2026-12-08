#!/usr/bin/env python3
"""Exact finite certificate for Section 6 of signed_memory.md.

This checks the algebraic identities and rational inequalities used in an
analytic invariant-region proof. It does not numerically integrate the ODE
and does not claim that finite checks prove the general theorems.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import sympy as sp


def main() -> None:
    s, x, gain = sp.symbols("s x gain", real=True)
    eps = sp.Rational(1, 1024)
    B = sp.Rational(524288, 522753)
    r1 = sp.Rational(1, 1023)
    r2 = -sp.Rational(2, 511)
    H = s**2 / ((s + 1) * (s + eps) * (s + 2 * eps))
    partial = B / (s + 1) + r1 / (s + eps) + r2 / (s + 2 * eps)
    K0 = sp.Rational(1, 3) * (
        1 / (s + 1) + eps / (s + eps) + 2 * eps / (s + 2 * eps)
    )
    KC = K0 + gain * H
    f = x - x**3
    checks: list[dict[str, object]] = []

    def record(name: str, passed: object, exact_evidence: object) -> None:
        ok = bool(passed)
        checks.append({"name": name, "passed": ok, "exact_evidence": str(exact_evidence)})
        if not ok:
            raise AssertionError(name)

    record("partial_fraction_identity", sp.cancel(H - partial) == 0, sp.cancel(H - partial))
    record("zero_DC_residual", H.subs(s, 0) == 0, H.subs(s, 0))
    record("zero_first_derivative_residual", sp.diff(H, s).subs(s, 0) == 0, sp.diff(H, s).subs(s, 0))
    record("baseline_unit_mass", K0.subs(s, 0) == 1, K0.subs(s, 0))
    record("family_unit_mass", KC.subs(s, 0) == 1, KC.subs(s, 0))
    record("fixed_first_derivative", sp.diff(KC, s).subs(s, 0) == -sp.Rational(1537, 3), sp.diff(KC, s).subs(s, 0))
    record("three_distinct_negative_poles", len({-sp.Integer(1), -eps, -2 * eps}) == 3 and max(-sp.Integer(1), -eps, -2 * eps) < 0, [-1, -eps, -2 * eps])
    record("fast_residue_at_gain16_positive", sp.Rational(1, 3) + 16 * B > 0, sp.Rational(1, 3) + 16 * B)
    record("fast_residue_increases_with_gain", B > 0, B)
    record("slow_positive_residue_at_gain16", eps / 3 + 16 * r1 > 0, eps / 3 + 16 * r1)
    record("slow_positive_residue_increases_with_gain", r1 > 0, r1)
    record("negative_residue_at_gain16", 2 * eps / 3 + 16 * r2 < 0, 2 * eps / 3 + 16 * r2)
    record("negative_residue_decreases_with_gain", r2 < 0, r2)

    # The waveform has two unit-duration unit-slope ramps and a length-four plateau.
    dose_w = sp.integrate(x, (x, 0, 1)) + 4 + sp.integrate(6 - x, (x, 5, 6))
    record("waveform_full_dose", dose_w == 5, dose_w)
    record("input_peak_at_gain16_below_one_third", sp.Rational(4, 16) < sp.Rational(1, 3), sp.Rational(4, 16))
    # 1/3 < 2/(3 sqrt(3)) < 1/2 follows by squaring positive quantities.
    record("cubic_barrier_above_one_third", sp.Integer(4) > 3, "2 > sqrt(3)")
    record("cubic_barrier_below_one_half", sp.Integer(16) < 27, "4 < 3 sqrt(3)")

    negative_bound = -4 * r2 * dose_w
    plateau_lower = 2 - negative_bound
    forward_speed = plateau_lower - sp.Rational(1, 2)
    crossing_time = sp.Rational(5, 2) / forward_speed
    upper_force = 4 * B + 4 * r1 / eps + sp.Rational(1, 4)
    record("all_time_negative_bound", negative_bound == sp.Rational(40, 511), negative_bound)
    record("negative_bound_below_one_eighth", negative_bound < sp.Rational(1, 8), negative_bound)
    record("lower_section_inward", f.subs(x, -2) - negative_bound > 0, f.subs(x, -2) - negative_bound)
    record("fast_residue_exceeds_one", B > 1, B)
    record("plateau_lower_exact", plateau_lower == sp.Rational(982, 511), plateau_lower)
    record("plateau_lower_above_fifteen_eighths", plateau_lower > sp.Rational(15, 8), plateau_lower)
    # An exact Sturm count excludes roots of f+1/2 on the traversed interval.
    barrier_poly = sp.Poly(2 * f + 1, x)
    record("drift_half_shift_no_roots_on_traversal", barrier_poly.count_roots(-2, sp.Rational(1, 2)) == 0, barrier_poly.count_roots(-2, sp.Rational(1, 2)))
    record("drift_half_shift_positive_at_left", barrier_poly.eval(-2) > 0, barrier_poly.eval(-2))
    record("forward_speed_exact", forward_speed == sp.Rational(1453, 1022), forward_speed)
    record("crossing_time_exact", crossing_time == sp.Rational(2555, 1453), crossing_time)
    record("crossing_before_plateau_ends", crossing_time < 3, crossing_time)
    record("guard_section_all_tail_inward", f.subs(x, sp.Rational(1, 2)) - negative_bound > 0, f.subs(x, sp.Rational(1, 2)) - negative_bound)
    record("upper_force_exact", upper_force == sp.Rational(16895, 2044), upper_force)
    record("upper_force_below_nine", upper_force < 9, upper_force)
    record("upper_section_inward", f.subs(x, 3) + upper_force < 0, f.subs(x, 3) + upper_force)
    delta = sp.Rational(1, 32)
    record("perturbed_negative_margin", negative_bound + delta < sp.Rational(1, 8), negative_bound + delta)
    record("perturbed_plateau_margin", plateau_lower - delta > sp.Rational(3, 2), plateau_lower - delta)
    record("perturbed_guard_margin", f.subs(x, sp.Rational(1, 2)) - negative_bound - delta > 0, f.subs(x, sp.Rational(1, 2)) - negative_bound - delta)

    # General-order residue formula: finite symbolic checks of the stated identity,
    # not a replacement for the all-m partial-fraction proof in the note.
    eps_symbol = sp.symbols("epsilon", positive=True)
    general_identity_checks = []
    for m in range(5):
        lambdas = list(range(1, m + 2))
        denominator = (s + 1) * sp.prod(s + eps_symbol * lam for lam in lambdas)
        Hm = s ** (m + 1) / denominator
        Bm = 1 / sp.prod(1 - eps_symbol * lam for lam in lambdas)
        candidate = Bm / (s + 1)
        for lam in lambdas:
            denom = (1 - eps_symbol * lam) * sp.prod(other - lam for other in lambdas if other != lam)
            residue = eps_symbol * (-1) ** (m + 1) * lam ** (m + 1) / denom
            candidate += residue / (s + eps_symbol * lam)
        identity = sp.cancel(Hm - candidate)
        assert identity == 0
        general_identity_checks.append({"m": m, "identity": str(identity)})

    source = Path(__file__)
    result = {
        "schema": "signed-memory-exact-development-certificate-v1",
        "proof_scope": "Partial fractions, moments, invariant-section inequalities, and all-tail permanent-switch certificate for the explicit cubic example.",
        "universal_proof_by_finite_testing": False,
        "numerical_ode_integration_used": False,
        "lean_kernel_verified": False,
        "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "assertions": len(checks),
        "all_passed": all(check["passed"] for check in checks),
        "checks": checks,
        "general_residue_finite_symbolic_checks": general_identity_checks,
        "elementary_analytic_fact_not_computer_proved": "e > 2, from the exponential series; used only to bound the positive fast filter on the plateau.",
    }
    target = source.parent / "signed_memory_exact_results.json"
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"assertions": len(checks), "all_passed": result["all_passed"], "general_residue_checks": len(general_identity_checks), "result": str(target)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
