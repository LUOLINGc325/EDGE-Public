#!/usr/bin/env python3
"""Scientific diagnostics for unknown-regular-rate graph inference.

Two non-cycle graphs have a marked missing-direction detour of length 3 or 4.
Sensitivity perturbations are not constrained to preserve stationarity: G26
requires the larger regular-rate box. Statistical experiments start from true
stationary generators and estimate every regular rate from the same endpoint
sample used for rare-rate inversion. No independent pilot sample is introduced.

These finite numerical checks do not prove uniform bounds or novelty.
"""
from __future__ import annotations

import argparse
from collections import deque
import hashlib
import json
from pathlib import Path
import platform

import numpy as np
import scipy
from scipy.linalg import expm, expm_frechet

from upper_estimator_diagnostics import small_log


def graph_model(r, rare_rate=0.0):
    # A cycle through the marked edge plus a triangle attached at vertex 2.
    # The graph is neither a simple ring nor a complete graph.
    base = r + 1
    d = base + 2
    pi = np.arange(1, d + 1, dtype=float)
    pi /= pi.sum()
    edges = [(k, (k + 1) % base) for k in range(base)]
    edges += [(2, base), (base, base + 1), (base + 1, 2)]
    support = np.zeros((d, d), dtype=bool)
    for a, b in edges:
        support[a, b] = support[b, a] = True
    flows = np.zeros((d, d))
    b, J = 0.0005, 0.001
    for x, y in edges:
        flows[x, y] = flows[y, x] = b
    for x in range(base):
        y = (x + 1) % base
        flows[x, y] += J
    tail, head = 1, 0
    theta = pi[tail] * rare_rate
    flows[tail, head] = theta
    flows[head, tail] = J + theta
    q = flows / pi[:, None]
    np.fill_diagonal(q, -q.sum(axis=1))
    regular = support.copy()
    regular[tail, head] = False
    assert np.max(np.abs(pi @ q)) < 1e-14
    assert np.max(-np.diag(q)) < 1
    assert np.min(q[regular]) > .001
    adjacency = regular.copy()
    dist = [-1] * d
    dist[tail] = 0
    queue = deque([tail])
    while queue:
        x = queue.popleft()
        for y in np.flatnonzero(adjacency[x]):
            if dist[y] < 0:
                dist[y] = dist[x] + 1
                queue.append(y)
    assert dist[head] == r
    return dict(r=r, d=d, pi=pi, q=q, support=support, regular=regular,
                tail=tail, head=head, undirected_edges=edges, a_star=.001)


def generator_from_regular(A, u, model):
    # A is a matrix or a batch of matrices, zero outside the regular support.
    q = np.array(A, copy=True)
    d, i, j = model["d"], model["tail"], model["head"]
    for x in range(d):
        q[..., x, x] = 0
    q[..., i, j] = u
    for x in range(d):
        q[..., x, x] = -q[..., x, :].sum(axis=-1)
    return q


def batch_transition_probability(A, u, h, model):
    q = generator_from_regular(A, u, model)
    d, i, j = model["d"], model["tail"], model["head"]
    b = h * q
    value = np.broadcast_to(np.eye(d), q.shape).copy()
    term = value.copy()
    for k in range(1, 25):
        term = (term @ b) / k
        value += term
    # In these grids ||h Q||_infinity <= 0.1; 24 terms are far beyond double
    # precision for this finite computation, including the path-length terms.
    assert np.max(np.sum(np.abs(b), axis=-1)) <= .1
    return value[..., i, j]


def invert_same_sample(barp, Ahat, h, rho, model):
    reps = len(barp)
    lo, hi = np.full(reps, rho), np.ones(reps)
    plo = batch_transition_probability(Ahat, lo, h, model)
    phi = batch_transition_probability(Ahat, hi, h, model)
    assert np.all(phi > plo)
    target = np.clip(barp, plo, phi)
    for _ in range(58):
        mid = (lo + hi) / 2
        pmid = batch_transition_probability(Ahat, mid, h, model)
        less = pmid < target
        lo = np.where(less, mid, lo)
        hi = np.where(less, hi, mid)
    return (lo + hi) / 2


def supported_entropy(q, model):
    pi = model["pi"]
    flow = q * pi.reshape((1,) * (q.ndim - 2) + (len(pi), 1))
    result = np.zeros(q.shape[:-2])
    for i, j in model["undirected_edges"]:
        a, b = flow[..., i, j], flow[..., j, i]
        result += (a - b) * np.log(a / b)
    return result


def sensitivity_diagnostics(rng):
    rows = []
    for r in (3, 4):
        model = graph_model(r)
        regular = model["regular"]
        baseA = np.where(regular, model["q"], 0)
        for u in (0., 1e-8, 1e-4, .05):
            for h in (1e-2, 1e-3, 1e-4, 1e-5):
                ratios, derivatives = [], []
                for _ in range(16):
                    A = np.where(regular, baseA * rng.uniform(.8, 1.2, baseA.shape), 0)
                    Ap = np.where(regular, A * rng.uniform(.8, 1.2, A.shape), 0)
                    assert min(A[regular]) >= model["a_star"]
                    assert min(Ap[regular]) >= model["a_star"]
                    q, qp = generator_from_regular(A, u, model), generator_from_regular(Ap, u, model)
                    i, j = model["tail"], model["head"]
                    delta = abs(expm(h * q)[i, j] - expm(h * qp)[i, j])
                    deltaA = np.max(np.abs(A - Ap))
                    ratios.append(float(delta / ((u * h * h + h ** r) * deltaA)))
                    Hu = np.zeros_like(q)
                    Hu[i, j], Hu[i, i] = 1, -1
                    dp = expm_frechet(h * q, h * Hu, compute_expm=False)[i, j]
                    derivatives.append(float(dp / h))
                assert min(derivatives) > .5
                rows.append({"r": r, "d": model["d"], "rare_rate": u, "lag": h,
                             "random_regular_pairs": 16,
                             "max_sensitivity_ratio": max(ratios),
                             "min_rare_derivative_divided_by_h": min(derivatives),
                             "stationarity_required_for_perturbations": False})
    return rows


def inference_case(r, rho, m, time_factor, reps, rng):
    model = graph_model(r, rho)
    d, q, pi = model["d"], model["q"], model["pi"]
    regular, support = model["regular"], model["support"]
    i, j = model["tail"], model["head"]
    N = d * m
    c0 = .01
    preferred_h = c0 * rho ** (1 / (r - 1))
    tau = time_factor * N * preferred_h
    h = min(preferred_h, tau / N)
    assert h <= 1 / (8 * (d - 1))
    p = expm(h * q)
    raw = np.zeros((reps, d, d))
    for x in range(d):
        raw[:, x, :] = rng.multinomial(m, p[x], size=reps) / m
    barp = raw[:, i, j].copy()
    phat = np.minimum(raw, h)
    for x in range(d):
        phat[:, x, x] = 0
        phat[:, x, x] = 1 - phat[:, x, :].sum(axis=1)
    preliminary, terms, tailbound = small_log(phat, h)
    Ahat = np.zeros_like(preliminary)
    Ahat[:, regular] = np.clip(preliminary[:, regular], model["a_star"], 1)
    qrare = invert_same_sample(barp, Ahat, h, rho, model)
    Atrue = np.broadcast_to(np.where(regular, q, 0), Ahat.shape).copy()
    oracle_rare = invert_same_sample(barp, Atrue, h, rho, model)
    fitted = generator_from_regular(Ahat, qrare, model)
    shat = supported_entropy(fitted, model)
    truth = float(supported_entropy(q, model))
    risk = float(np.mean(np.abs(shat - truth)))
    mse = float(np.mean((qrare - rho) ** 2))
    reference = rho / (m * h) + h ** (r - 2) / m
    alpha = r / (r - 1)
    psi = min(np.log1p(1 / rho), np.log1p(1 / np.sqrt(N * rho ** alpha) + 1 / np.sqrt(rho * tau)))
    nuisance_max_sq = float(np.mean(np.max(np.abs(Ahat[:, regular] - q[regular]), axis=1) ** 2))
    # Independent scipy comparison checks the batch inversion's exp-series
    # arithmetic at the endpoint estimate, not a universal root theorem.
    discrepancy = 0.0
    for z in (0, reps // 2, reps - 1):
        full = expm(h * fitted[z])[i, j]
        series = batch_transition_probability(Ahat[z], qrare[z], h, model)
        discrepancy = max(discrepancy, abs(float(full - series)))
    assert discrepancy < 1e-12
    assert N * h <= tau * (1 + 1e-14)
    assert np.min(qrare) >= rho and np.max(qrare) <= 1
    return {"r": r, "d": d, "pi": pi.tolist(), "edges": model["undirected_edges"],
            "rare_edge": [i, j], "rho": rho, "per_row_samples": m, "N_budget": N,
            "tau_budget": tau, "actual_total_time": N * h, "lag": h,
            "time_factor": time_factor, "repetitions": reps,
            "all_regular_rates_unknown_to_estimator": True,
            "independent_pilot_sample_used": False,
            "rare_mse": mse, "rare_mse_reference": reference,
            "rare_mse_to_reference": mse / reference,
            "oracle_rare_mse": float(np.mean((oracle_rare - rho) ** 2)),
            "same_sample_nuisance_increment_mse": float(np.mean((qrare - oracle_rare) ** 2)),
            "nuisance_max_mse_times_mh": nuisance_max_sq * m * h,
            "entropy_truth": truth, "entropy_absolute_risk": risk,
            "candidate_risk_scale": float(psi), "risk_to_scale": risk / psi,
            "matrix_log_terms": terms, "matrix_log_tail_bound": tailbound,
            "batch_exp_vs_scipy_max_discrepancy": discrepancy,
            "interpretation": "finite seeded count-sampling diagnostic, not a uniform or confidence bound"}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=641580077)
    parser.add_argument("--repetitions", type=int, default=64)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rng = np.random.default_rng(args.seed)
    sensitivities = sensitivity_diagnostics(rng)
    inference = []
    for r in (3, 4):
        for rho in (1e-4, .005):
            for m in (100, 100000, 100000000):
                for factor in (.1, 1., 10.):
                    inference.append(inference_case(r, rho, m, factor, args.repetitions, rng))
    out = {
        "schema": "sparse-nuisance-diagnostics-v1",
        "scope": "finite numerical diagnostics for topology.md G7; no universal constants inferred",
        "seed": args.seed, "python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "sensitivity_configurations": len(sensitivities),
        "sensitivity_random_pairs": sum(x["random_regular_pairs"] for x in sensitivities),
        "max_sensitivity_ratio": max(x["max_sensitivity_ratio"] for x in sensitivities),
        "minimum_rare_derivative_divided_by_h": min(x["min_rare_derivative_divided_by_h"] for x in sensitivities),
        "inference_configurations": len(inference),
        "inference_experiments": len(inference) * args.repetitions,
        "max_rare_mse_to_reference": max(x["rare_mse_to_reference"] for x in inference),
        "max_nuisance_mse_times_mh": max(x["nuisance_max_mse_times_mh"] for x in inference),
        "max_risk_to_scale": max(x["risk_to_scale"] for x in inference),
        "sensitivity": sensitivities, "inference": inference,
    }
    encoded = json.dumps(out, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded)
    print(json.dumps({k: v for k, v in out.items() if k not in ("sensitivity", "inference")}, indent=2))


if __name__ == "__main__":
    main()
