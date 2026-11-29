#!/usr/bin/env python3
"""Reproducible diagnostics for proved bounds. Numerical output is not a proof.

High-cost calculations use scalar mpmath expressions. Noncommuting matrix
calculations deliberately stay at low/medium cost to avoid ill conditioning.
"""
from __future__ import annotations

import hashlib
import json
import math
import platform
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np
import scipy
from scipy.linalg import expm

CASE_ROOT = Path(__file__).resolve().parents[1]
RESULTS = CASE_ROOT / "results"
FIGURES = CASE_ROOT / "figures"
SEED = 20261129
mp.mp.dps = 90


def dec(x: mp.mpf) -> str:
    return mp.nstr(x, 40)


def scalar_values(ell: mp.mpf, delta: mp.mpf, c: mp.mpf) -> dict:
    if ell == 0:
        val = mp.log1p(c)
        return {"a": mp.mpf(0), "b": mp.mpf(0), "U": mp.mpf(1),
                "V": mp.mpf(1), "I": val, "lower": val, "upper": val}
    a = min(ell / 3, (ell + delta) / 4)
    b = 4 * a - ell
    # expm1 avoids cancellation near zero. Both expressions are positive.
    U = (2 * mp.expm1(a) - mp.expm1(b) - 2 * mp.expm1(-a)) / ell
    V = (2 * mp.expm1(a) + mp.expm1(-b) - 2 * mp.expm1(-a)) / ell
    val = (mp.log1p(c / U) + mp.log1p(c / V)) / 2
    lower_open = mp.log1p(c * mp.exp(-ell / 3)) / 2
    lower_closed_by_extension = mp.log1p(c * mp.exp(-(ell + delta) / 4))
    lower = max(lower_open, lower_closed_by_extension)
    upper = mp.log1p(c * ell / (2 * mp.sinh(a)))
    return {"a": a, "b": b, "U": U, "V": V, "I": val,
            "lower": lower, "upper": upper}


def scalar_diagnostics() -> dict:
    lengths = [mp.mpf(v) for v in [0, "0.01", "0.1", "0.5", 1, 2, 5, 10,
                                   20, 40, 80, 160, 320, 640]]
    ratios = [mp.mpf(0), mp.mpf("0.05"), mp.mpf("0.2"), mp.mpf(1) / 3,
              mp.mpf("0.5"), mp.mpf(1), mp.mpf(2)]
    cs = [mp.mpf("0.01"), mp.mpf(1), mp.mpf(100)]
    rows = []
    min_lower_margin = mp.inf
    min_upper_margin = mp.inf
    for ell in lengths:
        for rho in ratios:
            for c in cs:
                r = scalar_values(ell, rho * ell, c)
                low_margin = (r["I"] - r["lower"]) / r["I"]
                up_margin = (r["upper"] - r["I"]) / r["I"]
                assert low_margin >= -mp.mpf("1e-75")
                assert up_margin >= -mp.mpf("1e-75")
                min_lower_margin = min(min_lower_margin, low_margin)
                min_upper_margin = min(min_upper_margin, up_margin)
                rows.append({"sqrt_q": dec(ell), "delta_over_sqrt_q": dec(rho),
                             "c": dec(c), **{k: dec(v) for k, v in r.items()}})

    # Independent adaptive quadrature of the three travel legs.
    quadrature_checks = []
    for ell in map(mp.mpf, ["0.1", 1, 10, 40]):
        for rho in [mp.mpf(0), mp.mpf("0.2"), mp.mpf(1)]:
            r = scalar_values(ell, rho * ell, mp.mpf(1))
            a, b = r["a"], r["b"]
            U_quad = (mp.quad(lambda x: mp.exp(x), [-a, 0])
                      + mp.quad(lambda x: mp.exp(x), [-a, a])
                      + mp.quad(lambda x: mp.exp(x), [b, a])) / ell
            V_quad = (mp.quad(lambda x: mp.exp(-x), [-a, 0])
                      + mp.quad(lambda x: mp.exp(-x), [-a, a])
                      + mp.quad(lambda x: mp.exp(-x), [b, a])) / ell
            err = max(abs(U_quad / r["U"] - 1), abs(V_quad / r["V"] - 1))
            assert err < mp.mpf("1e-75")
            quadrature_checks.append({"sqrt_q": dec(ell), "rho": dec(rho),
                                      "relative_error": dec(err)})

    asymptotic = []
    for ell_int in [20, 40, 80, 160, 320, 640, 1280, 2560]:
        ell = mp.mpf(ell_int)
        for rho in [mp.mpf(0), mp.mpf("0.1"), mp.mpf("0.25"),
                    mp.mpf(1) / 3, mp.mpf("0.5"), mp.mpf(1)]:
            r = scalar_values(ell, rho * ell, mp.mpf(1))
            asymptotic.append({
                "sqrt_q": dec(ell), "rho": dec(rho),
                "proved_limit": dec(min(mp.mpf(1) / 3, (1 + rho) / 4)),
                "construction_rate": dec(-mp.log(r["I"]) / ell),
                "optimal_rate_lower_from_construction": dec(-mp.log(r["I"]) / ell),
                "optimal_rate_upper_from_converse": dec(-mp.log(r["lower"]) / ell),
                "scaled_construction_I_exp_a_over_sqrt_q": dec(r["I"] * mp.exp(r["a"]) / ell),
            })

    return {
        "working_decimal_precision": mp.mp.dps,
        "precision_is_not_an_interval_certificate": True,
        "finite_cases": len(rows), "finite_sqrt_q_range": ["0", "640"],
        "c_values": [dec(c) for c in cs], "rho_values": [dec(r) for r in ratios],
        "minimum_relative_lower_margin": dec(min_lower_margin),
        "minimum_relative_upper_margin": dec(min_upper_margin),
        "quadrature_cases": len(quadrature_checks),
        "max_quadrature_relative_error": dec(max(mp.mpf(x["relative_error"]) for x in quadrature_checks)),
        "asymptotic_cases": len(asymptotic), "asymptotic_max_sqrt_q": "2560",
        "finite_rows": rows, "quadrature_rows": quadrature_checks, "asymptotic_rows": asymptotic,
    }


def gramian_quad(As: list[np.ndarray], durations: np.ndarray, order: int) -> tuple[np.ndarray, np.ndarray]:
    nodes, weights = np.polynomial.legendre.leggauss(order)
    F = np.eye(2)
    B = np.zeros((2, 2))
    for A, dt in zip(As, durations):
        for node, weight in zip(nodes, weights):
            tau = dt * (node + 1) / 2
            Ft = expm(A * tau) @ F
            Gi = np.linalg.inv(Ft)
            B += weight * dt / 2 * (Gi @ Gi.T)
        F = expm(A * dt) @ F
    return B, F


def info_from_B(B: np.ndarray, c: float = 1.0) -> float:
    eigenvalues = np.linalg.eigvalsh((B + B.T) / 2)
    assert eigenvalues[0] > 0
    return float(0.5 * np.log1p(c / eigenvalues).sum())


def random_matrix_diagnostics() -> dict:
    rng = np.random.default_rng(SEED)
    rows = []
    for case in range(72):
        count = int(rng.integers(4, 9))
        durations = rng.dirichlet(np.full(count, 3.0))
        Ss = []
        Ws = []
        for _ in range(count):
            p, r = rng.normal(size=2)
            w = rng.normal(scale=1.25)
            Ss.append(np.array([[p, r], [r, -p]]))
            Ws.append(np.array([[0., -w], [w, 0.]]))
        target_q = float(np.exp(rng.uniform(np.log(0.02), np.log(36.0))))
        initial_q = 2 * sum(dt * np.trace(S @ S) for dt, S in zip(durations, Ss))
        scale = math.sqrt(target_q / initial_q)
        Ss = [S * scale for S in Ss]
        As = [S + W for S, W in zip(Ss, Ws)]
        q = float(2 * sum(dt * np.trace(S @ S) for dt, S in zip(durations, Ss)))
        B24, _ = gramian_quad(As, durations, 24)
        B48, Fend = gramian_quad(As, durations, 48)
        quad_err = float(np.linalg.norm(B24 - B48) / np.linalg.norm(B48))

        # A second route propagates the output noise by exact block exponentials.
        F = np.eye(2)
        Q = np.zeros((2, 2))
        metric_residual = 0.
        det_h_residual = 0.
        max_h_condition = 1.
        for A, S, dt in zip(As, Ss, durations):
            Ft = expm(A * dt / 2) @ F
            Gi = np.linalg.inv(Ft)
            H = Gi @ Gi.T
            Hdot = -2 * Gi @ S @ Gi.T
            Lmat = np.linalg.solve(H, Hdot)
            speed2 = 0.5 * np.trace(Lmat @ Lmat)
            exact_speed2 = 2 * np.trace(S @ S)
            metric_residual = max(metric_residual, abs(speed2 - exact_speed2) / (1 + exact_speed2))
            det_h_residual = max(det_h_residual, abs(np.linalg.det(H) - 1))
            max_h_condition = max(max_h_condition, float(np.linalg.cond(H)))
            block = np.block([[A, np.eye(2)], [np.zeros((2, 2)), -A.T]])
            block_exp = expm(block * dt)
            E = block_exp[:2, :2]
            local = block_exp[:2, 2:] @ E.T
            Q = E @ Q @ E.T + 2 * local  # D=1; choose source covariance 2I, so c=1.
            F = E @ F
        invF = np.linalg.inv(F)
        B_noise = 0.5 * invF @ Q @ invF.T
        noise_err = float(np.linalg.norm(B_noise - B48) / np.linalg.norm(B48))
        direct_mi = 0.5 * (np.linalg.slogdet(2 * F @ F.T + Q)[1] - np.linalg.slogdet(Q)[1])
        mi = info_from_B(B48)
        mi_err = abs(direct_mi - mi)
        Hend = np.linalg.inv(Fend) @ np.linalg.inv(Fend).T
        delta = float(np.log(np.linalg.eigvalsh(Hend)[-1]))
        ell = math.sqrt(q)
        lower_open = 0.5 * np.log1p(np.exp(-ell / 3))
        lower_closure = np.log1p(np.exp(-(ell + delta) / 4))
        lower = max(lower_open, lower_closure)
        commutator = max(float(np.linalg.norm(As[i] @ As[i+1] - As[i+1] @ As[i]))
                         for i in range(count - 1))
        assert commutator > 1e-9
        assert quad_err < 2e-9
        assert noise_err < 2e-9
        assert metric_residual < 2e-8
        assert mi_err < 2e-8
        assert mi + 2e-9 >= lower
        rows.append({
            "case": case, "segments": count, "q": q, "endpoint_deformation": delta,
            "mutual_information": mi, "stronger_proved_lower_bound": float(lower),
            "lower_bound_margin": float(mi - lower),
            "quad_24_vs_48_relative_error": quad_err,
            "block_exponential_noise_relative_error": noise_err,
            "gaussian_channel_identity_absolute_error": mi_err,
            "metric_energy_identity_scaled_error": float(metric_residual),
            "max_determinant_H_error": float(det_h_residual),
            "max_sampled_condition_H": max_h_condition,
            "max_adjacent_commutator_frobenius": commutator,
            "durations": durations.tolist(), "A_segments": [A.tolist() for A in As],
        })
    return {
        "seed": SEED, "cases": len(rows), "floating_point": "float64",
        "q_range": [min(r["q"] for r in rows), max(r["q"] for r in rows)],
        "max_quad_relative_error": max(r["quad_24_vs_48_relative_error"] for r in rows),
        "max_noise_relative_error": max(r["block_exponential_noise_relative_error"] for r in rows),
        "max_metric_scaled_error": max(r["metric_energy_identity_scaled_error"] for r in rows),
        "max_gaussian_identity_error": max(r["gaussian_channel_identity_absolute_error"] for r in rows),
        "min_bound_margin": min(r["lower_bound_margin"] for r in rows),
        "max_sampled_condition_H": max(r["max_sampled_condition_H"] for r in rows),
        "all_cases_noncommuting": all(r["max_adjacent_commutator_frobenius"] > 1e-9 for r in rows),
        "rows": rows,
    }


def returning_rotating_diagnostics() -> dict:
    rows = []
    nodes, weights = np.polynomial.legendre.leggauss(48)
    J = np.array([[0., -1.], [1., 0.]])
    for q in [0.25, 1., 4., 16., 36.]:
        a = math.sqrt(q) / 4
        for amplitude in [0.3, 1.2, 3.0]:
            for winding in [0, 1]:
                B = np.zeros((2, 2))
                q_integral = 0.
                pointwise_error = 0.
                trace_error = 0.
                sampled_A = []
                intervals = [(0., 0.25, -4*a), (0.25, 0.75, 4*a), (0.75, 1., -4*a)]
                for left, right, velocity in intervals:
                    for node, weight in zip(nodes, weights):
                        u = left + (right - left) * (node + 1) / 2
                        w = (right - left) * weight / 2
                        if u < .25:
                            x = -4*a*u
                        elif u < .75:
                            x = -a + 4*a*(u-.25)
                        else:
                            x = a - 4*a*(u-.75)
                        theta = amplitude * math.sin(2 * math.pi * u) + 2 * math.pi * winding * u
                        theta_dot = 2 * math.pi * amplitude * math.cos(2 * math.pi * u) + 2 * math.pi * winding
                        R = np.array([[math.cos(theta), -math.sin(theta)],
                                      [math.sin(theta), math.cos(theta)]])
                        F = R @ np.diag([math.exp(-x/2), math.exp(x/2)])
                        invF = np.linalg.inv(F)
                        H = invF @ invF.T
                        reference = np.diag([math.exp(x), math.exp(-x)])
                        A = theta_dot * J + R @ np.diag([-velocity/2, velocity/2]) @ R.T
                        S = (A + A.T) / 2
                        pointwise_error = max(pointwise_error, float(np.linalg.norm(H-reference)))
                        trace_error = max(trace_error, abs(np.trace(A)))
                        B += w * H
                        q_integral += 2 * w * np.trace(S @ S)
                        if len(sampled_A) < 8:
                            sampled_A.append(A)
                Bexact = (math.sinh(a) / a) * np.eye(2)
                Berror = float(np.linalg.norm(B-Bexact) / np.linalg.norm(Bexact))
                mi = info_from_B(B)
                expected_mi = float(np.log1p(a / math.sinh(a)))
                lower = float(np.log1p(math.exp(-math.sqrt(q)/4)))
                theta_end = 2 * math.pi * winding
                Fend = np.array([[math.cos(theta_end), -math.sin(theta_end)],
                                 [math.sin(theta_end), math.cos(theta_end)]])
                end_error = float(np.linalg.norm(Fend-np.eye(2)))
                assert pointwise_error < 2e-12
                assert Berror < 2e-12
                assert abs(q_integral-q) < 2e-11
                assert abs(mi-expected_mi) < 2e-12
                assert end_error < 2e-12
                assert mi + 2e-12 >= lower
                commutator = max(np.linalg.norm(A @ sampled_A[0] - sampled_A[0] @ A)
                                 for A in sampled_A[1:])
                assert commutator > 1e-9
                rows.append({"q": q, "rotation_amplitude": amplitude, "rotation_winding": winding,
                             "pointwise_H_gauge_error": pointwise_error, "B_relative_error": Berror,
                             "q_integral_error": float(abs(q_integral-q)), "true_return_F_error": end_error,
                             "mutual_information": mi, "MI_diagonal_reference_error": abs(mi-expected_mi),
                             "closed_lower_bound": lower, "bound_margin": mi-lower,
                             "max_sampled_commutator": float(commutator), "trace_A_error": float(trace_error)})
    return {"cases": len(rows), "q_values": [0.25, 1., 4., 16., 36.],
            "max_pointwise_H_gauge_error": max(r["pointwise_H_gauge_error"] for r in rows),
            "max_B_relative_error": max(r["B_relative_error"] for r in rows),
            "max_q_error": max(r["q_integral_error"] for r in rows),
            "max_true_return_F_error": max(r["true_return_F_error"] for r in rows),
            "max_MI_reference_error": max(r["MI_diagonal_reference_error"] for r in rows),
            "all_cases_noncommuting": all(r["max_sampled_commutator"] > 1e-9 for r in rows),
            "rows": rows}


def make_figure() -> list[str]:
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5), constrained_layout=True)
    lengths = np.linspace(20, 600, 180)
    for rho, color, name, limiting in [(1., "#2166ac", "Free endpoint", 1/3),
                                     (0., "#b35806", "Identity return", 1/4)]:
        attained, converse = [], []
        for ell_float in lengths:
            ell = mp.mpf(str(ell_float))
            r = scalar_values(ell, mp.mpf(str(rho))*ell, mp.mpf(1))
            # For free endpoint use only the universal open converse.
            low = mp.log1p(mp.exp(-ell/3))/2 if rho else mp.log1p(mp.exp(-ell/4))
            attained.append(float(-mp.log(r["I"])/ell))
            converse.append(float(-mp.log(low)/ell))
        axes[0].fill_between(lengths, attained, converse, color=color, alpha=.13)
        axes[0].plot(lengths, attained, color=color, label=f"{name}: construction")
        axes[0].plot(lengths, converse, color=color, ls=":", label=f"{name}: converse")
        axes[0].axhline(limiting, color=color, lw=.8, alpha=.65)
    axes[0].set(xlabel=r"$\ell=\sqrt{q}$", ylabel=r"$-\log I\,/\,\sqrt{q}$",
                title="Proved brackets for the optimal rate (c = 1)")
    axes[0].legend(fontsize=8, loc="lower right")
    axes[0].grid(alpha=.2)

    rhos = np.linspace(0, 1, 180)
    limit = np.minimum(1/3, (1+rhos)/4)
    axes[1].plot(rhos, limit, color="#202020", lw=2, label="Proved asymptotic exponent")
    for ell_int, color in [(80, "#80b1d3"), (320, "#377eb8"), (1280, "#08519c")]:
        construction = []
        for rho in rhos:
            ell = mp.mpf(ell_int)
            r = scalar_values(ell, mp.mpf(str(rho))*ell, mp.mpf(1))
            construction.append(float(-mp.log(r["I"])/ell))
        axes[1].plot(rhos, construction, color=color, ls="--", lw=1.2,
                     label=rf"Construction at $\sqrt{{q}}={ell_int}$")
    axes[1].axvline(1/3, color="#666666", lw=.8, ls=":")
    axes[1].set(xlabel=r"$\rho=\delta/\sqrt{q}$", ylabel="Information-decay exponent",
                title="Residual-deformation phase diagram (c = 1)")
    axes[1].legend(fontsize=8, loc="lower right")
    axes[1].grid(alpha=.2)
    paths = []
    for ext in ["png", "pdf"]:
        p = FIGURES / f"information_cost_frontiers.{ext}"
        fig.savefig(p, dpi=200)
        paths.append(p.relative_to(CASE_ROOT).as_posix())
    plt.close(fig)
    return paths


def main() -> None:
    RESULTS.mkdir(parents=True, exist_ok=True)
    FIGURES.mkdir(parents=True, exist_ok=True)
    scalar = scalar_diagnostics()
    matrices = random_matrix_diagnostics()
    rotating = returning_rotating_diagnostics()
    figures = make_figure()
    report = {
        "kind": "reproducible_scientific_diagnostics",
        "not_a_proof_or_lean_verification": True,
        "claim_scope": "Checks formula consistency and finite examples of already proved inequalities.",
        "versions": {"python": platform.python_version(),
                     "numpy": np.__version__, "scipy": scipy.__version__, "mpmath": mp.__version__,
                     "matplotlib": matplotlib.__version__},
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "scalar": scalar, "random_noncommuting_controls": matrices,
        "time_varying_rotation_true_return": rotating, "figures": figures,
        "figure_caption": (
            "Left: the shaded intervals bound the unknown exact optimum of -log(I)/sqrt(q), "
            "between explicit attainable constructions and universal converse bounds; no curve "
            "is labelled an exact finite-budget optimum. Horizontal levels are the proved limits "
            "1/3 and 1/4. Right: the solid curve is the proved asymptotic function "
            "min(1/3,(1+rho)/4), while dashed curves show only explicit finite-budget constructions. "
            "All scalar curves use c=1. The residual-deformation constraint permits a terminal "
            "rigid rotation; the rho=0 construction in fact returns the full flow to I."
        ),
    }
    target = RESULTS / "numerical_results.json"
    target.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    summary = {
        "scalar_finite_cases": scalar["finite_cases"],
        "scalar_quadrature_cases": scalar["quadrature_cases"],
        "scalar_asymptotic_cases": scalar["asymptotic_cases"],
        "random_matrix_cases": matrices["cases"],
        "returning_rotation_cases": rotating["cases"],
        "max_random_noise_relative_error": matrices["max_noise_relative_error"],
        "max_random_metric_scaled_error": matrices["max_metric_scaled_error"],
        "max_returning_rotation_B_error": rotating["max_B_relative_error"],
        "output": str(target),
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
