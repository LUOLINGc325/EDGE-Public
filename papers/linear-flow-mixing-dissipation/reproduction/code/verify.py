#!/usr/bin/env python3
"""Finite reproducibility diagnostics for linear-flow mixing.

This program checks identities and finite examples.  It does not certify any
infinite-dimensional supremum, limiting theorem, or Lean obligation.
All equations use Q' = A Q + Q A.T + I and K = T int ||sym A||_F^2.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import math
import platform
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import scipy
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import ellipe, ellipj, ellipk


SEED = 20261129
RTOL = 2e-11
ATOL = 2e-13
CHECKS: list[dict] = []


def plain(value):
    if isinstance(value, dict):
        return {str(k): plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    if isinstance(value, np.ndarray):
        return plain(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, sp.Basic):
        return str(value)
    return value


def record(group: str, name: str, passed: bool, **evidence):
    CHECKS.append({"group": group, "name": name, "passed": bool(passed),
                   **plain(evidence)})


def save_json(path: Path, data):
    path.write_text(json.dumps(plain(data), indent=2, ensure_ascii=False,
                               allow_nan=False) + "\n", encoding="utf-8")


def save_csv(path: Path, rows: list[dict]):
    if not rows:
        return
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def c_dimension(d: int) -> float:
    return (d * d // 4) / d


def log_sinh_ratio(x: float | np.ndarray):
    """log(sinh(x)/x), including zero and very large |x|, without overflow."""
    z = np.abs(np.asarray(x, dtype=float))
    answer = np.empty_like(z)
    small = z < 0.05
    y = z[small] ** 2
    answer[small] = y * (1 / 6 + y * (-1 / 180 + y * (1 / 2835
                      + y * (-1 / 37800 + y / 467775))))
    zz = z[~small]
    answer[~small] = zz + np.log1p(-np.exp(-2 * zz)) - np.log(2 * zz)
    return float(answer) if answer.ndim == 0 else answer


def lower_bound(d: int, budget: float) -> float:
    k, ell = d // 2, d - d // 2
    xp = math.sqrt(budget * ell / (k * d))
    xm = math.sqrt(budget * k / (ell * d))
    return 0.5 * (k * log_sinh_ratio(xp) + ell * log_sinh_ratio(xm))


def upper_bound(d: int, budget: float) -> float:
    if budget == 0:
        return 0.0
    c, alpha = c_dimension(d), (d - 1) / d
    first = math.sqrt(c * budget)
    second = first - d / 4 * math.log(budget) \
        + d / 2 * math.log(4 * math.sqrt(c) / alpha)
    return min(first, second)


def lower_residual_constant(d: int) -> float:
    k, ell = d // 2, d - d // 2
    return -d / 2 * math.log(2) \
        - 0.25 * (k * math.log(ell / (k * d))
                  + ell * math.log(k / (ell * d)))


def exact_algebra(rng: np.random.Generator) -> dict:
    t, rate = sp.symbols("t rate", real=True, nonzero=True)
    q = (sp.exp(2 * rate * t) - 1) / (2 * rate)
    scalar_residual = sp.simplify(sp.diff(q, t) - 2 * rate * q - 1)
    record("exact_scalar", "scalar_ode_nonzero_rate", scalar_residual == 0,
           residual=scalar_residual)
    record("exact_scalar", "scalar_initial_value", q.subs(t, 0) == 0)
    record("exact_scalar", "scalar_zero_rate_limit", sp.limit(q, rate, 0) == t)
    qm = q.subs(rate, -rate)
    det_residual = sp.simplify((q * qm - sp.sinh(rate * t) ** 2 / rate**2)
                             .rewrite(sp.exp))
    record("exact_scalar", "two_dimensional_determinant", det_residual == 0,
           residual=det_residual)
    record("exact_scalar", "two_dimensional_zero_rate_limit",
           sp.limit(q * qm, rate, 0) == t**2)

    exact_rows = []
    vertex_total = 0
    for d in range(2, 9):
        c = sp.Rational(d * d // 4, d)
        alpha = sp.Rational(d - 1, d)
        vertices = list(itertools.product([0, 1], repeat=d))
        vertex_total += len(vertices)
        vertex_values = [sp.Rational(sum(b) * (d - sum(b)), d)
                         for b in vertices]
        # Every binary projection value is checked independently of p below.
        vertex_ok = True
        for b, expected in zip(vertices, vertex_values):
            mean = sp.Rational(sum(b), d)
            actual = sum((sp.Rational(x) - mean)**2 for x in b)
            vertex_ok = vertex_ok and actual == expected and actual <= c
        record("exact_bernoulli_vertices", f"dimension_{d}", vertex_ok,
               vertices_evaluated=len(vertices), largest_value=max(vertex_values),
               claimed_largest_value=c)

        vectors = [[sp.Rational(0)] * d, [sp.Rational(1)] * d,
                   [sp.Rational(i % 2) for i in range(d)],
                   [sp.Rational(1, 2)] * d, [sp.Rational(3, 7)] * d]
        for _ in range(12):
            vectors.append([sp.Rational(int(rng.integers(1, 12)), 12)
                            for _ in range(d)])
        for case_index, p in enumerate(vectors):
            mean = sum(p) / d
            mean_projection = sum((x - mean)**2 for x in p)
            variance_term = alpha * sum(x * (1 - x) for x in p)
            enumerated = sp.Rational(0)
            mass = sp.Rational(0)
            for b, value in zip(vertices, vertex_values):
                weight = sp.prod(pi if bi else 1 - pi for pi, bi in zip(p, b))
                mass += weight
                enumerated += weight * value
            residual = sp.factor(enumerated - mean_projection - variance_term)
            passed = mass == 1 and residual == 0 and enumerated <= c
            record("exact_bernoulli_laws", f"d{d}_law{case_index:02d}", passed,
                   probabilities=[str(x) for x in p], total_mass=str(mass),
                   identity_residual=str(residual), expectation=str(enumerated),
                   upper_bound=str(c))
            exact_rows.append({"dimension": d, "case": case_index,
                               "p": [str(x) for x in p],
                               "enumerated_expectation": str(enumerated),
                               "mean_projection": str(mean_projection),
                               "variance_term": str(variance_term),
                               "identity_residual": str(residual),
                               "passed": bool(passed)})
    return {"binary_vertices_evaluated": vertex_total,
            "rational_probability_laws_evaluated": len(exact_rows),
            "laws": exact_rows}


def bound_diagnostics() -> tuple[list[dict], list[dict]]:
    rows, inverse_rows = [], []
    budgets = np.logspace(-6, 8, 113)
    for d in range(2, 9):
        c = c_dimension(d)
        for budget in budgets:
            lo, hi = lower_bound(d, budget), upper_bound(d, budget)
            passed = math.isfinite(lo) and math.isfinite(hi) \
                and lo >= -1e-14 and lo <= hi + 2e-11 * max(1, hi)
            record("finite_bound_points", f"d{d}_K{budget:.9g}", passed,
                   budget=float(budget), lower=lo, upper=hi)
            rows.append({"dimension": d, "K": float(budget), "lower": lo,
                         "upper": hi, "leading": math.sqrt(c * budget),
                         "lower_over_sqrtK": lo / math.sqrt(budget),
                         "upper_over_sqrtK": hi / math.sqrt(budget),
                         "lower_log_residual": lo - math.sqrt(c * budget)
                           + d / 4 * math.log(budget),
                         "upper_log_residual": hi - math.sqrt(c * budget)
                           + d / 4 * math.log(budget)})
        residual = lower_bound(d, 1e8) - math.sqrt(c * 1e8) \
            + d / 4 * math.log(1e8)
        record("large_budget_constructive_residual", f"dimension_{d}",
               abs(residual - lower_residual_constant(d)) < 5e-9,
               K=1e8, computed_residual=residual,
               analytic_constructive_limit=lower_residual_constant(d))
        record("zero_budget", f"dimension_{d}", lower_bound(d, 0) == 0
               and upper_bound(d, 0) == 0)

        for target in [1., 3., 10., 30., 100., 300., 1000., 3000.]:
            right = max(1., target * target / c)
            while lower_bound(d, right) < target:
                right *= 2
            necessary = brentq(lambda e: upper_bound(d, e) - target, 0, right,
                               xtol=1e-11, rtol=1e-13)
            sufficient = brentq(lambda e: lower_bound(d, e) - target, 0, right,
                                xtol=1e-11, rtol=1e-13)
            leading_inverse = target * target / c + d / c * target * math.log(target)
            passed = necessary <= sufficient + 1e-8 \
                and abs(upper_bound(d, necessary) - target) < 2e-8 * max(1, target) \
                and abs(lower_bound(d, sufficient) - target) < 2e-8 * max(1, target)
            record("inverse_bound_brackets", f"d{d}_target{target:g}", passed,
                   target=target, necessary_budget=necessary,
                   constructive_sufficient_budget=sufficient)
            inverse_rows.append({"dimension": d, "target_Delta": target,
                                 "necessary_K": necessary,
                                 "constructive_sufficient_K": sufficient,
                                 "two_term_inverse": leading_inverse,
                                 "necessary_residual_over_Delta":
                                   (necessary - leading_inverse) / target,
                                 "sufficient_residual_over_Delta":
                                   (sufficient - leading_inverse) / target})
    return rows, inverse_rows


def elliptic_diagnostics() -> list[dict]:
    rows = []
    for m in [.001, .01, .1, .3, .5, .7, .9, .99]:
        ke, ee, k = ellipk(m), ellipe(m), math.sqrt(m)
        def primitive(t):
            _, cn, dn, _ = ellipj(2 * ke * t, m)
            return math.log((dn - k * cn) / (1 - k))
        gp = quad(lambda t: math.exp(2 * primitive(t)), 0, 1,
                  epsabs=2e-11, epsrel=2e-11)[0]
        gm = quad(lambda t: math.exp(-2 * primitive(t)), 0, 1,
                  epsabs=2e-11, epsrel=2e-11)[0]
        value = .5 * math.log(gp * gm)
        closed = math.log((2 * ee - (1 - m) * ke) / ((1 - m) * ke))
        budget_integral = 2 * quad(
            lambda t: (2 * ke * k * ellipj(2 * ke * t, m)[0])**2,
            0, 1, epsabs=2e-11, epsrel=2e-11)[0]
        budget_closed = 8 * ke * (ke - ee)
        passed = abs(value - closed) < 1e-10 \
            and abs(budget_integral - budget_closed) < 1e-9
        record("elliptic_protocol_evaluation", f"m{m:g}", passed,
               determinant_log_difference=abs(value - closed),
               budget_difference=abs(budget_integral - budget_closed))
        rows.append({"m": m, "K_integrated": budget_integral,
                     "K_closed": budget_closed, "Delta_integrated": value,
                     "Delta_closed": closed, "difference": value - closed})
    return rows


def solve_piecewise_covariance(matrices: list[np.ndarray]):
    dimension = len(matrices[0])
    times = np.linspace(0, 1, len(matrices) + 1)
    initial = np.zeros(dimension * dimension)
    solutions = []
    for j, matrix in enumerate(matrices):
        def rhs(t, flat, matrix=matrix):
            q = flat.reshape(dimension, dimension)
            return (matrix @ q + q @ matrix.T + np.eye(dimension)).ravel()
        solution = solve_ivp(rhs, (times[j], times[j + 1]), initial,
                             method="DOP853", rtol=RTOL, atol=ATOL,
                             dense_output=True)
        if not solution.success:
            raise RuntimeError(solution.message)
        initial = solution.y[:, -1]
        solutions.append(solution)
    return times, solutions


def random_covariance_diagnostics(rng: np.random.Generator):
    summaries, sample_rows = [], []
    epsilon = 1e-7
    for d in [2, 3, 4, 5]:
        for trial, target_budget in enumerate([.5, 2., 8., 32.]):
            count = 8
            symmetrics, skews = [], []
            for _ in range(count):
                raw = rng.normal(size=(d, d))
                s = (raw + raw.T) / 2
                s -= np.trace(s) / d * np.eye(d)
                symmetrics.append(s)
                skews.append((raw - raw.T) / 2)
            raw_energy = sum(np.sum(s * s) for s in symmetrics) / count
            factor = math.sqrt(target_budget / raw_energy)
            symmetrics = [s * factor for s in symmetrics]
            matrices = [s + .7 * factor * w for s, w in zip(symmetrics, skews)]
            times, solutions = solve_piecewise_covariance(matrices)

            q0 = solutions[0].sol(epsilon).reshape(d, d)
            lambdas0 = np.linalg.eigvalsh((q0 + q0.T) / 2)
            # The omitted initial interval is recorded, not treated as an exact
            # derivative calculation at the fully degenerate covariance Q(0)=0.
            state = np.r_[lambdas0, 0., 0.]
            largest_relative_error = 0.
            smallest_sampled_gap = math.inf
            min_loss_density = math.inf
            energy_reference = 0.
            for j, (matrix, s, solution) in enumerate(zip(matrices, symmetrics, solutions)):
                left, right = max(epsilon, times[j]), times[j + 1]
                s_energy = float(np.sum(s * s))
                energy_reference += (right - left) * s_energy
                def replacement_rhs(t, state, s=s, solution=solution, s_energy=s_energy):
                    q = solution.sol(t).reshape(d, d)
                    _, vectors = np.linalg.eigh((q + q.T) / 2)
                    a = np.diag(vectors.T @ s @ vectors)
                    e = float(a @ a)
                    return np.r_[2 * a * state[:d] + 1, e, s_energy - e]
                replacement = solve_ivp(replacement_rhs, (left, right), state,
                                        method="DOP853", rtol=RTOL, atol=ATOL,
                                        dense_output=True)
                if not replacement.success:
                    raise RuntimeError(replacement.message)
                state = replacement.y[:, -1]
                for t in np.linspace(left, right, 25)[1:]:
                    q = solution.sol(t).reshape(d, d)
                    lam, vectors = np.linalg.eigh((q + q.T) / 2)
                    a = np.diag(vectors.T @ s @ vectors)
                    repl = replacement.sol(t)[:d]
                    error = float(np.max(np.abs(repl - lam) / np.maximum(lam, 1e-12)))
                    gap = float(np.min(np.diff(lam)))
                    loss = s_energy - float(a @ a)
                    largest_relative_error = max(largest_relative_error, error)
                    smallest_sampled_gap = min(smallest_sampled_gap, gap)
                    min_loss_density = min(min_loss_density, loss)
                    sample_rows.append({"dimension": d, "trial": trial,
                                        "K": target_budget, "time": float(t),
                                        "relative_spectrum_error": error,
                                        "minimum_eigenvalue_gap": gap,
                                        "strain_loss_density": loss,
                                        "trace_replacement_control": float(np.sum(a))})
            energy_error = abs(state[d] + state[d + 1] - energy_reference)
            noncommutation = max(float(np.linalg.norm(matrices[j] @ matrices[j + 1]
                                - matrices[j + 1] @ matrices[j]))
                                 for j in range(count - 1))
            full_q = solutions[-1].y[:, -1].reshape(d, d)
            sign, logdet = np.linalg.slogdet((full_q + full_q.T) / 2)
            delta = .5 * logdet
            passed = largest_relative_error < 2e-6 and min_loss_density > -2e-10 \
                and energy_error < 2e-7 * max(1, energy_reference) \
                and state[d] <= energy_reference + 2e-8 \
                and sign == 1 and delta <= upper_bound(d, target_budget) + 2e-8
            row = {"dimension": d, "trial": trial, "K": target_budget,
                   "initialization_time": epsilon,
                   "sampled_times": 24 * count,
                   "max_relative_spectrum_error": largest_relative_error,
                   "smallest_sampled_eigenvalue_gap": smallest_sampled_gap,
                   "strain_cost_on_tested_interval": energy_reference,
                   "diagonal_cost_on_tested_interval": float(state[d]),
                   "discarded_strain_cost": float(state[d + 1]),
                   "minimum_loss_density": min_loss_density,
                   "energy_balance_error": energy_error,
                   "max_adjacent_commutator_norm": noncommutation,
                   "Delta": float(delta), "universal_upper": upper_bound(d, target_budget),
                   "passed": bool(passed)}
            record("random_matrix_replacement", f"d{d}_trial{trial}", passed,
                   **{key: value for key, value in row.items() if key != "passed"})
            summaries.append(row)
    return summaries, sample_rows


JZ = np.array([[0., -1., 0.], [1., 0., 0.], [0., 0., 0.]])
JX = np.array([[0., 0., 0.], [0., 0., -1.], [0., 1., 0.]])


def rotation_example(t):
    theta, phi = 1.1 * math.sin(2 * math.pi * t) + .3 * t, .5 * math.sin(math.pi * t)
    theta_dot, phi_dot = 2.2 * math.pi * math.cos(2 * math.pi * t) + .3, \
        .5 * math.pi * math.cos(math.pi * t)
    ct, st, cp, sp_ = math.cos(theta), math.sin(theta), math.cos(phi), math.sin(phi)
    rz = np.array([[ct, -st, 0.], [st, ct, 0.], [0., 0., 1.]])
    rx = np.array([[1., 0., 0.], [0., cp, -sp_], [0., sp_, cp]])
    rotation = rz @ rx
    omega = theta_dot * JZ + phi_dot * rz @ JX @ rz.T
    rate = 1.2 + .8 * math.sin(math.pi * t)**2
    a = np.array([rate, -rate, 0.])
    s = rotation @ np.diag(a) @ rotation.T
    return rotation, a, s + omega


def rotating_diagnostics() -> list[dict]:
    def scalar_rhs(t, q):
        _, a, _ = rotation_example(t)
        return 2 * a * q + 1
    diagonal = solve_ivp(scalar_rhs, (0, 1), np.zeros(3), method="DOP853",
                         rtol=RTOL, atol=ATOL, dense_output=True)
    def full_rhs(t, flat):
        _, _, a = rotation_example(t)
        q = flat.reshape(3, 3)
        return (a @ q + q @ a.T + np.eye(3)).ravel()
    full = solve_ivp(full_rhs, (0, 1), np.zeros(9), method="DOP853",
                     rtol=RTOL, atol=ATOL, dense_output=True)
    if not diagonal.success or not full.success:
        raise RuntimeError("Rotating example ODE integration failed")
    rows = []
    matrix_errors, spectrum_errors, loss_errors = [], [], []
    for t in np.linspace(0, 1, 241):
        rotation, a, drift = rotation_example(float(t))
        eigs = diagonal.sol(t)
        expected = rotation @ np.diag(eigs) @ rotation.T
        observed = full.sol(t).reshape(3, 3)
        observed = (observed + observed.T) / 2
        values, vectors = np.linalg.eigh(observed)
        s = (drift + drift.T) / 2
        diagonal_s = np.diag(vectors.T @ s @ vectors)
        loss = float(np.sum(s * s) - diagonal_s @ diagonal_s)
        matrix_error = float(np.linalg.norm(observed - expected))
        spectrum_error = float(np.max(np.abs(values - np.sort(eigs))))
        # At t=0 every eigenbasis is permitted, so do not use its arbitrary
        # numerical basis to assess the equality criterion.
        if t > 0:
            loss_errors.append(abs(loss))
        matrix_errors.append(matrix_error)
        spectrum_errors.append(spectrum_error)
        rows.append({"time": float(t), "lambda_small": float(np.min(eigs)),
                     "lambda_middle": float(np.sort(eigs)[1]),
                     "lambda_large": float(np.max(eigs)),
                     "full_lambda_small": float(values[0]),
                     "full_lambda_middle": float(values[1]),
                     "full_lambda_large": float(values[2]),
                     "Q12": float(observed[0, 1]), "Q13": float(observed[0, 2]),
                     "Q23": float(observed[1, 2]), "matrix_error": matrix_error,
                     "spectrum_error": spectrum_error})
    passed = max(matrix_errors) < 2e-8 and max(spectrum_errors) < 2e-8 \
        and max(loss_errors) < 2e-8
    record("rotating_equality_example", "three_dimensional_two_axis_rotation", passed,
           sampled_times=len(rows), max_absolute_matrix_error=max(matrix_errors),
           max_absolute_spectrum_error=max(spectrum_errors),
           max_absolute_strain_loss_away_from_zero=max(loss_errors),
           initial_degenerate_basis_excluded_from_loss=True)
    return rows


def anisotropic_boundary_diagnostic() -> dict:
    t = sp.symbols("t", real=True)
    rotation = sp.Matrix([[sp.cos(sp.pi * t), -sp.sin(sp.pi * t)],
                          [sp.sin(sp.pi * t), sp.cos(sp.pi * t)]])
    noise = sp.diag(1, 4)
    integrand = rotation * noise * rotation.T
    q = integrand.applyfunc(lambda x: sp.integrate(x, (t, 0, 1)))
    passed = q == sp.Rational(5, 2) * sp.eye(2) and q.det() == sp.Rational(25, 4)
    record("anisotropic_boundary_counterexample", "zero_strain_rotation", passed,
           covariance=q.tolist(), determinant=q.det(), baseline_determinant=noise.det())
    return {"noise_matrix": [[1, 0], [0, 4]], "drift": "pi * [[0,-1],[1,0]]",
            "time": 1, "strain_budget": 0, "covariance": plain(q.tolist()),
            "determinant": str(q.det()), "baseline_determinant": str(noise.det()),
            "relative_log_volume_gain": "log(5/4)",
            "scope": "Different model: this refutes removing isotropic-noise assumption."}


def make_figures(figures: Path, rotating_rows: list[dict]):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "axes.spines.top": False, "axes.spines.right": False,
                         "axes.labelsize": 10, "axes.titlesize": 11,
                         "legend.fontsize": 9, "savefig.dpi": 190})
    colors = ["#2563a6", "#c45b23", "#188370", "#8046a8"]
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.4), constrained_layout=True)
    grid = np.logspace(-3, 6, 300)
    for d, color in zip([2, 3, 4, 8], colors):
        lo = np.array([lower_bound(d, k) for k in grid]) / np.sqrt(grid)
        hi = np.array([upper_bound(d, k) for k in grid]) / np.sqrt(grid)
        axes[0].fill_between(grid, lo, hi, color=color, alpha=.09)
        axes[0].plot(grid, lo, color=color, label=f"d = {d}", linewidth=1.7)
        axes[0].plot(grid, hi, color=color, linestyle="--", linewidth=1.2)
    axes[0].set(xscale="log", xlabel="Strain budget K",
                ylabel=r"Information gain / $\sqrt{K}$",
                title="A. Constructive lower and universal upper bounds")
    axes[0].legend(ncol=2, loc="lower right", frameon=False)
    axes[0].grid(alpha=.18, which="major")
    axes[0].text(.03, .97, "Solid: constant strain\nDashed: proved upper bound",
                 transform=axes[0].transAxes, va="top", fontsize=9,
                 bbox={"facecolor": "white", "alpha": .85, "edgecolor": "none"})
    d, grid2 = 3, np.logspace(0, 8, 320)
    lead = np.sqrt(c_dimension(d) * grid2)
    correction = d / 4 * np.log(grid2)
    lo = np.array([lower_bound(d, k) for k in grid2]) - lead + correction
    hi = np.array([upper_bound(d, k) for k in grid2]) - lead + correction
    axes[1].fill_between(grid2, lo, hi, color=colors[1], alpha=.12,
                         label="Interval containing the optimum")
    axes[1].plot(grid2, lo, color=colors[1], linewidth=1.9,
                 label="Constant-strain lower bound")
    axes[1].plot(grid2, hi, color="#343a40", linestyle="--", linewidth=1.6,
                 label="Universal upper bound")
    axes[1].axhline(lower_residual_constant(3), color=colors[2], linestyle=":",
                    linewidth=1.5, label="Constructive residual limit")
    axes[1].set(xscale="log", xlabel="Strain budget K",
                ylabel=r"$\Delta-\sqrt{2K/3}+(3/4)\log K$",
                title="B. Three-dimensional logarithmic correction")
    axes[1].grid(alpha=.18, which="major")
    axes[1].legend(loc="lower right", frameon=False, fontsize=8.5)
    fig.savefig(figures / "bounds.png")
    plt.close(fig)

    t = np.array([r["time"] for r in rotating_rows])
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3), constrained_layout=True)
    for suffix, color, symbol in zip(["small", "middle", "large"], colors, ["o", "s", "^"]):
        exact = np.array([r["lambda_" + suffix] for r in rotating_rows])
        full = np.array([r["full_lambda_" + suffix] for r in rotating_rows])
        axes[0].plot(t, exact, color=color, linewidth=1.7,
                     label=f"{suffix.capitalize()} eigenvalue")
        axes[0].plot(t[::16], full[::16], linestyle="none", marker=symbol,
                     markerfacecolor="none", markersize=4, color=color)
    axes[0].set(xlabel="Time", ylabel="Normalized covariance eigenvalue",
                title="A. Full rotating flow and diagonal replacement")
    axes[0].text(.03, .97, "Lines: diagonal ODE\nMarkers: full matrix ODE",
                 transform=axes[0].transAxes, va="top", fontsize=9)
    axes[0].legend(loc="center left", frameon=False)
    axes[0].grid(alpha=.18)
    for key, color in zip(["Q12", "Q13", "Q23"], colors):
        axes[1].plot(t, [r[key] for r in rotating_rows], color=color,
                     linewidth=1.7, label=key)
    axes[1].axhline(0, color="#646464", linewidth=.7)
    axes[1].set(xlabel="Time", ylabel="Covariance component",
                title="B. Laboratory-frame covariance keeps rotating")
    axes[1].legend(frameon=False)
    axes[1].grid(alpha=.18)
    fig.savefig(figures / "rotating_spectrum.png")
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-root", type=Path,
                        default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    output = args.output_root.resolve()
    results, figures = output / "results", output / "figures"
    results.mkdir(parents=True, exist_ok=True)
    figures.mkdir(parents=True, exist_ok=True)
    (results / "runs").mkdir(exist_ok=True)
    rng = np.random.default_rng(SEED)
    started = datetime.now(timezone.utc)
    source_hash = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    failures = []
    try:
        exact = exact_algebra(rng)
        save_json(results / "exact_bernoulli.json", exact)
        bounds, inverse = bound_diagnostics()
        save_csv(results / "bounds.csv", bounds)
        save_csv(results / "inverse_brackets.csv", inverse)
        elliptic = elliptic_diagnostics()
        save_csv(results / "elliptic_protocol.csv", elliptic)
        random_summary, random_samples = random_covariance_diagnostics(rng)
        save_json(results / "random_covariance.json", random_summary)
        save_csv(results / "random_covariance_samples.csv", random_samples)
        rotating = rotating_diagnostics()
        save_csv(results / "rotating_spectrum.csv", rotating)
        boundary = anisotropic_boundary_diagnostic()
        save_json(results / "anisotropic_boundary.json", boundary)
        make_figures(figures, rotating)
    except Exception as exc:
        # Preserve all completed checks and the actual exception.  A later run
        # appends a new receipt; it never erases this run's failure receipt.
        record("execution", "uncaught_exception", False,
               exception_type=type(exc).__name__, message=str(exc))
        failures.append({"exception_type": type(exc).__name__, "message": str(exc)})
    finished = datetime.now(timezone.utc)
    group_counts = Counter(check["group"] for check in CHECKS)
    failed_checks = [check for check in CHECKS if not check["passed"]]
    summary = {"schema": "linear-flow-mixing-finite-diagnostics-v1",
               "seed": SEED, "source_sha256": source_hash,
               "started_utc": started.isoformat(), "finished_utc": finished.isoformat(),
               "duration_seconds": (finished - started).total_seconds(),
               "environment": {"python": platform.python_version(), "numpy": np.__version__,
                               "scipy": scipy.__version__, "sympy": sp.__version__,
                               "matplotlib": matplotlib.__version__},
               "ode_tolerances": {"rtol": RTOL, "atol": ATOL},
               "checks_total": len(CHECKS), "checks_passed": len(CHECKS) - len(failed_checks),
               "checks_failed": len(failed_checks), "groups": dict(group_counts),
               "status": "PASS_FINITE_DIAGNOSTICS" if not failed_checks else "FAIL",
               "limitations": ["Finite diagnostics do not prove continuum optimization or asymptotics.",
                               "Floating-point ODE calculations are not interval-certified.",
                               "Random spectral replacement starts at t=1e-7 from the reference spectrum.",
                               "The anisotropic example deliberately lies outside the main theorem.",
                               "No Lean source, compilation, or formal proof is performed."],
               "failures": failed_checks, "exceptions": failures}
    save_json(results / "checks.json", CHECKS)
    save_json(results / "summary.json", summary)
    run_name = started.strftime("run_%Y%m%dT%H%M%S_%fZ") + ".json"
    save_json(results / "runs" / run_name, {"summary": summary, "checks": CHECKS})
    print(json.dumps({"status": summary["status"], "checks": summary["checks_total"],
                      "passed": summary["checks_passed"], "failed": summary["checks_failed"],
                      "groups": summary["groups"], "source_sha256": source_hash,
                      "summary_path": str(results / "summary.json"),
                      "run_receipt": str(results / "runs" / run_name)}, indent=2))
    return 0 if not failed_checks else 1


if __name__ == "__main__":
    raise SystemExit(main())
