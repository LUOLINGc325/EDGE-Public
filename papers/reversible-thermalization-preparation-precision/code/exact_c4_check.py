#!/usr/bin/env python3
"""Exact finite checks for the C4 multimode example; standard library only."""
from fractions import Fraction as F
import json
from pathlib import Path


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def mv(a, x):
    return [dot(row, x) for row in a]


M = [
    [175, -50, 0, -125],
    [-50, 55, -5, 0],
    [0, -5, 139, -134],
    [-125, 0, -134, 259],
]
vectors = [[1, 1, 1, 1], [0, 5, -3, -2], [5, -2, -4, 1], [-19, 3, -17, 33]]
eigenvalues = [0, 58, 170, 400]
h = [3, -1, -1, -1]
edges = [(0, 1), (1, 2), (2, 3), (3, 0)]
conductances = [F(k, 628) for k in [50, 5, 134, 125]]
checks = []


def check(name, condition):
    assert condition, name
    checks.append(name)


check("activity_exactly_one", 2 * sum(conductances) == 1)
check("every_prescribed_edge_positive", all(c > 0 for c in conductances))
check("matrix_symmetric", all(M[i][j] == M[j][i] for i in range(4) for j in range(4)))
check("matrix_rows_sum_zero", mv(M, vectors[0]) == [0] * 4)
for k, (i, j) in enumerate(edges):
    check(f"conductance_to_generator_edge_{i+1}{j+1}", F(-M[i][j], 157) == 4 * conductances[k])
check("forbidden_edges_zero", M[0][2] == M[1][3] == 0)
for j, (v, lam) in enumerate(zip(vectors, eigenvalues)):
    check(f"exact_eigenvector_{j}", mv(M, v) == [lam * x for x in v])
    check(f"nonzero_eigenvector_{j}", dot(v, v) > 0)
for i in range(4):
    for j in range(i):
        check(f"orthogonal_{j}_{i}", dot(vectors[i], vectors[j]) == 0)
check("centered_preparation", sum(h) == 0)
check("hidden_gap_mode", dot(h, vectors[1]) == 0)
check("both_fast_modes_visible", all(dot(h, vectors[i]) != 0 for i in [2, 3]))
check("exact_preparation_decomposition", [10 * x - y for x, y in zip(vectors[2], vectors[3])] == [23 * x for x in h])
check("first_norm_weight", F(100 * dot(vectors[2], vectors[2]), 4 * 23**2) == F(50, 23))
check("second_norm_weight", F(dot(vectors[3], vectors[3]), 4 * 23**2) == F(19, 23))
check("weights_sum_to_norm", F(50, 23) + F(19, 23) == F(dot(h, h), 4))
check("gap_smaller_than_visible_rate", 0 < F(58, 157) < F(170, 157) < F(400, 157))
check("visible_rate_above_fastest_gap", F(170, 157) > 1)
check("no_positive_eigenvector_at_opposite_vertex", mv(M, h)[2] == 0 and h[2] != 0)
x = [1, 0, -1, 0]
check("uniform_gap_dual_centered", sum(x) == 0)
check("uniform_gap_dual_unit_differences", all((x[i] - x[j])**2 == 1 for i, j in edges))
check("uniform_gap_dual_norm_half", F(dot(x, x), 4) == F(1, 2))
for mask in range(1, 15):
    check(f"proper_subset_unbalanced_{mask:04b}", sum(h[i] for i in range(4) if mask & (1 << i)) != 0)

report = {
    "all_exact_checks_pass": True,
    "exact_assertions": len(checks),
    "arithmetic": "Python fractions.Fraction and integer arithmetic",
    "check_names": checks,
    "conductances": [str(c) for c in conductances],
    "spectrum": [str(F(lam, 157)) for lam in eigenvalues],
    "visible_rate": "170/157",
    "fastest_gap": "1 (universal Rayleigh proof in note)",
    "positive_h_eigenvector_feasible_set": "empty (opposite-vertex proof in note)",
    "global_Gamma_value_claimed": False,
    "general_compactness_theorem_verified_by_this_script": False,
}
out = Path(__file__).resolve().parents[1] / "results" / "exact_c4_check.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"all_exact_checks_pass": True, "exact_assertions": len(checks), "output": str(out)}, ensure_ascii=False))
