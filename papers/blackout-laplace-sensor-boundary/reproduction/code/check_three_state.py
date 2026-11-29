"""Finite diagnostics for the analytically proved rare-detection information law.

These computations are not a replacement for the analytic proof.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.special import zeta


def generator(theta: float, eps: float = 0.0) -> np.ndarray:
    return np.array([
        [-(2-eps), 1+theta-eps/2, 1-theta-eps/2],
        [1-theta-eps/2, -(2-eps), 1+theta-eps/2],
        [1+theta-eps/2, 1-theta-eps/2, -(2-eps)],
    ])


def p(theta: float, eps: float, t: float) -> np.ndarray:
    a = 3*(1-eps/2)
    return np.array([1/3 + 2/3*math.exp(-a*t)*math.cos(math.sqrt(3)*theta*t-2*math.pi*j/3) for j in range(3)])


def kl(theta: float, phi: float, eps: float, t: float) -> float:
    x, y = p(theta,eps,t), p(phi,eps,t)
    return float(np.sum(x*np.log(x/y)))


def row_fisher(eps: float, t: float) -> float:
    a = 3*(1-eps/2)
    return 6*t*t*math.exp(-2*a*t)/(-math.expm1(-a*t)) if t else 0.0


def main() -> None:
    checks = 0
    max_expm_error = 0.0
    max_KL_ratio = 0.0
    eps_grid = [0.001,0.01,0.1,0.25,0.5]
    theta_grid = [-0.25,-0.1,0.0,0.1,0.25]
    times = [1e-5,0.01,0.1,0.5,1.0,2.0,5.0]
    for eps in eps_grid:
        for theta in theta_grid:
            L = generator(theta,eps)
            assert np.max(np.abs(L.sum(axis=0))) < 1e-14
            assert np.max(np.abs(L.sum(axis=1))) < 1e-14
            checks += 2
            for t in times:
                pp = p(theta,eps,t)
                err = float(np.max(np.abs(pp-expm(L*t)[0])))
                max_expm_error = max(max_expm_error,err)
                assert err < 3e-14
                assert np.min(pp) >= (1-math.exp(-1.5*t))/3-1e-14
                checks += 2
        for theta in theta_grid:
            for phi in theta_grid:
                if theta == phi:
                    continue
                for t in times:
                    norm2 = float(np.sum((p(theta,eps,t)-p(phi,eps,t))**2))
                    rhs = 2*(theta-phi)**2*t*t*math.exp(-6*(1-eps/2)*t)
                    assert norm2 <= rhs*(1+1e-8)+1e-25
                    checks += 1
                integrated, error = quad(lambda t: math.exp(-eps*t)*kl(theta,phi,eps,t),1e-8,25,epsabs=1e-11,limit=200)
                ratio = integrated/(theta-phi)**2
                max_KL_ratio = max(max_KL_ratio,ratio)
                assert ratio <= 80/243+1e-9
                checks += 1
    fisher = []
    for eps in eps_grid:
        a = 3*(1-eps/2)
        integral, _ = quad(lambda t: math.exp(-eps*t)*row_fisher(eps,t),0,25,epsabs=1e-12,limit=200)
        series = 12/a**3*float(zeta(3,2+eps/a))
        assert abs(integral-series)<1e-11
        checks += 1
        fisher.append({"epsilon":eps,"rate_divided_by_epsilon_squared":integral})
    dissipation = []
    for theta in theta_grid:
        sigma=2*theta*math.log((1+theta)/(1-theta))
        assert 4*theta**2-1e-15<=sigma<=64/15*theta**2+1e-15
        checks += 1
        dissipation.append({"theta":theta,"sigma":sigma})
    m0=math.exp(-4.5)*math.cos(3*math.sqrt(3)/8)
    out={
        "status":"passed",
        "checks":checks,
        "scope":"Finite floating-point diagnostics; all universal claims rely on the separate written proof.",
        "max_matrix_exponential_error":max_expm_error,
        "max_integrated_row_KL_over_parameter_distance_squared":max_KL_ratio,
        "analytic_bound":80/243,
        "rare_detection_fisher_limit":4/9*(float(zeta(3,1))-1),
        "fisher_rates":fisher,
        "entropy_production":dissipation,
        "block_estimator_derivative_lower_bound":m0,
    }
    destination=Path(__file__).resolve().parents[1] / "results" / "three_state_checks.json"
    destination.write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(out,indent=2))


if __name__=="__main__":
    main()
