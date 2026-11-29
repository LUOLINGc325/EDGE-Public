"""Exact finite probes for the perfect-graph derivation.

These probes check explicit primal/dual constructions and the C5 boundary;
they are not a substitute for the universal analytic proof in RESULT.md.
Requires Python 3 and SymPy. Output is deterministic and uses exact arithmetic.
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path

import sympy as s


def simp(x):
    return s.simplify(x)


def all_cliques(m, edges):
    out = []
    for mask in range(1, 1 << m):
        c = tuple(i for i in range(m) if mask >> i & 1)
        if all(tuple(sorted(e)) in edges for e in itertools.combinations(c, 2)):
            out.append(c)
    return out


def exact_certificate(name, m, edge_list, clique_factors, lambdas, weights):
    edges = {tuple(sorted(e)) for e in edge_list}
    cliques = all_cliques(m, edges)
    w = s.Matrix(weights)
    assert sum(lambdas) == 1
    assert all(sum(w[i] for i in c) <= 1 for c in cliques)
    assert all(c in cliques for c in clique_factors)
    z = s.Matrix([sum(lambdas[j] for j, c in enumerate(clique_factors) if i in c)
                  for i in range(m)])
    assert all(x > 0 for x in z)
    assert simp((w.T * z)[0]) == 1
    U = s.Matrix(m, len(clique_factors),
                 lambda i, j: s.sqrt(lambdas[j] / z[i]) if i in clique_factors[j] else 0)
    h = s.Matrix([s.sqrt(lam) for lam in lambdas])
    R = (U * U.T).applyfunc(simp)
    a = s.Matrix([w[i] * s.sqrt(z[i]) for i in range(m)])
    assert all(simp(R[i, i] - 1) == 0 for i in range(m))
    assert all(simp(R[i, j]) == 0 for i in range(m) for j in range(i)
               if (j, i) not in edges)
    assert (U * h).applyfunc(simp) == s.Matrix([s.sqrt(x) for x in z])
    assert simp((a.T * R * a)[0]) == 1
    # The support upper bound is sum a_i^2/w_i = 1, certified by all clique sums.
    assert simp(sum(a[i] ** 2 / w[i] for i in range(m))) == 1
    return {"name": name, "vertices": m, "edges": len(edges),
            "cliques_checked": len(cliques), "weights": list(map(str, w)),
            "theta_point": list(map(str, z)), "correlation": [[str(x) for x in R.row(i)] for i in range(m)],
            "factor_columns": U.cols, "directional_squared_value": "1",
            "dual_squared_upper_bound": "1", "psd_certificate": "R = U U^T exactly",
            "verdict": "PASS"}


def boundary_cycle5():
    m = 5
    edges = {tuple(sorted((i, (i+1) % m))) for i in range(m)}
    A = s.zeros(m)
    for i, j in edges:
        A[i, j] = A[j, i] = 1
    R = s.eye(m) + s.Rational(3, 5) * A
    principal_minors = []
    for mask in range(1, 1 << m):
        ids = [i for i in range(m) if mask >> i & 1]
        determinant = R.extract(ids, ids).det()
        assert determinant > 0
        principal_minors.append(str(determinant))
    w = [s.Rational(1, 2)] * m
    cliques = all_cliques(m, edges)
    assert all(sum(w[i] for i in c) <= 1 for c in cliques)
    one = s.ones(m, 1)
    assert R * one == s.Rational(11, 5) * one
    reported = 1 / sum(w)
    actual = (one.T * R * one)[0] / 25
    assert reported == s.Rational(2, 5)
    assert actual == s.Rational(11, 25)
    assert actual > reported
    tstar = (s.sqrt(5)-1)/2
    Rstar = s.eye(m) + tstar*A
    assert simp((one.T*Rstar*one)[0] - 5*s.sqrt(5)) == 0
    clique_R = s.eye(m) + s.Rational(1,2)*A
    assert (one.T*clique_R*one)[0] == 10
    return {"name": "imperfect_C5_clique_only_failure", "vertices": 5,
            "cliques_checked": len(cliques), "strictly_positive_principal_minors": len(principal_minors),
            "smallest_eigenvalue": "(7 - 3*sqrt(5))/10 > 0",
            "largest_eigenvalue": "11/5", "unsafe_uniform_weight": "1/2",
            "reported_scalar_variance": str(reported), "actual_scalar_variance": str(actual),
            "underreporting": str(actual-reported), "exact_full_directional_value": "5*sqrt(5)",
            "exact_clique_factor_value": "10", "verdict": "PASS"}


def main():
    probes = []
    probes.append(exact_certificate(
        "C4_nonchordal_bipartite", 4, [(0,1),(1,2),(2,3),(3,0)],
        [(0,1),(1,2),(2,3),(0,3)], [s.Rational(1,4)]*4,
        [s.Rational(1,3),s.Rational(2,3),s.Rational(1,3),s.Rational(2,3)]))
    probes.append(exact_certificate(
        "overlapping_triangles_chordal", 4, [(0,1),(0,2),(1,2),(1,3),(2,3)],
        [(0,1,2),(1,2,3)], [s.Rational(1,2)]*2, [s.Rational(1,3)]*4))
    probes.append(exact_certificate(
        "C6_nonchordal_bipartite", 6, [(i,(i+1)%6) for i in range(6)],
        [(0,1),(1,2),(2,3),(3,4),(4,5),(0,5)], [s.Rational(1,6)]*6,
        [s.Rational(1,2)]*6))
    probes.append(boundary_cycle5())
    out = {"arithmetic": "exact integers, rationals, algebraic radicals",
           "probes": probes, "all_passed": True,
           "universal_theorem_proved_by_finite_probes": False}
    target = Path(__file__).resolve().parent.parent / "results" / "exact_graph_certificates.json"
    target.write_text(json.dumps(out, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({"all_passed": True, "probes": len(probes), "output": str(target)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
