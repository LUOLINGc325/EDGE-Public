#!/usr/bin/env python3
"""Exact rational certificates for finite-volume continuation, 2026-11-29.

No simulation or floating point is used in decisive assertions. SymPy is needed
only for small exact linear systems; survival comparisons use Fraction-only
uniformization with an explicit geometric tail bound.
"""
from fractions import Fraction as F
import json
from pathlib import Path
import sys
import sympy as sp


def generator(birth, death):
    size = len(birth)
    mat = sp.zeros(size)
    for i in range(size):
        mat[i, i] = -(birth[i] + death[i])
        if i + 1 < size:
            mat[i, i + 1] = birth[i]
        if i > 0:
            mat[i, i - 1] = death[i]
    return mat


def laplacian(vec):
    ext = [sp.Integer(0), *list(vec), sp.Integer(0)]
    return [ext[i + 2] - 2 * ext[i + 1] + ext[i]
            for i in range(len(vec))]


def uniformization_difference(birth0, death0, birth1, death1, time, cutoff):
    """D_N and R_N with e^(Lambda*t)(S1-S0) in [D_N-R_N,D_N+R_N]."""
    size = len(birth0)
    rate = max(max(x + y for x, y in zip(birth0, death0)),
               max(x + y for x, y in zip(birth1, death1)))
    x = F(rate) * time
    assert x < cutoff + 2

    def transition(birth, death):
        p = [[F(0) for _ in range(size)] for _ in range(size)]
        for i in range(size):
            p[i][i] = 1 - F(birth[i] + death[i], rate)
            if i > 0:
                p[i][i - 1] = F(death[i], rate)
            if i + 1 < size:
                p[i][i + 1] = F(birth[i], rate)
            assert all(v >= 0 for v in p[i]) and sum(p[i]) <= 1
        return p

    def mv(p, v):
        return [sum(p[i][j] * v[j] for j in range(size))
                for i in range(size)]

    p0 = transition(birth0, death0)
    p1 = transition(birth1, death1)
    v0 = [F(1)] * size
    v1 = [F(1)] * size
    sums = [F(0)] * size
    coefficient = F(1)
    for k in range(1, cutoff + 1):
        v0, v1 = mv(p0, v0), mv(p1, v1)
        coefficient *= x / k
        sums = [sums[i] + coefficient * (v1[i] - v0[i])
                for i in range(size)]
    first_omitted = coefficient * x / (cutoff + 1)
    tail_bound = first_omitted / (1 - x / (cutoff + 2))
    return sums, tail_bound, rate


def exact_general_chain_counterexample():
    birth0, death0 = [24, 20, 1, 3], [21, 28, 10, 12]
    birth1, death1 = [24, 21, 1, 3], [21, 29, 10, 12]
    l0, l1 = generator(birth0, death0), generator(birth1, death1)
    mu = [a - b for a, b in zip(birth0, death0)]
    assert all(mu[i] >= mu[i + 1] for i in range(3))
    assert mu[0] > 0 and all(v < 0 for v in mu[1:])
    one = sp.ones(4, 1)
    mean0, mean1 = -l0.inv() * one, -l1.inv() * one
    assert all(a > b for a, b in zip(mean0, mean1))
    assert all(x < 0 for x in laplacian(mean0))
    assert all(x < 0 for x in laplacian(mean1))
    comparisons = []
    for t, cutoff, sign in [(F(1, 10), 50, -1), (F(2), 200, 1)]:
        sums, tail, rate = uniformization_difference(
            birth0, death0, birth1, death1, t, cutoff)
        assert all(sign * val > tail for val in sums)
        margin = min(sign * val / tail for val in sums)
        comparisons.append({
            "time": str(t), "cutoff": cutoff,
            "uniformization_rate": rate,
            "sign_survival_added_minus_base_all_states": sign,
            "exact_tail_margin_exceeds": int(margin),
            "proof": "Each truncated signed sum exceeds the exact geometric tail bound."
        })
    return {
        "states": "0,1,2,3,4,5; 0 and 5 absorbing",
        "birth_base": birth0, "death_base": death0,
        "birth_added": birth1, "death_added": death1,
        "shared_drift": mu,
        "mean_base": [str(v) for v in mean0],
        "mean_added": [str(v) for v in mean1],
        "characteristic_minus_generator_base": str((-l0).charpoly().as_expr()),
        "characteristic_minus_generator_added": str((-l1).charpoly().as_expr()),
        "survival_comparisons": comparisons,
        "scope": "General birth-death class, not asserted to be a feasible chemical pair."
    }


def falling(n, k, volume):
    value = sp.Integer(1)
    for j in range(k):
        value *= sp.Rational(n - j, volume)
    return value


def chemical_rates(f, c, volume, n):
    alpha = [f[i] + (c[i - 1] if i else 0) for i in range(len(c))]
    birth = volume * sum(alpha[i] * falling(n, i, volume)
                         for i in range(len(c)))
    death = volume * sum(c[i] * falling(n, i + 1, volume)
                         for i in range(len(c)))
    return birth, death


def capacity_certificate(birth, death, center):
    """Interior center is zero-based; endpoint indices are -1 and len(rates)."""
    size = len(birth)
    weights = [sp.Integer(1)] * size
    for i in range(center + 1, size):
        weights[i] = weights[i - 1] * birth[i - 1] / death[i]
    for i in range(center - 1, -1, -1):
        weights[i] = weights[i + 1] * death[i + 1] / birth[i]
    resistance_left = 1 / (weights[0] * death[0])
    for i in range(center):
        resistance_left += 1 / (weights[i] * birth[i])
    resistance_right = sum(1 / (weights[i] * birth[i])
                           for i in range(center, size))
    kappa = sp.factor(1 / resistance_left + 1 / resistance_right)
    lmat = generator(birth, death)
    v = sp.zeros(size, 1)
    v[center] = 1
    if center:
        sub = lmat[:center, :center]
        rhs = sp.zeros(center, 1)
        rhs[-1] = -birth[center - 1]
        v[:center, 0] = sub.inv() * rhs
    if center + 1 < size:
        sub = lmat[center + 1:, center + 1:]
        rhs = sp.zeros(size - center - 1, 1)
        rhs[0] = -death[center + 1]
        v[center + 1:, 0] = sub.inv() * rhs
    assert all(0 < x <= 1 for x in v)
    residual = lmat * v
    assert residual[center] == -kappa
    assert all(residual[i] == 0 for i in range(size) if i != center)
    assert all(x >= 0 for x in (lmat * v + kappa * v))
    return {"kappa": str(kappa), "return_probability": [str(x) for x in v]}


def exact_chemical_application():
    f = [6, -11, 6, -1]
    c0, c1 = [11, 0, 1], [12, 1, 1]
    a, b = sp.Rational(1, 2), sp.Integer(7)
    for c in [c0, c1]:
        alpha = [f[i] + (c[i - 1] if i else 0) for i in range(3)]
        assert all(a * c[i] <= alpha[i] <= b * c[i] for i in range(3))
    volume, left, right, center = 16, 12, 20, 15
    rates0 = [chemical_rates(f, c0, volume, n) for n in range(left + 1, right)]
    rates1 = [chemical_rates(f, c1, volume, n) for n in range(left + 1, right)]
    birth0, death0 = map(list, zip(*rates0))
    birth1, death1 = map(list, zip(*rates1))
    mu = [x - y for x, y in rates0]
    assert mu == [x - y for x, y in rates1]
    assert all(mu[i] > mu[i + 1] for i in range(len(mu) - 1))
    assert all(birth1[i] - birth0[i] == death1[i] - death0[i] > 0
               for i in range(len(mu)))
    kappa_drift, approximation_constant = sp.Rational(11, 16), sp.Rational(15, 4)
    assert volume > approximation_constant / kappa_drift
    l0, l1 = generator(birth0, death0), generator(birth1, death1)
    one = sp.ones(len(mu), 1)
    comparisons = []
    for discount in [0, 1, 10]:
        u0 = (discount * sp.eye(len(mu)) - l0).inv() * one
        u1 = (discount * sp.eye(len(mu)) - l1).inv() * one
        assert all(x < 0 for x in laplacian(u0))
        assert all(x < 0 for x in laplacian(u1))
        assert all(x > y for x, y in zip(u0, u1))
        comparisons.append({
            "discount": discount,
            "least_residence_at_center": str(u0[center - left - 1]),
            "greatest_residence_at_center": str(u1[center - left - 1]),
            "strict_concavity_and_order_all_states": True
        })
    return {
        "drift_coefficients_ascending": f,
        "reservoirs": [str(a), str(b)],
        "least_coefficients": c0, "greatest_coefficients": c1,
        "volume": volume, "absorbing_endpoints": [left, right],
        "starting_state": center, "shared_drift_interior": [str(x) for x in mu],
        "readout_window": ["3/4", "5/4"],
        "max_f_prime_on_window": "-11/16",
        "approximation_constant": "15/4",
        "sufficient_volume_threshold_strict": "60/11",
        "discounted_residence_checks": comparisons,
        "capacity_least": capacity_certificate(birth0, death0, center - left - 1),
        "capacity_greatest": capacity_certificate(birth1, death1, center - left - 1)
    }


def main():
    result = {
        "arithmetic": "exact rational; no floating-point assertions",
        "python_version": sys.version,
        "sympy_version": sp.__version__,
        "general_chain_counterexample": exact_general_chain_counterexample(),
        "chemical_application": exact_chemical_application()
    }
    destination = Path(__file__).resolve().parents[1] / "results" / "finite_results.json"
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": "all_exact_assertions_passed", "output": str(destination),
                      "survival_certificates": result["general_chain_counterexample"]["survival_comparisons"]}, indent=2))


if __name__ == "__main__":
    main()
