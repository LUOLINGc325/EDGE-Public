"""Exact certificates for the integer Johnson spectra of S(1,2,4), S(1,2,5).

Standard library only. This is an arithmetic proof certificate, not an
optimization search: it exhausts all normalized binary columns, checks the
necessary tight hypermetric restrictions, and verifies two nonsingular
integer matrices. The proof explaining why these restrictions are necessary
is in scaled_normal_form.md.

For both trees, a q-scaled constant-weight realization exists precisely when
q is a positive even integer.
"""

from fractions import Fraction
from pathlib import Path
import argparse
import json


def determinant(matrix):
    """Exact Gaussian elimination over the rationals."""
    rows = [[Fraction(x) for x in row] for row in matrix]
    n = len(rows)
    assert all(len(row) == n for row in rows)
    ans = Fraction(1)
    for col in range(n):
        pivot = next((i for i in range(col, n) if rows[i][col]), None)
        if pivot is None:
            return 0
        if pivot != col:
            rows[col], rows[pivot] = rows[pivot], rows[col]
            ans = -ans
        value = rows[col][col]
        ans *= value
        for i in range(col + 1, n):
            ratio = rows[i][col] / value
            for j in range(col + 1, n):
                rows[i][j] -= ratio * rows[col][j]
            rows[i][col] = 0
    assert ans.denominator == 1
    return ans.numerator


def matvec(matrix, vector):
    return [sum(a * b for a, b in zip(row, vector)) for row in matrix]


def tree(length):
    assert length in (4, 5)
    n = length + 4
    edges = [(0, 1), (0, 2), (2, 3), (0, 4)]
    edges += [(v, v + 1) for v in range(4, n - 1)]
    return n, edges


DATA = {
    4: {
        "vector": [6, -3, -4, 2, -5, 4, -3, 2],
        "masks": [5, 24, 53, 54, 65, 70, 96, 113, 124],
        "coefficients": [1, 1, 0, 1, 0, 1, 1, 1, 1],
        "minor_pairs": [(0, 1), (0, 2), (0, 3), (1, 3), (0, 4),
                        (0, 5), (1, 5), (3, 5), (0, 6)],
        "distance_minor_determinant": 8,
        "orientation_determinant": 2,
        "matching_count": 30,
    },
    5: {
        "vector": [6, -3, -4, 2, -5, 4, -3, 2, -1],
        "masks": [5, 24, 54, 96, 128, 198, 241, 252],
        "coefficients": [1] * 8,
        "minor_pairs": [(0, 1), (0, 2), (0, 3), (1, 3), (0, 4),
                        (0, 5), (0, 6), (0, 8)],
        "distance_minor_determinant": -2,
        "orientation_determinant": 2,
        "matching_count": 49,
    },
}


def certificate(length):
    data = DATA[length]
    n, edges = tree(length)
    edge_set = set(edges)
    vector = data["vector"]
    matrix_m = [[2 * (u == v) + int((min(u, v), max(u, v)) in edge_set)
                 for v in range(n)] for u in range(n)]
    matrix_d = [[0 if u == v else
                 (1 if (min(u, v), max(u, v)) in edge_set else 2)
                 for v in range(n)] for u in range(n)]
    mv = matvec(matrix_m, vector)
    if length == 5:
        assert sum(vector) == -2
        assert mv == [0] * n
    else:
        assert sum(vector) == -1
        assert mv == [0] * (n - 1) + [1]
        assert sum(x * y for x, y in zip(vector, matvec(matrix_d, vector))) == 0

    candidates = []
    matching_count = 0
    for mask in range(1, 1 << (n - 1)):
        column = [0] + [(mask >> (v - 1)) & 1 for v in range(1, n)]
        flips = [i for i, (u, v) in enumerate(edges)
                 if column[u] != column[v]]
        endpoints = [v for i in flips for v in edges[i]]
        if len(set(endpoints)) != len(endpoints):
            continue
        matching_count += 1
        tight_value = sum(a * b for a, b in zip(vector, column))
        if tight_value not in ({-1} if length == 5 else {-1, 0}):
            continue
        candidates.append({
            "mask": mask,
            "column": column,
            "bits_vertices_1_to_n_minus_1": "".join(map(str, column[1:])),
            "flipped_edges_1_based": [i + 1 for i in flips],
            "hypermetric_value": tight_value,
        })
    assert matching_count == data["matching_count"]
    assert [entry["mask"] for entry in candidates] == data["masks"]
    cols = [entry["column"] for entry in candidates]
    coefficients = data["coefficients"]
    for entry, coefficient in zip(candidates, coefficients):
        entry["total_multiplicity_divided_by_q"] = coefficient

    pairs = [(u, v) for v in range(n) for u in range(v)]
    distance_rows = [[abs(c[u] - c[v]) for c in cols] for u, v in pairs]
    target = [2 * matrix_d[u][v] for u, v in pairs]
    assert matvec(distance_rows, coefficients) == target
    selected_rows = [pairs.index(pair) for pair in data["minor_pairs"]]
    distance_minor = [distance_rows[i] for i in selected_rows]
    dist_det = determinant(distance_minor)
    assert dist_det == data["distance_minor_determinant"]
    assert dist_det != 0

    supported = [c for c, coefficient in zip(cols, coefficients) if coefficient]
    assert all(x in (0, 1) for x in coefficients)
    orientation_matrix = [[c[v] for c in supported] for v in range(1, n)]
    orient_det = determinant(orientation_matrix)
    assert orient_det == data["orientation_determinant"]
    assert orient_det != 0

    # q=2 sufficiency: one coordinate of each orientation of each supported cut.
    oriented_columns = supported + [[1 - x for x in c] for c in supported]
    sets = [[j for j, c in enumerate(oriented_columns) if c[v]] for v in range(n)]
    weights = [len(row) for row in sets]
    assert len(set(weights)) == 1
    pair_checks = 0
    for u, v in pairs:
        hamming = len(set(sets[u]) ^ set(sets[v]))
        assert hamming == 4 * matrix_d[u][v]
        pair_checks += 1

    # Removing constant columns is harmless; every retained cut is nonconstant.
    assert all(min(c) == 0 and max(c) == 1 for c in supported)
    return {
        "tree": f"S(1,2,{length})",
        "vertices": list(range(n)),
        "edges_in_table_order": edges,
        "necessary_hypermetric_vector": vector,
        "vector_sum": sum(vector),
        "M_times_vector": mv,
        "normalized_binary_columns_exhausted": (1 << (n - 1)) - 1,
        "matching_columns": matching_count,
        "tight_columns": len(candidates),
        "cut_table": candidates,
        "distance_target": "2 q on edges, 4 q on nonedges",
        "distance_equations_checked": len(pairs),
        "distance_minor_pairs": data["minor_pairs"],
        "distance_minor": distance_minor,
        "distance_minor_determinant": dist_det,
        "orientation_matrix": orientation_matrix,
        "orientation_matrix_determinant": orient_det,
        "supported_cut_count": len(supported),
        "q2_certificate": {
            "N": len(oriented_columns),
            "rank": weights[0],
            "sets": sets,
            "all_pair_checks": pair_checks,
        },
        "deduction": {
            "total_multiplicity_of_each_supported_cut": "q",
            "orientation_difference_of_each_supported_cut": 0,
            "multiplicity_of_each_orientation": "q/2",
            "positive_integer_Johnson_scale_spectrum": "2,4,6,...",
            "active_coordinate_count": f"{len(supported)} q",
            "active_rank": f"{len(supported)} q/2",
        },
        "exact_arithmetic_verified": True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    results = {
        "method": "Exhaustive binary cut classification and exact determinants",
        "optimization_solver_used": False,
        "cases": [certificate(4), certificate(5)],
    }
    args.output.write_text(json.dumps(results, indent=2) + "\n")
    for result in results["cases"]:
        print(json.dumps({
            key: result[key] for key in (
                "tree", "matching_columns", "tight_columns",
                "distance_minor_determinant", "orientation_matrix_determinant",
                "exact_arithmetic_verified"
            )
        }))


if __name__ == "__main__":
    main()
