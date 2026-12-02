#!/usr/bin/env python3
"""Finite diagnostics for the explicit endpoint estimator.

This script is not a proof of a uniform risk theorem. It checks the declared
observation experiment, a noncommutative local series identity, and empirical
edgewise MSE / entropy risk in two nonuniform stationary models. Every random
observation is an endpoint; no unobserved jump count enters the estimator.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import platform

import numpy as np
import scipy
from scipy.linalg import expm


def poly_add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, Fraction(0)) + v
    return {k: v for k, v in out.items() if v}


def poly_scale(a, c):
    return {k: v * c for k, v in a.items() if v * c}


def poly_mul(a, b):
    out = {}
    for (ha, ea, wa), ca in a.items():
        for (hb, eb, wb), cb in b.items():
            h, e = ha + hb, ea + eb
            if e > 1 or h + e > 3:
                continue
            key = h, e, wa + wb
            out[key] = out.get(key, Fraction(0)) + ca * cb
    return {k: v for k, v in out.items() if v}


def noncommutative_certificate():
    # Formal log(exp(hQ)+epsilon E), through total degree 3, epsilon degree <=1.
    b = {
        (1, 0, ("Q",)): Fraction(1),
        (2, 0, ("Q", "Q")): Fraction(1, 2),
        (3, 0, ("Q", "Q", "Q")): Fraction(1, 6),
        (0, 1, ("E",)): Fraction(1),
    }
    power, actual = {(0, 0, ()): Fraction(1)}, {}
    for k in range(1, 4):
        power = poly_mul(power, b)
        actual = poly_add(actual, poly_scale(power, Fraction((-1) ** (k + 1), k)))
    expected = {
        (1, 0, ("Q",)): Fraction(1),
        (0, 1, ("E",)): Fraction(1),
        (1, 1, ("Q", "E")): Fraction(-1, 2),
        (1, 1, ("E", "Q")): Fraction(-1, 2),
        (2, 1, ("Q", "Q", "E")): Fraction(1, 12),
        (2, 1, ("Q", "E", "Q")): Fraction(1, 3),
        (2, 1, ("E", "Q", "Q")): Fraction(1, 12),
    }
    assert actual == expected
    return {
        "arithmetic": "exact rational coefficients in noncommuting words",
        "identity": "Dlog_exp(hQ)[E] = E - h(QE+EQ)/2 + h^2(QQE/12+QEQ/3+EQQ/12) + O(h^3)",
        "constant_part_through_degree_3": "hQ",
        "formal_series_checked": True,
        "uniform_remainder_proof": "research/upper_bound.md, U2.7; the finite identity alone does not bound a remainder",
        "coefficients": [
            {"h_degree": h, "epsilon_degree": e, "word": "".join(word), "coefficient": str(c)}
            for (h, e, word), c in sorted(actual.items())
        ],
    }


def stationary_family(pi, theta):
    d = len(pi)
    a = float(min(pi)) / (8 * d)
    assert 0 < theta <= a
    flows = np.full((d, d), a)
    np.fill_diagonal(flows, 0)
    flows[0, 1], flows[1, 0] = 3 * a + theta, theta
    flows[1, 2], flows[2, 0] = 4 * a, 4 * a
    flows[2, 1], flows[0, 2] = a, a
    q = flows / pi[:, None]
    np.fill_diagonal(q, -q.sum(axis=1))
    assert np.max(np.abs(pi @ q)) < 1e-14
    assert np.max(-np.diag(q)) < 1
    return q


def entropy(qoff, pi):
    d = len(pi)
    flow = qoff * pi.reshape((1,) * (qoff.ndim - 2) + (d, 1))
    out = np.zeros(qoff.shape[:-2])
    for i in range(d):
        for j in range(i + 1, d):
            a, b = flow[..., i, j], flow[..., j, i]
            out += (a - b) * np.log(a / b)
    return out


def small_log(p, h, tail_tolerance=1e-13):
    d = p.shape[-1]
    identity = np.eye(d)
    b = p - identity
    r = float(np.max(np.sum(np.abs(b), axis=-1)))
    assert r <= 0.25 + 1e-13
    power = np.broadcast_to(identity, p.shape).copy()
    value = np.zeros_like(p)
    for k in range(1, 81):
        power = power @ b
        value += ((-1) ** (k + 1) / k) * power
        # The quotient by h estimates a rate; control its series tail.
        tail = r ** (k + 1) / ((k + 1) * max(1 - r, 0.5) * h)
        if tail <= tail_tolerance:
            return value / h, k, tail
    raise AssertionError("series termination limit reached")


def run_case(pi, rho, N, tau, reps, rng):
    d = len(pi)
    m = N // d
    h_star = 1 / (8 * (d - 1))
    h = min(h_star, tau / (d * m))
    q = stationary_family(pi, rho)
    off = ~np.eye(d, dtype=bool)
    p = expm(h * q)
    assert np.max(np.abs(p.sum(axis=1) - 1)) < 2e-14
    assert np.min(p) > 0
    assert np.max(p[off]) <= h + 2e-15
    truth_log, _, _ = small_log(p, h)
    inversion_error = float(np.max(np.abs(truth_log - q)))
    assert inversion_error < 1e-9

    raw = np.zeros((reps, d, d))
    for i in range(d):
        raw[:, i, :] = rng.multinomial(m, p[i], size=reps) / m
    phat = np.minimum(raw, h)
    for i in range(d):
        phat[:, i, i] = 0
        phat[:, i, i] = 1 - phat[:, i, :].sum(axis=1)
    assert np.min(phat) >= -1e-14
    assert np.max(np.abs(phat.sum(axis=2) - 1)) < 1e-14
    rawq, terms, tail = small_log(phat, h)
    qhat = np.clip(rawq, rho, 1)
    # Diagonal entries do not enter entropy, so their clipped values are ignored.
    errors = (qhat[:, off] - q[off]) ** 2
    mse = errors.mean(axis=0)
    denominator = q[off] / (m * h) + 1 / m
    sigma = float(entropy(q, pi))
    shat = entropy(qhat, pi)
    risk = float(np.mean(np.abs(shat - sigma)))
    log_risk = np.mean(np.abs(np.log(qhat[:, off]) - np.log(q[off])), axis=0)
    A, B = 1 / (rho * np.sqrt(N)), 1 / np.sqrt(rho * tau)
    psi = min(np.log1p(1 / rho), np.log1p(A + B))
    # These quotients are observed diagnostics, not fitted universal constants.
    return {
        "d": d, "pi": pi.tolist(), "rho": rho, "N_budget": N, "tau_budget": tau,
        "per_row_samples": m, "actual_observations": d * m,
        "lag": h, "actual_total_time": d * m * h,
        "repetitions": reps, "entropy_truth": sigma,
        "entropy_abs_error_empirical": risk,
        "candidate_scale": float(psi), "risk_to_scale": float(risk / psi),
        "edge_mse_max_normalized": float(np.max(mse / denominator)),
        "edge_log_abs_error_max": float(np.max(log_risk)),
        "raw_log_negative_offdiagonal_fraction": float(np.mean(rawq[:, off] < 0)),
        "series_terms": terms, "series_tail_bound_after_dividing_by_h": tail,
        "true_matrix_log_inversion_max_error": inversion_error,
        "edge_mse": mse.tolist(), "edge_mse_reference": denominator.tolist(),
        "interpretation": "finite seeded Monte Carlo; neither a confidence bound nor a proof of a uniform constant",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repetitions", type=int, default=256)
    parser.add_argument("--seed", type=int, default=641580076)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rng = np.random.default_rng(args.seed)
    rows = []
    for pi in (np.array([.2, .3, .5]), np.array([.1, .2, .3, .4])):
        d = len(pi)
        for rho in (1e-5, 5e-4):
            for per_row in (8, 64, 512):
                for tau in (.03, 3., 300.):
                    rows.append(run_case(pi, rho, d * per_row, tau, args.repetitions, rng))
    output = {
        "schema": "joint-budget-upper-diagnostics-v1",
        "experiment": "deterministic balanced resets; one common positive lag; endpoints only; total-duration budget",
        "proof_reference": "research/upper_bound.md",
        "scope": "finite diagnostics only; real-parameter theorem is proved in writing",
        "seed": args.seed,
        "python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "noncommutative_certificate": noncommutative_certificate(),
        "configurations": len(rows),
        "total_endpoint_experiments": len(rows) * args.repetitions,
        "max_observed_risk_to_scale": max(r["risk_to_scale"] for r in rows),
        "max_observed_edge_mse_normalized": max(r["edge_mse_max_normalized"] for r in rows),
        "max_true_log_inversion_error": max(r["true_matrix_log_inversion_max_error"] for r in rows),
        "rows": rows,
    }
    encoded = json.dumps(output, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded)
    print(json.dumps({k: v for k, v in output.items() if k not in ("rows", "noncommutative_certificate")}, indent=2))


if __name__ == "__main__":
    main()
