#!/usr/bin/env python3
"""Exact finite checks of the new covariance-intersection constructions.

These are algebraic/model checks, not proofs of the all-dimensional theorems.
Run from any directory; output is deterministic JSON in ../results/exact.json.
"""
from __future__ import annotations

from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

import sympy as sp


def rat(x: F) -> str:
    return f"{x.numerator}/{x.denominator}"


def decoy_cases() -> list[dict]:
    records = []
    for n in (2, 3, 4, 5, 10, 20, 50, 100):
        for scale in (10, 100, 1000):
            eps = F(1, scale * n * n)
            a = 1 + (n - 1) * eps
            c = F(n, 1) / a - F(1, scale)
            assert 1 < c < F(n, 1) / a
            slope = n * c - c * c * a
            assert slope > 0
            # Every specialist and the decoy dominate I; orthogonal gains
            # select the exact unit diagonal variance once per state coordinate.
            marginals = [[F(1) if i == j else 1 / eps for j in range(n)]
                         for i in range(n)] + [[c] * n]
            assert all(v > 0 for p in marginals for v in p)
            assert [min(p[j] for p in marginals) for j in range(n)] == [1] * n
            minimax = sum(min(p[j] for p in marginals) for j in range(n))
            actual_decoy = n * c
            assert minimax == n and actual_decoy / minimax == c
            records.append({"n": n, "sources": n + 1, "epsilon": rat(eps),
                            "c": rat(c), "strict_trace_vertex_derivative": rat(slope),
                            "minimax_risk": rat(minimax),
                            "ci_actual_risk": rat(actual_decoy), "risk_ratio": rat(c)})
    n, eps, c = 10, F(1, 100), F(9)
    assert n * c - c * c * (1 + (n - 1) * eps) == F(171, 100)
    records.append({"named_example": "ten_states_eleven_sources", "n": n,
                    "sources": n + 1, "epsilon": rat(eps), "c": rat(c),
                    "strict_trace_vertex_derivative": "171/100",
                    "minimax_risk": "10/1", "ci_actual_risk": "90/1",
                    "risk_ratio": "9/1"})
    return records


def symbolic_family() -> dict:
    x, q = sp.symbols("x q", real=True)
    d = q**2 + (1 - q**2) * x
    numerator = q + (1 - q) * x
    f = (numerator / d)**2
    positive_form = (2*q**2*(1-q)**2
                     + 4*q*(1-q)*(1-q**2)*numerator) / d**4
    assert sp.cancel(sp.diff(f, x, 2) - positive_form) == 0
    t, m = sp.symbols("t m", positive=True)
    amplitude = t * (t + m - 1) / (t*t + m - 1)
    derivative = (m-1)*(-t*t+2*t+m-1)/(t*t+m-1)**2
    assert sp.cancel(sp.diff(amplitude, t)-derivative) == 0
    assert sp.simplify(amplitude.subs(t, 1+sp.sqrt(m))-(1+sp.sqrt(m))/2) == 0
    evaluated = []
    for integer_m in range(2, 13):
        tt = 1 + sp.sqrt(integer_m)
        qq = 1 / tt
        value = sp.simplify(f.subs({q: qq, x: sp.Rational(1, integer_m)}))
        desired = (1 + sp.sqrt(integer_m))**2 / 4
        assert sp.simplify(value - desired) == 0
        evaluated.append({"n_and_m": integer_m, "t": str(tt),
                          "optimal_ci_family_risk_ratio": str(sp.simplify(desired))})
    return {"strict_convexity_identity": "PASS",
            "strict_convexity_domain": "0<q<1, 0<=x<=1; each displayed term is positive",
            "contrast_derivative_identity": "PASS", "maximizing_t_identity": "PASS",
            "finite_parameter_instances": evaluated,
            "not_claimed": "This script does not prove a universal sharp ratio for all observation models."}


def five_cycle() -> dict:
    a = sp.zeros(5)
    for i in range(5):
        a[i, (i+1) % 5] = a[(i+1) % 5, i] = 1
    r = sp.eye(5) + sp.Rational(3, 5) * a
    principal_minors = [sp.factor(r[:j, :j].det()) for j in range(1, 6)]
    assert all(v > 0 for v in principal_minors)
    ones = sp.ones(5, 1)
    assert r * ones == sp.Rational(11, 5) * ones
    reported = sp.Rational(2, 5)
    actual = (ones.T * r * ones)[0] / 25
    assert actual == sp.Rational(11, 25) and actual > reported
    assert all(r[i, j] == 0 for i in range(5) for j in range(5)
               if i != j and a[i, j] == 0)
    # A separate clique-factor covariance for C5 has support value ten,
    # showing why its safe clique relaxation cannot be used as the full set.
    edge_covariance = sp.zeros(5)
    for i in range(5):
        b = sp.zeros(5, 1); b[i] = b[(i+1) % 5] = 1
        edge_covariance += b*b.T/2
    assert list(edge_covariance.diagonal()) == [1]*5
    assert (ones.T*edge_covariance*ones)[0] == 10
    return {"positive_definite_principal_minors": list(map(str, principal_minors)),
            "row_sum_eigenvalue": "11/5", "clique_feasible_weights": "1/2 each",
            "reported_variance": str(reported), "actual_variance": str(actual),
            "violation": str(actual-reported), "clique_factor_support_at_ones": "10"}


def perfect_overlap() -> dict:
    # Rational squared Gram factors for a nonchordal perfect graph C4.
    # For a=ones, all four edges at mixture mass 1/4 yield z_i=1/2.
    # R=I+Adj(C4)/2 is a clique-factor covariance; support=8.
    a = sp.zeros(4)
    for i in range(4): a[i, (i+1) % 4] = a[(i+1) % 4, i] = 1
    r = sp.eye(4) + a/2
    ones = sp.ones(4, 1)
    assert (ones.T*r*ones)[0] == 8
    assert all(v >= 0 for v in r.eigenvals())
    assert r*ones == 2*ones
    # Explicit overlapping triangles: two factors share vertex 2.
    b1 = sp.Matrix([1, 1, sp.Rational(3, 5), 0, 0])
    b2 = sp.Matrix([0, 0, sp.Rational(4, 5), 1, 1])
    rr = b1*b1.T + b2*b2.T
    assert list(rr.diagonal()) == [1]*5
    assert all(rr[i, j] == 0 for i in (0, 1) for j in (3, 4))
    assert rr == rr.T
    return {"nonchordal_perfect_C4_support": "8", "C4_eigenvalues":
            {str(k): v for k, v in r.eigenvals().items()},
            "overlapping_clique_factor_diagonal": [str(v) for v in rr.diagonal()],
            "overlapping_clique_graph": "two triangles sharing one vertex",
            "scope": "finite exact constructions, not a proof of the all-perfect-graphs theorem"}


def main() -> None:
    here = Path(__file__).resolve()
    result = {"kind": "exact_finite_scientific_checks", "status": "PASS",
              "script_sha256": hashlib.sha256(here.read_bytes()).hexdigest(),
              "sympy_version": sp.__version__,
              "decoy_models": decoy_cases(), "symmetric_ci_family": symbolic_family(),
              "imperfect_graph_boundary": five_cycle(),
              "perfect_graph_overlap": perfect_overlap(),
              "universal_proof_by_enumeration": False,
              "lean_compiled": False}
    output = here.parent.parent/'results'/'exact.json'
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True)+'\n')
    print(json.dumps({"status": result['status'], "decoy_models":len(result['decoy_models']),
                      "family_instances":len(result['symmetric_ci_family']['finite_parameter_instances']),
                      "output":str(output)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
