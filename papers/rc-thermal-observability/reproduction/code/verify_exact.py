#!/usr/bin/env python3
"""Exact checks for the explicit RC examples; not a substitute for the proofs.

Run from any directory: python3 code/verify_exact.py --output results/exact.json
Dimensionless units: k_B = 1 and the displayed conductance/capacitance units = 1.
"""
import argparse
import json
import platform
from pathlib import Path

import sympy as sp


def incidence(n, i, j):
    b = sp.zeros(n, 1)
    if i:
        b[i - 1] += 1
    if j:
        b[j - 1] -= 1
    return b


def zero_matrix(A):
    return all(sp.simplify(x) == 0 for x in A)


def example(name, edges, temperatures, S, expected_heat, expected_det, T, a):
    n = S.rows
    bs = [incidence(n, i, j) for i, j, g in edges]
    G = sum((g * b * b.T for (_, _, g), b in zip(edges, bs)), sp.zeros(n))
    Q = sum((g * t * b * b.T for (_, _, g), t, b in zip(edges, temperatures, bs)), sp.zeros(n))
    c = sp.eye(n)[:, 0]
    heat = [sp.simplify(g * (t * (b.T * b)[0] - (b.T * S * b)[0]))
            for (_, _, g), t, b in zip(edges, temperatures, bs)]
    controllability = sp.Matrix.hstack(*(G ** k * c for k in range(n)))
    s = sp.symbols("s")
    plus = (G + s * sp.eye(n)).inv()
    minus = (G - s * sp.eye(n)).inv()
    spectral_difference = sp.factor(sum(
        g * (t - T) * (c.T * plus * b)[0] * (c.T * minus * b)[0]
        for (_, _, g), t, b in zip(edges, temperatures, bs)))
    assert zero_matrix(G * S + S * G - 2 * Q)
    assert zero_matrix(S * c - T * c)
    assert heat == expected_heat
    assert sum(heat) == 0
    assert controllability.det() == expected_det
    assert spectral_difference == 0
    minors = [G[:k, :k].det() for k in range(1, n + 1)]
    assert all(x > 0 for x in minors)
    sigma = sp.factor(-sum(p / t for p, t in zip(heat, temperatures)))
    values = {T: 300, a: 60}
    return {
        "name": name, "edges_i_j_g": [[i, j, str(g)] for i, j, g in edges],
        "conductance_matrix": [[str(x) for x in row] for row in G.tolist()],
        "temperature_family": [str(x) for x in temperatures],
        "covariance_divided_by_kB": [[str(x) for x in row] for row in S.tolist()],
        "leading_principal_minors": [str(x) for x in minors],
        "controllability_determinant": str(controllability.det()),
        "lyapunov_residual_zero": True, "observed_covariance_column_unchanged": True,
        "complete_rational_spectral_difference": str(spectral_difference),
        "heat_into_circuit_divided_by_kB": [str(x) for x in heat],
        "entropy_production_divided_by_kB": str(sigma),
        "at_T0_300_a_60": {
            "temperatures": [str(x.subs(values)) for x in temperatures],
            "heat_divided_by_kB": [str(x.subs(values)) for x in heat],
            "entropy_production_divided_by_kB": str(sigma.subs(values)),
        },
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[1] / "results/exact.json")
    args = parser.parse_args()
    T = sp.symbols("T0", positive=True)
    a = sp.symbols("a", real=True)
    r = sp.Rational
    v = sp.Matrix([0, 1, -1])
    first = example("initial_3_capacitors_5_resistors",
                    [(0, 1, 1), (0, 2, 1), (0, 3, 1), (1, 2, 1), (1, 3, 2)],
                    [T, T + r(3, 2)*a, T-a, T+a/2, T-a/4],
                    sp.diag(T, T+a, T-a/2), [0, a/2, -a/2, 0, 0], 2, T, a)
    second = example("secondary_minimal_3_capacitors_4_resistors",
                     [(0, 1, 1), (1, 2, 1), (1, 3, 2), (2, 3, 1)],
                     [T, T-a/2, T+a/4, T+r(7, 2)*a],
                     T*sp.eye(3)+a*v*v.T, [0, -2*a, -a, 3*a], 5, T, a)
    assert sp.simplify(sp.sympify(first["entropy_production_divided_by_kB"], locals={"T0": T, "a": a})
                       - 5*a*a/(4*(T-a)*(T+r(3, 2)*a))) == 0
    g1, g2, gc, C2, w, theta2, thetac = sp.symbols("g1 g2 gc C2 w theta2 thetac", positive=True)
    # With the observed grounding-bath increment zero, the two-node numerator is
    # g2*theta2*gc^2 + gc*thetac*(g2^2 + C2^2*w^2).
    numerator = g2*theta2*gc**2 + gc*thetac*(g2**2 + C2**2*w**2)
    frequency_coefficient = sp.expand(numerator).coeff(w, 2)
    constant_after_thetac_zero = numerator.subs(thetac, 0)
    assert frequency_coefficient == gc*thetac*C2**2
    assert constant_after_thetac_zero == g2*theta2*gc**2
    # Necessity of the observability hypothesis: a symmetric resistor tree.
    Ghidden = sp.Matrix([[3, -1, -1], [-1, 1, 0], [-1, 0, 1]])
    c = sp.Matrix([1, 0, 0])
    s = sp.symbols("s")
    Z = (s*sp.eye(3)+Ghidden).inv()
    h12 = sp.factor((c.T*Z*incidence(3, 1, 2))[0])
    h13 = sp.factor((c.T*Z*incidence(3, 1, 3))[0])
    assert h12 == h13
    assert sp.Matrix.hstack(c, Ghidden*c, Ghidden**2*c).rank() == 2
    # The sole ground resistor is at port 1 in the minimal example.
    G4 = sp.Matrix([[4, -1, -2], [-1, 2, -1], [-2, -1, 3]])
    assert G4.inv()*c == sp.ones(3, 1)
    # A genuinely branching observable tree: exact rank of temperature-to-column map.
    edges_tree = [(0, 4, 3), (1, 2, 2), (1, 3, 5), (3, 4, 7)]
    bs = [incidence(4, i, j) for i, j, g in edges_tree]
    Gt = sum((g*b*b.T for (_, _, g), b in zip(edges_tree, bs)), sp.zeros(4))
    c4 = sp.eye(4)[:, 0]
    cols = []
    for (_, _, g), b in zip(edges_tree, bs):
        xs = sp.symbols("x:16")
        X = sp.Matrix(4, 4, xs)
        solution = sp.solve(list(Gt*X+X*Gt-2*g*b*b.T), xs)
        cols.append(X.subs(solution)*c4)
    M = sp.Matrix.hstack(*cols)
    assert M.det() != 0
    result = {
        "status": "pass", "method": "exact symbolic rational arithmetic; assertions actually executed",
        "scope": "Finite examples and algebraic boundary checks only; the universal graph theorem is proved in the manuscript.",
        "python_version": platform.python_version(), "sympy_version": sp.__version__,
        "examples": [first, second],
        "two_node_fixed_local_bath": {
            "omega_squared_coefficient": str(frequency_coefficient),
            "constant_after_first_coefficient_zero": str(constant_after_thetac_zero),
            "strictly_positive_hardware_forces_both_increments_zero": True,
        },
        "nonobservable_tree_counterexample": {"rank": 2, "identical_leaf_transfers": str(h12)},
        "minimal_example_dc_column": ["1", "1", "1"],
        "branching_tree_temperature_map_determinant": str(M.det()),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "pass", "output": str(args.output),
                      "example_determinants": [2, 5], "branching_tree_map_determinant": str(M.det())}))


if __name__ == "__main__":
    main()
