#!/usr/bin/env python3
"""Fresh independent exact RC checks after environment recovery.

This is a NEW script, not a byte recovery of either historical independent
script. It solves the full n^2 Lyapunov linear system before comparing the
manuscript's covariance formulas, and derives spectra from adjugate transfers.
All heat quantities below are divided by k_B. No random simulation or Lean
proof is claimed. Run from any working directory with --output as desired.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
from datetime import datetime, timezone
from pathlib import Path

import sympy as sp


MANUSCRIPT_SHA256 = "3d94d9e22863ac36c2d960d423a8c8091d50db4e92c7ada22e4530a94de4f5a2"
T0 = sp.Symbol("T0", positive=True)
a = sp.Symbol("a", real=True)
s = sp.Symbol("s")
w = sp.Symbol("omega", real=True)


def text_matrix(matrix: sp.Matrix) -> list[list[str]]:
    return [[str(sp.factor(matrix[i, j])) for j in range(matrix.cols)]
            for i in range(matrix.rows)]


def check_zero(value, label: str) -> None:
    if isinstance(value, sp.MatrixBase):
        assert all(sp.cancel(x) == 0 for x in value), label
    else:
        assert sp.cancel(value) == 0, label


def incidence(n: int, i: int, j: int) -> sp.Matrix:
    vector = sp.zeros(n, 1)
    if i == 0:
        vector[j - 1] = 1
    else:
        vector[i - 1] = 1
        vector[j - 1] = -1
    return vector


def solve_full_lyapunov(G: sp.Matrix, Q: sp.Matrix) -> sp.Matrix:
    """Use all n^2 unknowns, without a guessed or assumed symmetric solution."""
    n = G.rows
    coefficient = sp.kronecker_product(G, sp.eye(n)) + sp.kronecker_product(sp.eye(n), G.T)
    rhs = sp.Matrix([2 * Q[i, j] for i in range(n) for j in range(n)])
    vector = coefficient.inv() * rhs
    solution = sp.Matrix(n, n, lambda i, j: sp.factor(vector[n * i + j]))
    check_zero(G * solution + solution * G - 2 * Q, "full Lyapunov equation")
    check_zero(solution - solution.T, "symmetry derived from full solve")
    assert coefficient.det() != 0, "unique full Lyapunov solution"
    return solution


def circuit_check(name, edges, direction, expected_G, expected_S, expected_P,
                  expected_sigma, expected_interval, expected_control, expected_q,
                  expected_d, finite_entropy):
    n = 3
    m = len(edges)
    e1 = sp.eye(n)[:, 0]
    source_vectors = [incidence(n, i, j) for i, j, g in edges]
    conductances = [sp.Rational(g) for i, j, g in edges]
    source_matrices = [g * b * b.T for g, b in zip(conductances, source_vectors)]
    G = sum(source_matrices, sp.zeros(n))
    check_zero(G - expected_G, name + " conductance matrix")
    generic_T = sp.symbols("T_0:" + str(m), real=True)
    Q = sum((temperature * B for temperature, B in zip(generic_T, source_matrices)), sp.zeros(n))
    S_generic = solve_full_lyapunov(G, Q)
    family = sp.Matrix([T0 + coefficient * a for coefficient in direction])
    S_family = S_generic.subs(dict(zip(generic_T, family))).applyfunc(sp.factor)
    check_zero(S_family - expected_S, name + " independently solved family covariance")
    check_zero(S_family * e1 - T0 * e1, name + " unchanged covariance column")
    observation_map = sp.Matrix.hstack(*[(S_generic * e1).diff(t) for t in generic_T])
    assert observation_map.rank() == n, name + " exact covariance-column rank"
    check_zero(observation_map * direction, name + " invisible direction")

    low = max(-sp.S.One / d for d in direction if d > 0)
    high = min(-sp.S.One / d for d in direction if d < 0)
    assert (low, high) == expected_interval, name + " exact positivity interval"
    principal = [G[:j, :j].det() for j in range(1, n + 1)]
    assert all(v > 0 for v in principal), name + " SPD by Sylvester"
    control = sp.Matrix.hstack(e1, G * e1, G * G * e1).det()
    assert control == expected_control, name + " exact cyclicity determinant"

    A = s * sp.eye(n) + G
    denominator = sp.expand(A.det())
    numerators = [sp.expand((e1.T * A.adjugate() * b)[0]) for b in source_vectors]
    if expected_d is not None:
        check_zero(denominator - expected_d, name + " transfer denominator")
    if expected_q is not None:
        for actual, expected in zip(numerators, expected_q):
            check_zero(actual - expected, name + " transfer numerator")
    source_polynomials = [sp.expand(g * q.subs(s, sp.I * w) * q.subs(s, -sp.I * w))
                          for g, q in zip(conductances, numerators)]
    for polynomial in source_polynomials:
        assert sp.Poly(polynomial, w).degree() <= 2 * n - 2
        assert all(sp.expand(polynomial).coeff(w, k) == 0 for k in range(1, 2 * n, 2))
    spectrum_map = sp.Matrix([[poly.coeff(w, 2 * power) for poly in source_polynomials]
                              for power in range(n)])
    assert spectrum_map.rank() == n, name + " exact spectral rank"
    check_zero(spectrum_map * direction, name + " zero complete spectral increment")
    check_zero(spectrum_map * family - T0 * spectrum_map * sp.ones(m, 1), name + " common full spectrum")
    # Equality of the two finite data kernels is independently checked as a row-space identity.
    assert sp.Matrix.vstack(spectrum_map, observation_map).rank() == n, name + " spectrum/covariance kernel agreement"

    # Derive channel heat from traces of its own source damping matrix.
    P = sp.Matrix([sp.factor(t * sp.trace(B) - sp.trace(B * S_family))
                   for t, B in zip(family, source_matrices)])
    check_zero(P - expected_P, name + " physical channel heats")
    check_zero(sum(P), name + " heat conservation")
    sigma = sp.factor(-sum(p / t for p, t in zip(P, family)))
    check_zero(sigma - expected_sigma, name + " reservoir entropy")
    finite_sigma = sp.factor(sigma.subs({T0: 300, a: 60}))
    assert finite_sigma == finite_entropy, name + " finite-temperature entropy"
    assert sp.limit(sigma, a, high * T0, dir="-") == sp.oo, name + " endpoint entropy divergence"

    return {
        "status": "pass",
        "edges_in_order": [[i, j, str(g)] for i, j, g in edges],
        "G": text_matrix(G),
        "principal_minors": [str(v) for v in principal],
        "controllability_determinant": str(control),
        "full_n_squared_lyapunov_solution": text_matrix(S_generic),
        "family_covariance": text_matrix(S_family),
        "temperature_direction": [str(x) for x in direction],
        "positivity_interval_for_a_over_T0": [str(low), str(high)],
        "observation_map": text_matrix(observation_map),
        "spectrum_coefficient_map_rows_omega_0_2_4": text_matrix(spectrum_map),
        "exact_kernel_basis": [[str(v) for v in vector] for vector in spectrum_map.nullspace()],
        "kernel_dimension": m - n,
        "transfer_denominator": str(denominator),
        "transfer_numerators": [str(q) for q in numerators],
        "equilibrium_spectral_numerator_over_T0": str(sp.expand(sum(source_polynomials))),
        "ground_dc_transfer_row": text_matrix(e1.T * G.inv()),
        "heat_over_kB": [str(x) for x in P],
        "entropy_over_kB": str(sigma),
        "finite_temperature_example": {
            "T0": 300, "a": 60,
            "bath_temperatures": [str(t.subs({T0: 300, a: 60})) for t in family],
            "heat_over_kB": [str(p.subs({T0: 300, a: 60})) for p in P],
            "entropy_over_kB": str(finite_sigma),
        },
    }


def two_node_obstruction():
    g1, g2, gc, C1, C2 = sp.symbols("g1 g2 gc C1 C2", positive=True)
    theta1, theta2, thetac = sp.symbols("theta1 theta2 thetac", real=True)
    G = sp.Matrix([[g1 + gc, -gc], [-gc, g2 + gc]])
    A = s * sp.diag(C1, C2) + G
    vectors = [sp.Matrix([1, 0]), sp.Matrix([0, 1]), sp.Matrix([1, -1])]
    numerators = [sp.expand((sp.Matrix([[1, 0]]) * A.adjugate() * b)[0]) for b in vectors]
    signed_numerator = sp.expand(sum(g * theta * q.subs(s, sp.I * w) * q.subs(s, -sp.I * w)
                                      for g, theta, q in zip([g1, g2, gc], [theta1, theta2, thetac], numerators)))
    expected = (g1 * theta1 * ((g2 + gc) ** 2 + w ** 2 * C2 ** 2)
                + g2 * theta2 * gc ** 2 + gc * thetac * (g2 ** 2 + w ** 2 * C2 ** 2))
    check_zero(signed_numerator - expected, "two-node arbitrary-parameter numerator")
    fixed_bath = sp.expand(signed_numerator.subs(theta1, 0))
    coefficient_map = sp.Matrix([[fixed_bath.coeff(w, k).diff(theta)
                                  for theta in [theta2, thetac]] for k in [0, 2]])
    determinant = sp.factor(coefficient_map.det())
    assert determinant == g2 * gc ** 3 * C2 ** 2
    assert determinant.is_positive is True
    assert coefficient_map.nullspace() == [], "two-node fixed-bath nullspace is trivial"
    return {
        "status": "pass",
        "hypotheses": "g1,g2,gc,C1,C2 strictly positive; observed ground increment theta1=0",
        "transfer_numerators": [str(q) for q in numerators],
        "full_signed_spectral_numerator": str(sp.factor(signed_numerator)),
        "coefficient_map_columns_theta2_thetac": text_matrix(coefficient_map),
        "positive_determinant": str(determinant),
        "conclusion": "theta2=thetac=0 whenever the complete signed spectrum is zero",
    }


def main():
    case_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=case_root / "results" / "independent_exact_v2.json")
    parser.add_argument("--manuscript", type=Path, default=case_root / "manuscript" / "manuscript.en.md")
    args = parser.parse_args()
    manuscript_bytes = args.manuscript.read_bytes()
    manuscript_hash = hashlib.sha256(manuscript_bytes).hexdigest()
    assert manuscript_hash == MANUSCRIPT_SHA256, "wrong manuscript version"

    v = sp.Matrix([0, 1, -1])
    four = circuit_check(
        "3C4R", [(0, 1, 1), (1, 2, 1), (1, 3, 2), (2, 3, 1)],
        sp.Matrix([0, -sp.Rational(1, 2), sp.Rational(1, 4), sp.Rational(7, 2)]),
        sp.Matrix([[4, -1, -2], [-1, 2, -1], [-2, -1, 3]]),
        T0 * sp.eye(3) + a * v * v.T, sp.Matrix([0, -2 * a, -a, 3 * a]),
        6 * a ** 2 * (a + 30 * T0) / ((2 * T0 - a) * (a + 4 * T0) * (7 * a + 2 * T0)),
        (-sp.Rational(2, 7), sp.Integer(2)), sp.Integer(5),
        [s ** 2 + 5 * s + 5, s * (s + 4), s * (s + 3), -s],
        s ** 3 + 9 * s ** 2 + 20 * s + 5, sp.Rational(302, 1071),
    )
    assert four["ground_dc_transfer_row"] == [["1", "1", "1"]]
    assert four["spectrum_coefficient_map_rows_omega_0_2_4"][0] == ["25", "0", "0", "0"]
    five = circuit_check(
        "3C5R", [(0, 1, 1), (0, 2, 1), (0, 3, 1), (1, 2, 1), (1, 3, 2)],
        sp.Matrix([0, sp.Rational(3, 2), -1, sp.Rational(1, 2), -sp.Rational(1, 4)]),
        sp.Matrix([[4, -1, -2], [-1, 2, 0], [-2, 0, 3]]),
        sp.diag(T0, T0 + a, T0 - a / 2), sp.Matrix([0, a / 2, -a / 2, 0, 0]),
        5 * a ** 2 / (4 * (T0 - a) * (T0 + 3 * a / 2)),
        (-sp.Rational(2, 3), sp.Integer(1)), sp.Integer(2), None, None, sp.Rational(5, 104),
    )
    output = {
        "kind": "fresh_independent_exact_reproduction_v2",
        "status": "pass",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "reviewer": "physics_scout",
        "provenance": "Independent exact computation.",
        "manuscript_sha256": manuscript_hash,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "python": platform.python_version(),
        "sympy": sp.__version__,
        "independent_method": "Full n^2 Kronecker Lyapunov solve, adjugate transfer coefficient maps, labelled damping-trace heat, and arbitrary-parameter 2x2 obstruction.",
        "three_capacitors_four_resistors": four,
        "three_capacitors_five_resistors": five,
        "two_node_fixed_ground_obstruction": two_node_obstruction(),
        "scope_limits": [
            "Finite exact examples and the symbolic two-node obstruction only; no proof of universal tree induction or reservoir stochastic-power bridge.",
            "No claim that historical script or JSON bytes were restored.",
            "No new 3200-sample numerical rerun and no Lean compilation.",
            "The resource minimum also needs the manuscript's separate graph-counting and universal tree arguments.",
        ],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": output["status"], "output": str(args.output.resolve()),
                      "script_sha256": output["script_sha256"],
                      "manuscript_sha256": manuscript_hash}, ensure_ascii=False))


if __name__ == "__main__":
    main()
