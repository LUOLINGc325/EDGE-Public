"""Exact graph certificates and floating-point information diagnostics.

These checks support inspection; they do not prove the uniform theorems.
Run from any directory: python topology_diagnostics.py --output <path>.
"""
from __future__ import annotations
import argparse
import json
import math
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from scipy.linalg import expm, expm_frechet


def multiply(a, b):
    n = len(a)
    return [[sum((a[i][k] * b[k][j] for k in range(n)), F(0))
             for j in range(n)] for i in range(n)]


def cycle_family(r):
    d = r + 1
    pi = [F(i + 1, d * (d + 1) // 2) for i in range(d)]
    current = min(pi) / 16
    regular = current
    flows = [[F(0) for _ in range(d)] for _ in range(d)]
    for i in range(d):
        j = (i + 1) % d
        flows[i][j] = current + regular
        flows[j][i] = regular
    flows[0][1] = current
    flows[1][0] = F(0)
    q = [[flows[i][j] / pi[i] if i != j else F(0)
          for j in range(d)] for i in range(d)]
    for i in range(d):
        q[i][i] = -sum(q[i])
    h = [[F(0) for _ in range(d)] for _ in range(d)]
    h[1][0] = 1 / pi[1]
    h[0][1] = 1 / pi[0]
    h[1][1] = -h[1][0]
    h[0][0] = -h[0][1]
    return pi, current, q, h


def distance(q, start, end):
    seen = {start}
    fringe = [start]
    depth = 0
    while fringe:
        if end in fringe:
            return depth
        nxt = []
        for i in fringe:
            for j in range(len(q)):
                if i != j and q[i][j] > 0 and j not in seen:
                    nxt.append(j)
                    seen.add(j)
        fringe = nxt
        depth += 1
    raise AssertionError('boundary graph not strongly connected')


def run():
    certificates = []
    information = []
    assertion_count = 0
    for r in range(2, 7):
        pi, current, q, h = cycle_family(r)
        d = len(q)
        for matrix in (q, h):
            for i in range(d):
                assert sum(matrix[i]) == 0
                assertion_count += 1
            for j in range(d):
                assert sum((pi[i] * matrix[i][j] for i in range(d)), F(0)) == 0
                assertion_count += 1
        assert distance(q, 1, 0) == r
        assertion_count += 1
        powers = [[F(int(i == j)) for j in range(d)] for i in range(d)]
        rare_coefficients = []
        for k in range(r + 2):
            rare_coefficients.append(powers[1][0] / math.factorial(k))
            if k < r:
                assert powers[1][0] == 0
                assertion_count += 1
            powers = multiply(powers, q)
        assert rare_coefficients[r] > 0
        assertion_count += 1
        all_distances = [[distance(q, i, j) for j in range(d)] for i in range(d)]
        q_union = [[q[i][j] + current * h[i][j] for j in range(d)] for i in range(d)]
        for i in range(d):
            for j in range(d):
                assert all_distances[i][j] <= distance(q_union, i, j) + r - 1
                assertion_count += 1
        certificates.append({
            'r': r, 'dimension': d,
            'pi': list(map(str, pi)), 'current': str(current),
            'boundary_generator': [[str(x) for x in row] for row in q],
            'perturbation': [[str(x) for x in row] for row in h],
            'rare_probability_taylor_coefficients_0_through_r_plus_1': list(map(str, rare_coefficients)),
            'all_boundary_distances': all_distances,
            'count_complexity_exponent': str(F(r, r - 1)),
            'information_divergence_exponent': str(F(r - 2, r - 1)),
        })
        q0 = np.array(q, dtype=float)
        dh = np.array(h, dtype=float)
        coeff = float(rare_coefficients[r])
        row_info = []
        for power in range(2, 31, 2):
            theta = float(current) * 10.0 ** (-power)
            if r == 2:
                lag = 0.05
            else:
                balance = theta / (float(pi[1]) * coeff * (r - 2))
                lag = min(0.05, balance ** (1.0 / (r - 1)))
            generator = q0 + theta * dh
            p, deriv = expm_frechet(lag * generator, lag * dh)
            assert np.all(p > 0) and np.all(np.isfinite(p))
            scores = np.sum(deriv * deriv / p, axis=1)
            rare_approx = theta * lag / float(pi[1]) + coeff * lag ** r
            row_info.append({
                'theta': theta, 'lag': lag,
                'maximum_endpoint_fisher_information_over_starts': float(max(scores)),
                'rare_start_fisher_information': float(scores[1]),
                'rare_endpoint_probability': float(p[1, 0]),
                'first_two_nonzero_probability_terms': rare_approx,
                'probability_ratio_to_two_term_expression': float(p[1, 0] / rare_approx),
                'scaled_information': float(max(scores) * theta ** ((r - 2) / (r - 1))),
            })
        last = row_info[-4:]
        x = np.log([e['theta'] for e in last])
        y = np.log([e['maximum_endpoint_fisher_information_over_starts'] for e in last])
        measured = -float(np.polyfit(x, y, 1)[0])
        information.append({'r': r, 'predicted_fisher_exponent': (r - 2) / (r - 1),
                            'last_four_point_measured_fisher_exponent': measured,
                            'rows': row_info})
    return {'schema': 'topology-diagnostics-v1',
            'scope': 'Finite exact cycle certificates and deterministic floating-point Fisher diagnostics; no theorem validation claim.',
            'exact_assertions': assertion_count,
            'families': certificates,
            'information_diagnostics': information,
            'dependencies': {'numpy': np.__version__}}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path,
                        default=Path(__file__).resolve().parents[1] / 'results' / 'topology_diagnostics.json')
    args = parser.parse_args()
    result = run()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'exact_assertions': result['exact_assertions'],
                      'fisher_exponents': [{k: e[k] for k in ('r', 'predicted_fisher_exponent', 'last_four_point_measured_fisher_exponent')}
                                           for e in result['information_diagnostics']]}, indent=2))
