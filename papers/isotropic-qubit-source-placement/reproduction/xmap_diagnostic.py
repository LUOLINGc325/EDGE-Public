#!/usr/bin/env python3
"""Seeded floating-point diagnostics for the X-map theorem (not a proof).

Uses general non-TP CP maps, both P/H orderings, complex phases, singular
boundaries and threshold points.  Checks map outputs independently of the
scalar formula.  NumPy and SciPy are required; CVXPY is not required.
"""

import json

import numpy as np
from scipy.optimize import minimize_scalar


def apply_l(block, parameters):
    p, h, r, t, k, ell = parameters
    return np.array(
        [[p * block[0, 0] + r * block[1, 1], k * block[0, 1] + ell * block[1, 0]],
         [k * block[1, 0] + ell * block[0, 1], h * block[0, 0] + t * block[1, 1]]],
        dtype=complex,
    )


def output(q, parameters, ket):
    rho = np.outer(ket, ket.conj())
    one_sided = np.zeros((4, 4), dtype=complex)
    for i in range(2):
        for j in range(2):
            one_sided[2 * i:2 * i + 2, 2 * j:2 * j + 2] = apply_l(
                rho[2 * i:2 * i + 2, 2 * j:2 * j + 2], parameters
            )
    return q * one_sided + (1 - q) / 2 * np.kron(
        np.eye(2), one_sided[:2, :2] + one_sided[2:, 2:]
    )


def partial_transpose(matrix):
    return matrix.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)


def negativity(matrix):
    eigenvalues = np.linalg.eigvalsh(partial_transpose(matrix))
    return float(-np.minimum(eigenvalues, 0).sum())


def vector(c, w=0.0, theta=0.0):
    return np.array([np.sqrt(max(0.0, 1-c-w)), 0,
                     np.sqrt(max(0.0, w)) * np.exp(1j * theta), np.sqrt(c)])


def mu(ket):
    coefficient = ket.reshape(2, 2)
    return float(np.linalg.eigvalsh(coefficient @ coefficient.conj().T)[-1])


def canonical(parameters):
    p, h, r, t, k, ell = parameters
    if p * t < h * r:
        return np.array([h, p, t, r, ell, k], dtype=float)
    return np.asarray(parameters, dtype=float)


def scalar_n(q, parameters, c):
    p, h, r, t, k, _ = parameters
    a, b = (1 + q) / 2, (1 - q) / 2
    d0 = a * h * (1 - c) + b * t * c
    d1 = b * p * (1 - c) + a * r * c
    return max(0.0, (np.sqrt((d0-d1)**2 + 4*q*q*k*k*c*(1-c)) - d0-d1) / 2)


def maximize_scalar(function):
    # A coarse partition plus bounded refinement avoids assuming a single peak.
    grid = np.linspace(0, 1, 25)
    values = [function(c) for c in grid]
    best = max(values)
    for i in range(1, len(grid) - 1):
        if values[i] >= values[i-1] and values[i] >= values[i+1] and values[i] > 0:
            opt = minimize_scalar(lambda c: -function(c),
                                  bounds=(grid[i-1], grid[i+1]), method="bounded",
                                  options={"xatol": 1e-13})
            best = max(best, -float(opt.fun))
    return best


def run(seed=20261129, random_maps=1500, channel_samples=150):
    rng = np.random.default_rng(seed)
    tolerance = 2e-9
    maps = []
    for _ in range(random_maps):
        p, h, r, t = np.exp(rng.uniform(-2, 1, size=4))
        k = rng.uniform() * np.sqrt(p * t)
        ell = rng.uniform() * np.sqrt(h * r)
        maps.append(np.array([p, h, r, t, k, ell]))
    # Identity, bit flip, complete dephasing, zero map, both zero-product
    # orientations, and single-zero entries in the nontrivial branch.
    maps.extend(np.array(p, dtype=float) for p in [
        [1, 0, 0, 1, 1, 0], [0, 1, 1, 0, 0, 1],
        [1, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 0],
        [1, 1, 0, 0, 0, 0], [0, 0, 1, 1, 0, 0],
        [1, 0, .4, .6, np.sqrt(.6), 0],
        [.6, .4, 0, 1, np.sqrt(.6), 0],
        [1, 1, 1, 1, 1, 1],
    ])

    checks = 0
    largest_alignment_excess = 0.0
    largest_weighted_excess = 0.0
    largest_scalar_error = 0.0
    largest_ea_negativity = 0.0
    orderings = [0, 0]
    for parameters in maps:
        p, h, r, t, k, ell = parameters
        orderings[int(p * t < h * r)] += 1
        oriented = canonical(parameters)
        cp, ch, cr, ct, ck, ce = oriented
        pp, hh = np.sqrt(cp * ct), np.sqrt(ch * cr)
        qs = [0.0, 1.0, rng.uniform()]
        if ck > hh:
            critical = (pp + hh) / (2 * ck + pp - hh)
            qs.extend([critical, max(0, critical - 1e-7), min(1, critical + 1e-7)])
        for q in qs:
            for c in [0.0, 1.0, .5, rng.uniform()]:
                w = (1-c) * rng.uniform()
                theta = rng.uniform(-np.pi, np.pi)
                general = vector(c, w, theta)
                aligned = vector(c)
                ng = negativity(output(q, parameters, general))
                na = negativity(output(q, parameters, aligned))
                excess = ng - na
                weighted = ng / (2 * mu(general)) - na / (2 * mu(aligned))
                scale = max(1.0, float(sum(parameters[:4])))
                assert excess <= tolerance * scale, (q, parameters, c, w, theta, excess)
                assert weighted <= tolerance * scale
                scalar_error = abs(scalar_n(q, oriented, c) - na)
                assert scalar_error <= tolerance * scale
                if q * ck <= (1-q)/2 * pp + (1+q)/2 * hh + 1e-13:
                    largest_ea_negativity = max(largest_ea_negativity, ng)
                    assert ng <= tolerance * scale
                largest_alignment_excess = max(largest_alignment_excess, excess)
                largest_weighted_excess = max(largest_weighted_excess, weighted)
                largest_scalar_error = max(largest_scalar_error, scalar_error)
                checks += 1

    largest_channel_twirl_error = 0.0
    largest_random_source_excess = 0.0
    for _ in range(channel_samples):
        p, t = rng.uniform(size=2)
        h, r = 1-p, 1-t
        parameters = canonical([p, h, r, t,
                                rng.uniform() * np.sqrt(p*t),
                                rng.uniform() * np.sqrt(h*r)])
        q = rng.uniform()
        p, h, r, t, k, ell = parameters
        twirled = parameters.copy()
        twirled[-1] = 0
        adjoint = np.array([p, r, h, t, k, ell])
        adjoint_twirled = adjoint.copy()
        adjoint_twirled[-1] = 0

        # Numerical maxima from actual 4x4 outputs, independent of scalar_n.
        actual_n = maximize_scalar(lambda c: negativity(output(q, parameters, vector(c))))
        twirl_n = maximize_scalar(lambda c: negativity(output(q, twirled, vector(c))))
        actual_delta = maximize_scalar(lambda c: negativity(output(q, adjoint, vector(c))) / (2*max(c, 1-c)))
        twirl_delta = maximize_scalar(lambda c: negativity(output(q, adjoint_twirled, vector(c))) / (2*max(c, 1-c)))
        error = max(abs(actual_n-twirl_n), abs(actual_delta-twirl_delta))
        largest_channel_twirl_error = max(largest_channel_twirl_error, error)
        assert error < tolerance
        for _ in range(10):
            ket = rng.normal(size=4) + 1j*rng.normal(size=4)
            ket /= np.linalg.norm(ket)
            n_value = negativity(output(q, parameters, ket))
            delta_value = negativity(output(q, adjoint, ket))/(2*mu(ket))
            excess = max(n_value-actual_n, delta_value-actual_delta)
            largest_random_source_excess = max(largest_random_source_excess, excess)
            assert excess < tolerance

    result = {
        "status": "PASS",
        "seed": seed,
        "general_cp_maps": len(maps),
        "P_ge_H_maps": orderings[0],
        "P_lt_H_maps": orderings[1],
        "pointwise_parameter_checks": checks,
        "cptp_channels": channel_samples,
        "arbitrary_complex_source_checks": channel_samples * 10,
        "largest_alignment_excess": largest_alignment_excess,
        "largest_witness_weighted_excess": largest_weighted_excess,
        "largest_scalar_formula_error": largest_scalar_error,
        "largest_predicted_EA_negativity": largest_ea_negativity,
        "largest_optimized_twirl_difference": largest_channel_twirl_error,
        "largest_random_source_excess_over_scalar_optimum": largest_random_source_excess,
        "tolerance": tolerance,
        "meaning": "Floating-point diagnostics only; not an independent proof audit.",
    }
    print(json.dumps(result, indent=2), flush=True)
    return result


if __name__ == "__main__":
    from pathlib import Path
    result = run()
    print(json.dumps(result, indent=2))
