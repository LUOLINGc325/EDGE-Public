"""Independent formative numerical checks; not a proof or a final audit."""
from __future__ import annotations
import json
import math
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
HALF = math.pi / 2


def point_minimizer(x: float, weight: float, multiplier: float) -> float:
    """Magnitude of one selected global minimizer for x in [0,pi/2]."""
    if weight == 0 or x == 0:
        return 0.0
    if multiplier == 0:
        return x
    if abs(x - HALF) < 1e-14:
        if multiplier >= weight:
            return 0.0
        return brentq(
            lambda t: weight * math.sin(2*t)/(2*t) - multiplier,
            1e-12, HALF, xtol=2e-14,
        )
    return brentq(
        lambda t: weight * math.sin(2*(x-t)) - 2*multiplier*t,
        0.0, x, xtol=2e-14,
    )


def constant_weight_param(multiplier: float) -> dict[str, float]:
    if multiplier >= 1:
        a = HALF
    else:
        t = point_minimizer(HALF, 1.0, multiplier)
        a = HALF-t
    density = lambda r: 1 + math.cos(2*r)/multiplier
    b2 = 2/math.pi * quad(
        lambda r: (math.sin(2*r)/(2*multiplier))**2*density(r),
        0, a, epsabs=3e-13, epsrel=3e-13,
    )[0]
    value = 2/math.pi * quad(
        lambda r: math.sin(r)**2*density(r),
        0, a, epsabs=3e-13, epsrel=3e-13,
    )[0]
    direct_b2 = 2/math.pi * quad(
        lambda x: point_minimizer(x, 1, multiplier)**2,
        0, HALF, epsabs=3e-12, epsrel=3e-12,
    )[0]
    direct_value = 2/math.pi * quad(
        lambda x: math.sin(x-point_minimizer(x, 1, multiplier))**2,
        0, HALF, epsabs=3e-12, epsrel=3e-12,
    )[0]
    return {
        "lambda": multiplier, "a": a, "b": math.sqrt(b2),
        "b_squared": b2, "V": value,
        "direct_b_squared_error": abs(b2-direct_b2),
        "direct_value_error": abs(value-direct_value),
    }


def main() -> None:
    rng = np.random.default_rng(573912)
    grid = np.linspace(-3*math.pi, 3*math.pi, 100001)
    min_gap = float("inf")
    max_stationarity = 0.0
    cases = [(x, w, l) for x in [0, 0.001, 0.1, 0.8, HALF-1e-5, HALF]
             for w in [0, 0.03, 1, 4] for l in [0.001, 0.1, 0.99, 1, 1.01, 5]]
    cases += [(float(rng.uniform(0, HALF)), float(rng.uniform(0.01, 5)),
               float(10**rng.uniform(-3, 2))) for _ in range(100)]
    for x, w, l in cases:
        theta = point_minimizer(x, w, l)
        objective = w*math.sin(x-theta)**2 + l*theta**2
        brute = np.min(w*np.sin(x-grid)**2 + l*grid**2)
        min_gap = min(min_gap, float(brute-objective))
        if theta > 1e-10 and theta < x-1e-10:
            max_stationarity = max(max_stationarity,
                abs(l*theta - w*math.sin(2*(x-theta))/2))
    rows = [constant_weight_param(l) for l in
            [0.01, 0.1, 0.25, 0.5, 0.8, 1, 1.2, 2, 5, 20, 100]]
    linear_error = max(abs(r["V"]-(0.5-r["b"]/math.sqrt(2)))
                       for r in rows if r["lambda"] >= 1)

    # Independently evaluate the two-channel inverse-transpose functional.
    matrix_error = 0.0
    for _ in range(100):
        rho = float(rng.uniform(.01, .99))
        phase = float(rng.uniform(-math.pi, math.pi))
        amp1, amp2 = np.exp(rng.uniform(-2, 2, size=2))
        source = np.array([[amp1**2, amp1*amp2*rho*np.exp(1j*phase)],
                           [amp1*amp2*rho*np.exp(-1j*phase), amp2**2]])
        direct = .5*(np.trace(np.linalg.solve(source.T, source)).real - 2)
        formula = 2*rho*rho/(1-rho*rho)*math.sin(phase)**2
        matrix_error = max(matrix_error, abs(direct-formula))

    # Weighted dual certificate on a genuinely nonuniform phase/weight grid.
    omega = (np.arange(12000)+.5)*math.pi/12000
    phase = .4*np.sin(omega)+.75*np.sin(3*omega)
    weight = .2+1.6*np.sin(omega)**2
    weighted = []
    for l in [.02, .1, .5, 2, 10]:
        selected = np.array([point_minimizer(abs(x), w, l)*np.sign(x)
                             for x, w in zip(phase, weight)])
        budget2 = float(np.mean(selected**2))
        value = float(np.mean(weight*np.sin(phase-selected)**2))
        lag_min = float(np.mean(weight*np.sin(phase-selected)**2 + l*selected**2))
        dual = lag_min-l*budget2
        # Random feasible L2 competitors; no optimization claim is based on these.
        best_random_gap = float("inf")
        for _ in range(100):
            coeff = rng.normal(size=8)
            competitor = sum(coeff[j-1]*np.sin(j*omega) for j in range(1, 9))
            competitor *= math.sqrt(budget2/np.mean(competitor**2))*rng.uniform(.5, 1)
            gap = float(np.mean(weight*np.sin(phase-competitor)**2))-value
            best_random_gap = min(best_random_gap, gap)
        weighted.append({"lambda": l, "budget_squared": budget2,
                         "value": value, "primal_dual_error": abs(value-dual),
                         "smallest_random_feasible_excess": best_random_gap})

    result = {
        "scope": "Independent formative finite numerical diagnostics only; analytic proof is separate.",
        "pointwise_cases": len(cases),
        "global_grid_points_per_case": len(grid),
        "smallest_global_grid_minus_selected_objective": min_gap,
        "max_interior_stationarity_residual": max_stationarity,
        "constant_weight_rows": rows,
        "small_budget_linear_branch_max_error": linear_error,
        "two_channel_direct_matrix_cases": 100,
        "two_channel_direct_matrix_max_error": matrix_error,
        "weighted_dual_checks": weighted,
        "critical_budget": math.pi/math.sqrt(12),
        "linear_branch_endpoint": 1/math.sqrt(8),
        "lean_executed": False,
        "final_audit": False,
    }
    (HERE/"resource_frontier_diagnostics.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
