"""Finite diagnostics for the count/time lower bound and first-jump channel.

These checks support reproducibility; they are not interval certificates or
proofs for continuous parameter ranges. Run from any directory with NumPy,
SciPy and SymPy installed. Results are written only when --output is given.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np
import mpmath as mp
import scipy
from scipy.linalg import expm
from scipy.stats import binom
import sympy as sp


def family(pi: np.ndarray, theta: float) -> tuple[np.ndarray, float]:
    d = len(pi)
    a = float(pi.min()) / (8 * d)
    flows = np.full((d, d), a)
    np.fill_diagonal(flows, 0)
    flows[0, 1], flows[1, 0] = 3 * a + theta, theta
    flows[1, 2], flows[2, 0] = 4 * a, 4 * a
    flows[2, 1], flows[0, 2] = a, a
    q = flows / pi[:, None]
    np.fill_diagonal(q, -q.sum(axis=1))
    return q, a


def first_probs(q: np.ndarray, i: int, t: float) -> np.ndarray:
    r = -q[i, i]
    indices = [j for j in range(len(q)) if j != i]
    return np.array([math.exp(-r*t)] +
                    [q[i, j] * (-math.expm1(-r*t)) / r for j in indices])


def local_kl(q: np.ndarray, qp: np.ndarray) -> np.ndarray:
    d = len(q)
    rows = []
    with mp.workdps(60):
        for i in range(d):
            pairs = [(mp.mpf(str(q[i,j])), mp.mpf(str(qp[i,j])))
                     for j in range(d) if j != i]
            rows.append(float(sum(x*mp.log(x/y)-x+y for x,y in pairs)))
    return np.array(rows)


def first_and_stopped_kl(q: np.ndarray, qp: np.ndarray,
                         i: int, t: float) -> tuple[float, float]:
    # Scalar high precision avoids cancellation of nearly equal probabilities.
    # Recompute exit rates from the same positive off-diagonal entries so that
    # both categorical distributions have exact unit mass in this calculation.
    with mp.workdps(60):
        rates = [mp.mpf(str(q[i,j])) for j in range(len(q)) if j != i]
        ratesp = [mp.mpf(str(qp[i,j])) for j in range(len(q)) if j != i]
        r, rp, time = sum(rates), sum(ratesp), mp.mpf(str(t))
        p = [mp.exp(-r*time)] + [x*(-mp.expm1(-r*time))/r for x in rates]
        pp = [mp.exp(-rp*time)] + [x*(-mp.expm1(-rp*time))/rp for x in ratesp]
        label = sum(x*mp.log(x/y) for x,y in zip(p,pp))
        rate = sum(x*mp.log(x/y)-x+y for x,y in zip(rates,ratesp))
        stopped = rate*(-mp.expm1(-r*time))/r
        return float(label), float(stopped)


def run() -> dict:
    z, a, theta, delta, tau, rho = sp.symbols(
        'z a theta delta tau rho', positive=True)
    sigma = 3*a*sp.log((3*a+theta)/theta) + 6*a*sp.log(4)
    exact = {
        'entropy_derivative': sp.simplify(
            sp.diff(sigma, theta) + 9*a*a/(theta*(3*a+theta))) == 0,
        'log_bound_derivative': sp.simplify(
            sp.diff(sp.log(1+z)-z/(1+z), z) - z/(1+z)**2) == 0,
        'quadratic_budget_root': sp.simplify(
            tau*((1+sp.sqrt(1+4*rho*tau))/(2*tau))**2
            - ((1+sp.sqrt(1+4*rho*tau))/(2*tau)) - rho) == 0,
    }
    assert all(exact.values())

    cases = 0
    inverse_checks = 0
    maximum_label_to_stopped_ratio = 0.0
    maximum_full_to_integrand_bound_ratio = 0.0
    for pi in (np.array([1/6, 1/3, 1/2]),
               np.array([1/10, 2/10, 3/10, 4/10])):
        d = len(pi)
        base_a = float(pi.min())/(8*d)
        for theta_factor in (1e-5, 1e-3, 0.03, 0.15):
            th = base_a * theta_factor
            for delta_factor in (1e-3, 0.1, 1.0, 10.0):
                de = min(th*delta_factor, base_a/4)
                q, aa = family(pi, th)
                qp, _ = family(pi, th+de)
                assert np.max(np.abs(q.sum(axis=1))) < 1e-13
                assert np.max(np.abs(pi @ q)) < 1e-13
                assert max(-q.diagonal()) < 0.5
                k = local_kl(q, qp)
                hard_rate = de*de/((th+de)*float(pi.min()))
                assert min(k) > -1e-12
                assert max(k) <= hard_rate + 1e-12
                block = np.zeros((d+1, d+1))
                block[:d, :d], block[:d, d] = q, k
                for t in (1e-3, 0.01, 0.1, 0.25, 1, 10, 100, 1000):
                    full_kls = expm(t*block)[:d, d]
                    for i in range(d):
                        p, p2 = first_probs(q, i, t), first_probs(qp, i, t)
                        assert abs(p.sum()-1) < 1e-12
                        assert abs(p2.sum()-1) < 1e-12
                        label_kl, stopped_kl = first_and_stopped_kl(q, qp, i, t)
                        tol = 1e-30 + 1e-12*stopped_kl
                        assert label_kl <= stopped_kl + tol
                        assert full_kls[i] <= t*hard_rate + 2e-10*(1+t*hard_rate)
                        if stopped_kl > 1e-12:
                            maximum_label_to_stopped_ratio = max(
                                maximum_label_to_stopped_ratio, label_kl/stopped_kl)
                        if t*hard_rate > 1e-12:
                            maximum_full_to_integrand_bound_ratio = max(
                                maximum_full_to_integrand_bound_ratio,
                                full_kls[i]/(t*hard_rate))
                        if t <= 0.25:
                            p0 = p[0]
                            f = (-math.log(p0)/(-math.expm1(math.log(p0))))
                            recovered = p[1:]*f/t
                            target = q[i, [j for j in range(d) if j != i]]
                            assert np.max(np.abs(recovered-target)) < 2e-12
                            inverse_checks += 1
                        cases += 1

    binomial_cases = 0
    max_logrisk_ratio = 0.0
    worst = None
    for m in (1, 2, 5, 20, 100, 1000, 10000):
        grid = sorted(set(np.geomspace(1e-8, 0.9, 25).tolist() + [0.1, 0.5, 1.0]))
        ks = np.arange(m+1)
        for p in grid:
            masses = binom.pmf(ks, m, p)
            assert abs(float(masses.sum())-1) < 2e-10
            loss = np.abs(np.log((ks+1)/(m+1)/p))
            risk = float(masses @ loss)
            mu = m*p
            scale = math.log1p(1/math.sqrt(mu)+1/mu)
            ratio = risk/scale
            if ratio > max_logrisk_ratio:
                max_logrisk_ratio = ratio
                worst = {'m': m, 'p': p, 'mu': mu, 'risk': risk, 'scale': scale}
            binomial_cases += 1
    return {
        'status': 'finite_diagnostics_passed',
        'not_a_continuous_parameter_proof': True,
        'exact_symbolic_identities': exact,
        'window_start_parameter_cases': cases,
        'exact_inverse_numeric_checks': inverse_checks,
        'smoothed_binomial_cases': binomial_cases,
        'maximum_label_to_stopped_path_kl_ratio': maximum_label_to_stopped_ratio,
        'maximum_full_path_to_local_uniform_bound_ratio':
            maximum_full_to_integrand_bound_ratio,
        'maximum_binomial_logrisk_to_stated_scale_ratio': max_logrisk_ratio,
        'worst_binomial_grid_case': worst,
        'versions': {'numpy': np.__version__, 'scipy': scipy.__version__,
                     'sympy': sp.__version__, 'mpmath': mp.__version__},
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = run()
    payload = json.dumps(result, indent=2, sort_keys=True) + '\n'
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload)
    print(payload, end='')
