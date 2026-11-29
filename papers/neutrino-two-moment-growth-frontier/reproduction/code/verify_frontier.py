#!/usr/bin/env python3
"""Reproducible diagnostics for the two-moment fast-flavor frontier.

All numerical eigenvalues, optimization outputs, and plots are FLOATING-POINT
DIAGNOSTICS, not a proof or certified interval computation. The separately
reported SymPy identities are exact algebraic identities of the stated finite
constructions. No angular reconstruction, data from an astrophysical simulation,
or physical ultraviolet cutoff is imposed.

Run from any directory: python3 code/verify_frontier.py
Outputs are written under this case's results/ directory.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import platform
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import scipy
from scipy.optimize import differential_evolution, linear_sum_assignment
import sympy as sp


SEED = 20261129050719
CASE = Path(__file__).resolve().parents[1]
LIMITATION = (
    "Floating-point finite-dimensional diagnostics; not a mathematical proof, "
    "not an interval certificate, not an astrophysical rate prediction. "
    "Bounded-wavevector optimization gives sampled/refined lower estimates "
    "of a maximum, not certified upper bounds."
)


def unit(x: np.ndarray) -> np.ndarray:
    return np.asarray(x, dtype=float) / np.linalg.norm(x)


def random_unit(rng: np.random.Generator, n: int = 1) -> np.ndarray:
    x = rng.normal(size=(n, 3))
    return x / np.linalg.norm(x, axis=1)[:, None]


def c_matrix(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    r = np.sqrt(max(0.0, 1.0 - a @ a))
    s = np.sqrt(max(0.0, 1.0 - b @ b))
    c = np.zeros((4, 4))
    c[0, 0] = 1.0 - a @ b
    c[0, 1:] = -s * a
    c[1:, 0] = -r * b
    c[1:, 1:] = -r * s * np.eye(3)
    return c


def norm2(a: np.ndarray) -> float:
    return float(np.linalg.svd(a, compute_uv=False)[0])


def chord(mean: np.ndarray, direction: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Two sphere endpoints with probability weights and the prescribed mean."""
    n = unit(direction)
    r2 = 1.0 - float(mean @ mean)
    if r2 <= 1e-14:
        return mean[None, :].copy(), np.ones(1)
    t = float(mean @ n)
    d = np.sqrt(t * t + r2)
    alpha = np.array([-t + d, -t - d])
    p = np.array([(d + t) / (2 * d), (d - t) / (2 * d)])
    return mean[None, :] + alpha[:, None] * n[None, :], p


def kernel(v: np.ndarray, w: np.ndarray) -> np.ndarray:
    # Only roundoff-scale deviations from [0, 2] are clipped.
    raw = 1.0 - v @ w.T
    if raw.min() < -2e-12 or raw.max() > 2 + 2e-12:
        raise AssertionError("Non-unit direction passed to interaction kernel")
    return np.clip(raw, 0.0, 2.0)


def blocks(v: np.ndarray, p: np.ndarray, w: np.ndarray, n: np.ndarray):
    pp = kernel(v, v) * np.sqrt(p[:, None] * p[None, :])
    nn = kernel(w, w) * np.sqrt(n[:, None] * n[None, :])
    cross = kernel(v, w) * np.sqrt(p[:, None] * n[None, :])
    np.fill_diagonal(pp, 0.0)
    np.fill_diagonal(nn, 0.0)
    return pp, nn, cross


def hamiltonian(v, p, w, n, k):
    pp, nn, cross = blocks(v, p, w, n)
    return np.block([
        [np.diag(v @ k) - pp, cross],
        [-cross.T, np.diag(w @ k) + nn],
    ])


def growth(h: np.ndarray) -> float:
    return max(0.0, float(np.linalg.eigvals(h).imag.max()))


def tune_wavevector(v, p, w, n):
    """Tune a genuine 3-vector k and one real frequency, not separate diagonals."""
    pp, nn, cross = blocks(v, p, w, n)
    left, singular, right = np.linalg.svd(cross, full_matrices=False)
    beta = float(singular[0])
    x = np.abs(left[:, 0])
    y = np.abs(right[0, :])
    if min(x.min(), y.min()) < 1e-12:
        raise ValueError("Singular-vector zero: use a nondegenerate perturbation")
    rhs = np.r_[pp @ x / x, -nn @ y / y]
    design = np.c_[np.vstack([v, w]), -np.ones(len(v) + len(w))]
    sol, _, rank, _ = np.linalg.lstsq(design, rhs, rcond=None)
    if rank != len(v) + len(w):
        raise ValueError("Directions are affinely dependent")
    k, omega = sol[:3], float(sol[3])
    h = hamiltonian(v, p, w, n, k)
    z = np.r_[x, 1j * y]
    residual = np.linalg.norm(h @ z - (omega + 1j * beta) * z)
    residual /= max(1.0, np.linalg.norm(h) * np.linalg.norm(z))
    return {
        "k": k, "omega": omega, "beta": beta, "gamma": growth(h),
        "residual": float(residual), "condition": float(np.linalg.cond(design)),
        "linear_residual": float(np.linalg.norm(design @ sol - rhs)),
        "h": h,
    }


def equal_mean_family(t: float, eps: float):
    a = np.array([0.0, 0.0, t])
    sn, cs = np.sin(eps), np.cos(eps)
    d = np.sqrt(1.0 - t * t * sn * sn)
    alpha = np.array([-t * cs + d, -t * cs - d])
    p = np.array([(d + t * cs) / (2 * d), (d - t * cs) / (2 * d)])
    v = a + alpha[:, None] * np.array([sn, 0.0, cs])
    w = a + alpha[:, None] * np.array([-sn, 0.0, cs])
    q = np.array([1.0, 0.0, t * sn / d])
    return v, p, w, p.copy(), q, d


def bounded_growth(v, p, w, n, radius: float, seed: int):
    """Heuristic maximum over a disk, using a fixed grid and seeded refinement.

    These constructions lie in the x-z plane. The y component of k has no
    effect, so the 3D ball reduces to this disk. This numerical search cannot
    certify that no larger maximum lies between samples.
    """
    coords = np.linspace(-radius, radius, 61)
    xx, zz = np.meshgrid(coords, coords)
    valid = xx * xx + zz * zz <= radius * radius * (1 + 1e-14)
    ks = np.c_[xx[valid], np.zeros(valid.sum()), zz[valid]]
    h0 = hamiltonian(v, p, w, n, np.zeros(3))
    hs = np.broadcast_to(h0, (len(ks),) + h0.shape).copy()
    directions = np.vstack([v, w])
    ii = np.arange(len(directions))
    hs[:, ii, ii] += ks @ directions.T
    rates = np.maximum(0.0, np.linalg.eigvals(hs).imag.max(axis=1))
    best_index = int(np.argmax(rates))
    grid_best = float(rates[best_index])

    def objective(params):
        rad, angle = params
        k = np.array([rad * np.cos(angle), 0.0, rad * np.sin(angle)])
        return -growth(hamiltonian(v, p, w, n, k))

    opt = differential_evolution(
        objective, [(0.0, radius), (0.0, 2 * np.pi)], seed=seed,
        maxiter=75, popsize=10, tol=1e-9, atol=1e-12, polish=True,
        updating="immediate", workers=1,
    )
    return max(grid_best, -float(opt.fun)), grid_best, int(opt.nfev)


def exact_algebra():
    """Independent exact symbolic checks of algebra, not of the full theorem."""
    t, d, r, sn, cs = sp.symbols("t d r sn cs", real=True)
    ap, am = -t * cs + d, -t * cs - d
    wp, wm = (d + t * cs) / (2 * d), (d - t * cs) / (2 * d)
    a = sp.Matrix([0, 0, t])
    ep, em = sp.Matrix([sn, 0, cs]), sp.Matrix([-sn, 0, cs])
    vp, vm, wpv, wmv = a + ap * ep, a + am * ep, a + ap * em, a + am * em
    q = sp.Matrix([1, 0, t * sn / d])
    ideal = sp.groebner([
        r * r + t * t - 1, cs * cs + sn * sn - 1,
        d * d - 1 + t * t * sn * sn,
    ], r, d, cs, sn, t)

    def reduce_zero(expr):
        num = sp.together(expr).as_numer_denom()[0]
        return sp.expand(ideal.reduce(sp.expand(num))[1]) == 0

    identities = {
        "weights_sum_one": reduce_zero(wp + wm - 1),
        "weights_positive_mean_zero_alpha": reduce_zero(wp * ap + wm * am),
        "weight_product": reduce_zero(wp * wm - r * r / (4 * d * d)),
        "positive_endpoint_unit": reduce_zero(vp.dot(vp) - 1),
        "negative_endpoint_unit": reduce_zero(vm.dot(vm) - 1),
        "cross_kernel_exact": reduce_zero(1 - vp.dot(wmv) - 2 * cs * cs),
        "resonance_exact": reduce_zero(q.dot(vp - wmv)),
        "common_frequency_exact": reduce_zero(q.dot(vp) - sn / d),
        "other_positive_frequency_gap": reduce_zero(q.dot(vm - vp) + 2 * sn * (d + t * cs)),
        "other_negative_frequency_gap": reduce_zero(q.dot(wpv - wmv) + 2 * sn * (d - t * cs)),
    }
    phi = (1 + sp.sqrt(5)) / 2
    h = sp.Matrix([
        [phi - 1, -1, 1, 2], [-1, phi, 1, 1],
        [-1, -1, -phi, 1], [-2, -1, 1, 1 - phi],
    ])
    z = sp.Matrix([phi, 1, sp.I, sp.I * phi])
    witness = [sp.simplify(x) for x in h * z - sp.I * phi**2 * z]
    identities["four_direction_exact_complex_eigenpair"] = all(x == 0 for x in witness)
    b = sp.Matrix([[1, 2], [1, 1]])
    identities["cross_singular_value_golden_ratio"] = (
        sp.simplify((b * b.T - phi**4 * sp.eye(2)) * sp.Matrix([phi, 1]))
        == sp.zeros(2, 1)
    )
    return {
        "identities": identities,
        "all_passed": all(identities.values()),
        "qualification": "Exact finite algebra only; no proof of the infinite-dimensional supremum.",
        "manual_witness": {
            "positive_directions": [[1, 0, 0], [0, 1, 0]],
            "negative_directions": [[0, 0, 1], [-1, 0, 0]],
            "each_atom_mass": 1,
            "phi": "(1+sqrt(5))/2",
            "k": ["phi-1", "phi", "-phi"],
            "eigenvalue": "i*phi^2",
            "eigenvector": ["phi", "1", "i", "i*phi"],
            "matrix": [[str(h[i, j]) for j in range(4)] for i in range(4)],
            "characteristic_polynomial": str(sp.factor(h.charpoly().as_expr(), extension=sp.sqrt(5))),
        },
    }


def write_csv(path: Path, records: list[dict]):
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)


def save_figure(fig, out: Path, stem: str):
    fig.savefig(out / (stem + ".png"), dpi=190, bbox_inches="tight")
    fig.savefig(out / (stem + ".pdf"), bbox_inches="tight")
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=CASE / "results")
    args = parser.parse_args()
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(SEED)
    checks = []

    def check(name: str, passed: bool, value, tolerance=None):
        rec = {"name": name, "passed": bool(passed), "value": value}
        if tolerance is not None:
            rec["tolerance"] = tolerance
        checks.append(rec)
        if not passed:
            raise AssertionError(json.dumps(rec))

    exact = exact_algebra()
    check("exact_symbolic_construction_identities", exact["all_passed"], len(exact["identities"]))
    random_rows = []
    moment_errors, covariance_errors = [], []
    spectral_match_errors = []
    for trial in range(240):
        counts = rng.integers(2, 19, size=2)
        v, w = random_unit(rng, counts[0]), random_unit(rng, counts[1])
        # Alternate broadly dispersed, narrow-cone, and highly unequal-weight cases.
        if trial % 3 == 1:
            axis = random_unit(rng)[0]
            v = np.array([unit(axis + .15 * q) for q in v])
            w = np.array([unit(axis + .20 * q) for q in w])
        p0 = rng.dirichlet(np.full(counts[0], .25 if trial % 3 == 2 else 1.0))
        n0 = rng.dirichlet(np.full(counts[1], .25 if trial % 3 == 2 else 1.0))
        p_mass, n_mass = np.exp(rng.uniform(-2.0, 2.0, size=2))
        p, n = p_mass * p0, n_mass * n0
        a, b = p0 @ v, n0 @ w
        upper = math.sqrt(p_mass * n_mass) * norm2(c_matrix(a, b))
        crossnorm = norm2(blocks(v, p, w, n)[2])
        for k_index in range(5):
            k = rng.normal(size=3) * (p_mass + n_mass) * (0.2, 1, 3, 10, 50)[k_index]
            h = hamiltonian(v, p, w, n, k)
            rate = growth(h)
            random_rows.append({
                "trial": trial, "wavevector_index": k_index,
                "positive_atoms": int(counts[0]), "negative_atoms": int(counts[1]),
                "P": p_mass, "N": n_mass, "a_x": a[0], "a_y": a[1], "a_z": a[2],
                "b_x": b[0], "b_y": b[1], "b_z": b[2],
                "k_x": k[0], "k_y": k[1], "k_z": k[2],
                "gamma": rate, "cross_block_norm": crossnorm, "moment_frontier": upper,
                "gamma_over_frontier": rate / upper,
                "block_over_frontier": crossnorm / upper,
            })
            if trial < 12 and k_index == 0:
                directions = np.vstack([v, w])
                signed_weights = np.r_[p, -n]
                original = np.diag(directions @ k) - kernel(directions, directions) * signed_weights[None, :]
                eig1, eig2 = np.linalg.eigvals(h), np.linalg.eigvals(original)
                rr, cc = linear_sum_assignment(abs(eig1[:, None] - eig2[None, :]))
                spectral_match_errors.append(float(abs(eig1[rr] - eig2[cc]).max()))
        direction = random_unit(rng)[0]
        cv, cp = chord(a, direction)
        moment_errors.append(float(np.linalg.norm(cp @ cv - a)))
        centered = cv - a
        observed_cov = centered.T @ (cp[:, None] * centered)
        expected_cov = (1 - a @ a) * np.outer(direction, direction)
        covariance_errors.append(float(np.linalg.norm(observed_cov - expected_cov)))
    check("random_growth_upper_bound_1200", max(r["gamma_over_frontier"] for r in random_rows) <= 1 + 2e-10,
          max(r["gamma_over_frontier"] for r in random_rows), 2e-10)
    check("random_cross_block_upper_bound_240", max(r["block_over_frontier"] for r in random_rows) <= 1 + 2e-11,
          max(r["block_over_frontier"] for r in random_rows), 2e-11)
    check("chord_exact_mean_float_error", max(moment_errors) < 2e-14, max(moment_errors), 2e-14)
    check("chord_covariance_float_error", max(covariance_errors) < 2e-14, max(covariance_errors), 2e-14)
    check("weighted_unweighted_spectrum_agree", max(spectral_match_errors) < 2e-10,
          max(spectral_match_errors), 2e-10)
    write_csv(out / "num_random_upper_bounds.csv", random_rows)

    optimal_rows, tuning_rows = [], []
    for trial in range(60):
        a = random_unit(rng)[0] * rng.uniform(0.0, .97)
        b = random_unit(rng)[0] * rng.uniform(0.0, .97)
        cm = c_matrix(a, b)
        left, singular, right = np.linalg.svd(cm)
        ndir, mdir = left[1:, 0], right[0, 1:]
        if np.linalg.norm(ndir) < 1e-10:
            ndir = np.array([1.0, 0.0, 0.0])
        if np.linalg.norm(mdir) < 1e-10:
            mdir = np.array([0.0, 1.0, 0.0])
        v, p = chord(a, ndir)
        w, n = chord(b, mdir)
        achieved = norm2(blocks(v, p, w, n)[2])
        optimal_rows.append({"trial": trial, "frontier": singular[0], "chord_norm": achieved,
                             "absolute_error": abs(achieved - singular[0]),
                             "mean_error": max(np.linalg.norm(p @ v - a), np.linalg.norm(n @ w - b))})
    check("optimal_chord_norm_60", max(x["absolute_error"] for x in optimal_rows) < 2e-12,
          max(x["absolute_error"] for x in optimal_rows), 2e-12)
    write_csv(out / "num_optimal_chords.csv", optimal_rows)

    for trial in range(32):
        for attempt in range(100):
            a = random_unit(rng)[0] * rng.uniform(.05, .85)
            b = random_unit(rng)[0] * rng.uniform(.05, .85)
            v, p0 = chord(a, random_unit(rng)[0])
            w, n0 = chord(b, random_unit(rng)[0])
            p_mass, n_mass = np.exp(rng.uniform(-1, 1, size=2))
            try:
                tuned = tune_wavevector(v, p0 * p_mass, w, n0 * n_mass)
            except ValueError:
                continue
            if tuned["condition"] < 1e6:
                break
        else:
            raise RuntimeError("No nondegenerate tuning configuration found")
        tuning_rows.append({
            "trial": trial, "P": p_mass, "N": n_mass,
            "k_x": tuned["k"][0], "k_y": tuned["k"][1], "k_z": tuned["k"][2],
            "omega": tuned["omega"], "beta": tuned["beta"], "gamma": tuned["gamma"],
            "relative_error": abs(tuned["gamma"] / tuned["beta"] - 1),
            "eigenvector_relative_residual": tuned["residual"], "design_condition": tuned["condition"],
            "linear_system_residual": tuned["linear_residual"],
            "positive_directions": json.dumps(v.tolist()), "positive_probabilities": json.dumps(p0.tolist()),
            "negative_directions": json.dumps(w.tolist()), "negative_probabilities": json.dumps(n0.tolist()),
        })
    check("physical_wavevector_tuning_32", max(x["relative_error"] for x in tuning_rows) < 2e-10,
          max(x["relative_error"] for x in tuning_rows), 2e-10)
    check("tuned_eigenvector_residual", max(x["eigenvector_relative_residual"] for x in tuning_rows) < 2e-12,
          max(x["eigenvector_relative_residual"] for x in tuning_rows), 2e-12)
    write_csv(out / "num_physical_tuning.csv", tuning_rows)

    near_rows = []
    a, b = np.array([.2, .1, .45]), np.array([-.3, .25, -.1])
    p_mass, n_mass = 1.4, .8
    left, singular, right = np.linalg.svd(c_matrix(a, b))
    ndir, mdir, normal = unit(left[1:, 0]), unit(right[0, 1:]), unit(np.cross(a, b))
    upper = math.sqrt(p_mass * n_mass) * singular[0]
    for eps in [1.0, .3, .1, .03, .01, .003, .001, .0003]:
        v, p = chord(a, unit(ndir + eps * normal))
        w, n = chord(b, mdir)
        z = tune_wavevector(v, p * p_mass, w, n * n_mass)
        near_rows.append({"epsilon": eps, "gamma": z["gamma"], "frontier": upper,
                          "gamma_over_frontier": z["gamma"] / upper,
                          "k_norm": np.linalg.norm(z["k"]), "condition": z["condition"],
                          "mean_error": max(np.linalg.norm(p @ v - a), np.linalg.norm(n @ w - b))})
    check("near_optimal_physical_frontier_limit", abs(near_rows[-1]["gamma_over_frontier"] - 1) < 1e-6,
          near_rows[-1]["gamma_over_frontier"], 1e-6)
    write_csv(out / "num_near_optimal_tuning.csv", near_rows)

    equal_rows = []
    p_mass, n_mass = 1.7, .6
    scales = np.logspace(1, 6, 16)
    for t in [0.0, .6, .9]:
        for eps in [.2, .1, .05]:
            v, p0, w, n0, q, d = equal_mean_family(t, eps)
            expected_mean = np.array([0.0, 0.0, t])
            moment_error = max(np.linalg.norm(p0 @ v - expected_mean), np.linalg.norm(n0 @ w - expected_mean))
            exact_g = math.sqrt(p_mass * n_mass) * math.sqrt(1-t*t) * np.cos(eps)**2 / d
            frontier = math.sqrt(p_mass * n_mass) * math.sqrt(1-t*t)
            for scale in scales:
                h = hamiltonian(v, p0 * p_mass, w, n0 * n_mass, scale * q)
                h -= scale * (q @ v[0]) * np.eye(4)
                eig = np.linalg.eigvals(h)
                targeted = eig[np.argmin(abs(eig - 1j * exact_g))]
                equal_rows.append({
                    "t": t, "epsilon": eps, "K_multiplier": scale, "k_norm": scale * np.linalg.norm(q),
                    "targeted_growth": targeted.imag, "global_growth": max(0.0, eig.imag.max()),
                    "g_epsilon": exact_g, "frontier": frontier,
                    "target_over_g": targeted.imag / exact_g,
                    "g_over_frontier": exact_g / frontier, "mean_error": moment_error,
                })
            final = equal_rows[-1]
            check(f"equal_mean_large_K_t{t}_eps{eps}", abs(final["target_over_g"] - 1) < 3e-4,
                  final["target_over_g"], 3e-4)
    check("equal_mean_preserves_two_moments", max(x["mean_error"] for x in equal_rows) < 2e-14,
          max(x["mean_error"] for x in equal_rows), 2e-14)
    write_csv(out / "num_equal_mean_double_limit.csv", equal_rows)

    bounded_rows = []
    for ti, t in enumerate([0.0, .6, .9]):
        for ei, eps in enumerate([.2, .1, .05, .02, .01, .005, .002, .001, .0005, .0002, .0001]):
            v, p0, w, n0, _, d = equal_mean_family(t, eps)
            frontier = math.sqrt(p_mass*n_mass) * math.sqrt(1-t*t)
            for ki, radius in enumerate([2.0, 10.0]):
                estimate, grid_estimate, evaluations = bounded_growth(
                    v, p_mass*p0, w, n_mass*n0, radius,
                    SEED % (2**31) + ti*1000 + ei*10 + ki,
                )
                bounded_rows.append({
                    "t": t, "epsilon": eps, "k_radius": radius,
                    "sampled_refined_growth_lower_estimate": estimate,
                    "grid_growth_lower_estimate": grid_estimate,
                    "frontier": frontier, "estimate_over_frontier": estimate/frontier,
                    "unbounded_K_limit_over_frontier": np.cos(eps)**2/d,
                    "refinement_evaluations": evaluations,
                })
    check("bounded_wavevector_sampled_trend", all(
        [x for x in bounded_rows if x["t"] == t and x["k_radius"] == radius][-1]["estimate_over_frontier"] < .08
        for t in [0.0, .6, .9] for radius in [2.0, 10.0]
    ), "For all six fixed-radius scans, the final sampled/refined rate is below 8% of the all-k frontier.")
    write_csv(out / "num_bounded_wavevector_scan.csv", bounded_rows)

    boundary_rows = []
    for trial in range(24):
        a, b = random_unit(rng, 2)
        p_mass, n_mass = np.exp(rng.uniform(-1, 1, size=2))
        exact_rate = (1 - a @ b) * math.sqrt(p_mass*n_mass)
        h = hamiltonian(a[None, :], np.array([p_mass]), b[None, :], np.array([n_mass]), np.zeros(3))
        boundary_rows.append({"kind": "pure_two_beam", "case": trial, "epsilon": 0.0,
                              "gamma": growth(h), "frontier": exact_rate,
                              "relative_error": abs(growth(h)-exact_rate)/max(1, exact_rate)})
    a = np.array([0.0, 0.0, 1.0])
    for bi, b in enumerate([np.array([.3, .2, .4]), np.array([0.0, 0.0, .6])]):
        for eps in [.2, .05, .01, .002, .0005]:
            w, n0 = chord(b, unit(a + np.array([eps, 0.0, 0.0])))
            z = tune_wavevector(a[None, :], np.array([1.0]), w, n0)
            frontier = norm2(c_matrix(a, b))
            boundary_rows.append({"kind": "one_pure_one_interior", "case": bi, "epsilon": eps,
                                  "gamma": z["gamma"], "frontier": frontier,
                                  "relative_error": abs(z["gamma"]-frontier)/max(1, frontier)})
    same_h = hamiltonian(a[None, :], np.array([1.3]), a[None, :], np.array([.7]), np.array([1.0, 2.0, 3.0]))
    check("coincident_pure_beams_zero_growth", growth(same_h) < 1e-14, growth(same_h), 1e-14)
    check("pure_beam_exact_formula_24", max(x["relative_error"] for x in boundary_rows if x["kind"] == "pure_two_beam") < 2e-12,
          max(x["relative_error"] for x in boundary_rows if x["kind"] == "pure_two_beam"), 2e-12)
    check("one_boundary_approaches_frontier", max(x["relative_error"] for x in boundary_rows if x["epsilon"] == .0005) < 2e-6,
          max(x["relative_error"] for x in boundary_rows if x["epsilon"] == .0005), 2e-6)
    write_csv(out / "num_boundary_cases.csv", boundary_rows)

    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                         "figure.facecolor": "white", "savefig.facecolor": "white"})
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    axes[0].scatter([x["block_over_frontier"] for x in random_rows],
                    [x["gamma_over_frontier"] for x in random_rows], s=7, alpha=.35, color="#2463a0")
    axes[0].plot([0, 1], [0, 1], "k--", lw=1, label="growth = cross-block norm")
    axes[0].set(xlabel="Cross-block norm / moment frontier", ylabel="Observed growth / moment frontier",
                title="240 distributions; 1,200 physical wavevectors", xlim=(0, 1.02), ylim=(0, 1.02))
    axes[0].legend(fontsize=8)
    axes[1].semilogx([x["epsilon"] for x in near_rows], [x["gamma_over_frontier"] for x in near_rows],
                     "o-", color="#0b826c")
    axes[1].axhline(1, color="black", ls="--", lw=1)
    axes[1].set(xlabel="Out-of-plane chord perturbation", ylabel="Tuned growth / moment frontier",
                title="True 3-vector tuning approaches the bound")
    axes[1].invert_xaxis()
    fig.suptitle("Two-moment frontier: numerical diagnostics, not proof", fontsize=13)
    fig.tight_layout()
    save_figure(fig, out, "num_frontier_checks")

    fig, axes = plt.subplots(1, 3, figsize=(12, 3.8), sharey=True)
    for ax, t in zip(axes, [0.0, .6, .9]):
        for eps, color in zip([.2, .1, .05], ["#2463a0", "#0b826c", "#b35a20"]):
            group = [x for x in equal_rows if x["t"] == t and x["epsilon"] == eps]
            ax.semilogx([x["K_multiplier"] for x in group], [x["target_over_g"] for x in group],
                        "o-", ms=3, color=color, label=f"epsilon = {eps}")
        ax.axhline(1, color="black", ls="--", lw=1)
        ax.set(xlabel="Physical k multiplier R", title=f"Equal mean magnitude t = {t}")
        ax.legend(fontsize=8)
    axes[0].set_ylabel("Resonant eigenvalue growth / exact g(epsilon)")
    fig.suptitle("Fixed angle: the isolated resonant pair survives at large wavevector", fontsize=12)
    fig.tight_layout()
    save_figure(fig, out, "num_equal_mean_large_wavevector")

    fig, axes = plt.subplots(1, 3, figsize=(12, 4.0), sharey=True)
    for ax, t in zip(axes, [0.0, .6, .9]):
        for radius, color in zip([2.0, 10.0], ["#2463a0", "#0b826c"]):
            group = [x for x in bounded_rows if x["t"] == t and x["k_radius"] == radius]
            ax.loglog([x["epsilon"] for x in group],
                      [max(1e-12, x["estimate_over_frontier"]) for x in group],
                      "o-", ms=3, color=color, label=f"sampled/refined |k| <= {radius:g}")
        group = [x for x in bounded_rows if x["t"] == t and x["k_radius"] == 2.0]
        ax.loglog([x["epsilon"] for x in group], [x["unbounded_K_limit_over_frontier"] for x in group],
                  "--", color="#b35a20", label="exact large-R pair limit")
        ax.set(xlabel="Angular perturbation epsilon", title=f"Equal mean magnitude t = {t}")
        ax.invert_xaxis()
        ax.legend(fontsize=7)
    axes[0].set_ylabel("Growth / all-wavevector moment frontier")
    fig.suptitle("Order of limits: bounded-k searches are diagnostic lower estimates", fontsize=12)
    fig.text(.5, .01,
             "Zero sampled growth is displayed at 10^-12; this does not certify stability.",
             ha="center", fontsize=9)
    fig.tight_layout(rect=(0, .055, 1, 1))
    save_figure(fig, out, "num_noncommuting_limits")

    report = {
        "schema": "neutrino-two-moment-numerical-checks-v1",
        "seed": SEED, "limitation": LIMITATION,
        "runtime": {"python": platform.python_version(), "numpy": np.__version__,
                    "scipy": scipy.__version__, "sympy": sp.__version__, "matplotlib": matplotlib.__version__},
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "counts": {"random_distributions": 240, "random_wavevectors": 1200,
                   "optimal_chord_cases": 60, "physical_tuning_cases": 32,
                   "equal_mean_rows": len(equal_rows), "bounded_wavevector_rows": len(bounded_rows),
                   "boundary_rows": len(boundary_rows), "symbolic_identities": len(exact["identities"])},
        "all_checks_passed": all(x["passed"] for x in checks), "checks": checks,
        "exact_algebra": exact,
        "artifacts": sorted(x.name for x in out.glob("num_*")),
    }
    (out / "checks.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"all_checks_passed": report["all_checks_passed"], "counts": report["counts"],
                      "checks": len(checks), "output": str(out)}, indent=2))


if __name__ == "__main__":
    main()
