#!/usr/bin/env python3
"""Finite checks of the tree resource formula.

Exact fractions test new, generated finite
preparation families; NumPy supplies independent spectral diagnostics only.
This is neither Lean nor a proof of the universal variational theorem.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import random
import numpy as np

ROOT = Path(__file__).resolve().parent
TESTS = 0


def check(ok, label):
    global TESTS
    TESTS += 1
    if not bool(ok):
        raise RuntimeError(label)


def total(xs):
    return sum(xs, F(0))


def split(n, edges, cut, start):
    got = {start}
    todo = [start]
    while todo:
        v = todo.pop()
        for a, b in edges:
            if {a, b} == set(cut):
                continue
            w = b if a == v else a if b == v else None
            if w is not None and w not in got:
                got.add(w)
                todo.append(w)
    return got


def geometry(n, edges, cut, pi):
    blocks = [split(n, edges, cut, root) for root in cut]
    orient = []
    for side, root in enumerate(cut):
        seen = {root}
        todo = [root]
        while todo:
            parent = todo.pop(0)
            for a, b in edges:
                child = b if a == parent else a if b == parent else None
                if child is None or child not in blocks[side] or child in seen:
                    continue
                seen.add(child)
                todo.append(child)
                subtree = split(n, edges, (parent, child), child)
                orient.append((parent, child, subtree, side))
    masses = [total(pi[v] for v in B) for B in blocks]
    k = len(orient)
    K = [[F(0)] * k for _ in range(k)]
    q = []
    for i, (_, _, S, side) in enumerate(orient):
        pS = total(pi[v] for v in S)
        q.append(pS / masses[side])
        for j, (_, _, U, other_side) in enumerate(orient):
            if side == other_side:
                K[i][j] = (total(pi[v] for v in S & U)
                           - pS * total(pi[v] for v in U) / masses[side])
    return blocks, masses, orient, q, K


def whitened_laplacian(n, edges, c, pi):
    L = np.zeros((n, n))
    for (a, b), value in zip(edges, c):
        t = float(value)
        L[a, a] += t
        L[b, b] += t
        L[a, b] -= t
        L[b, a] -= t
    rootpi = np.sqrt(np.array(list(map(float, pi))))
    return L / rootpi[:, None] / rootpi[None, :]


def generated_case(n, seed):
    rng = random.Random(seed)
    edges = [(rng.randrange(v), v) for v in range(1, n)]
    cut = edges[rng.randrange(len(edges))]
    weights = [F(rng.randrange(1, 12)) for _ in range(n)]
    pi = [x / total(weights) for x in weights]
    blocks, masses, orient, q, K = geometry(n, edges, cut, pi)
    k = len(orient)
    resistances = [F(rng.randrange(1, 9), rng.randrange(1, 6)) for _ in range(k)]
    internal_edges = [(a, b) for a, b, _, _ in orient]

    # Evaluate variance directly in vertex coordinates, independently of the
    # spectral transformation used to compute the covariance matrix.
    increments = [F(rng.randrange(-6, 7), 7) for _ in orient]
    vertex = [F(0)] * n
    for d, (a, b, _, _) in zip(increments, orient):
        vertex[b] = vertex[a] + d
    direct_var = F(0)
    for B, m in zip(blocks, masses):
        average = total(pi[v] * vertex[v] for v in B) / m
        direct_var += total(pi[v] * (vertex[v] - average)**2 for v in B)
    covariance_var = total(increments[i] * K[i][j] * increments[j]
                           for i in range(k) for j in range(k))
    check(direct_var == covariance_var, 'exact vertex variance identity')

    Kf = np.array([[float(x) for x in row] for row in K])
    sqrt_r = np.sqrt(np.array(list(map(float, resistances))))
    gamma_from_K = 1 / np.linalg.eigvalsh(sqrt_r[:, None] * Kf * sqrt_r[None, :])[-1]
    internal_H = whitened_laplacian(n, internal_edges, [1 / r for r in resistances], pi)
    gamma_direct = np.linalg.eigvalsh(internal_H)[2]
    gap_error = abs(gamma_direct - gamma_from_K) / gamma_from_K
    check(gap_error < 3e-13, 'independent direct-spectrum/resistance gap comparison')

    # A family of k-1 preparations whose limiting constraints fix the whole
    # resistance ray. Build vertex discrepancies from specified subtree sums.
    deltas = []
    for row in range(k - 1):
        target = [F(0)] * k
        target[row] = 1 / resistances[row]
        target[-1] = -1 / resistances[-1]
        sums = [target[i] * (1 if side == 0 else -1) / q[i]
                for i, (_, _, _, side) in enumerate(orient)]
        delta = [F(0)] * n
        for D, (a, b, _, _) in zip(sums, orient):
            delta[b] += D
            delta[a] -= D
        factor = min(pi) / (2 * max(abs(x) for x in delta))
        delta = [factor * x for x in delta]
        check(total(delta) == 0, 'preparation normalization')
        check(all(pi[i] + delta[i] > 0 for i in range(n)), 'strict preparation positivity')
        check(all(total(delta[v] for v in B) == 0 for B in blocks), 'both block balances')
        recovered = [(1 if side == 0 else -1) * q[i] * total(delta[v] for v in S)
                     for i, (_, _, S, side) in enumerate(orient)]
        check(recovered == [factor * x for x in target], 'exact full-rank resistance constraints')
        deltas.append(delta)

    perturbation = [F(0)] * n
    for r, qh, (a, b, _, side) in zip(resistances, q, orient):
        perturbation[b] = perturbation[a] + (1 if side == 0 else -1) * qh * r
    mean = total(pi[i] * perturbation[i] for i in range(n))
    perturbation = [x - mean for x in perturbation]
    f0 = [1 / masses[0] if v in blocks[0] else -1 / masses[1] for v in range(n)]
    base_activity = 2 * total(1 / r for r in resistances)
    fixed_activity_fast_limit = gamma_direct / float(base_activity)
    branches = []
    for tau in [F(1, 10000), F(1, 1000000)]:
        f = [f0[i] + tau * perturbation[i] for i in range(n)]
        check(total(pi[i] * f[i] for i in range(n)) == 0, 'exact mean-zero eigenvector')
        for delta in deltas:
            check(total(delta[i] * f[i] for i in range(n)) == 0, 'exact simultaneous preparation cancellation')
        c = [tau * total(pi[v] * f[v] for v in S) / (f[b] - f[a])
             for a, b, S, _ in orient]
        c.append(tau * total(pi[v] * f[v] for v in blocks[0]) / (f[cut[0]] - f[cut[1]]))
        combined_edges = internal_edges + [cut]
        check(all(x > 0 for x in c), 'strict support')
        Hf = [F(0)] * n
        for (a, b), value in zip(combined_edges, c):
            Hf[a] += value * (f[a] - f[b]) / pi[a]
            Hf[b] += value * (f[b] - f[a]) / pi[b]
        check(all(Hf[i] == tau * f[i] for i in range(n)), 'every-state exact eigen equation')
        activity = 2 * total(c)
        eig = np.linalg.eigvalsh(whitened_laplacian(n, combined_edges, c, pi))
        check(eig[2] > 100 * float(tau), 'direct spectrum orders designated slow eigenvector first')
        relative_fast_error = abs(eig[2] / float(activity) / fixed_activity_fast_limit - 1)
        check(relative_fast_error < 2e-3, 'fixed-activity branch approaches calculated optimum')
        branches.append({'tau': str(tau), 'spectral_ratio': float(eig[2] / float(tau)),
                         'relative_fast_limit_error': float(relative_fast_error)})
    return {'n': n, 'seed': seed, 'tree': edges, 'cut': cut,
            'preparations': len(deltas), 'gap_relative_error': float(gap_error),
            'unit_activity_fast_limit': fixed_activity_fast_limit, 'branches': branches}


def endpoint_positive_witness():
    weights = list(map(F, ['3/5', '6/5', '5/17', '20/17', '15/13', '3/13']))
    pi = [x / total(weights) for x in weights]
    delta = [x * (x - 1) / total(weights) for x in weights]
    edges = [(0, 1), (0, 2), (2, 3), (0, 4), (4, 5)]
    cut = (0, 2)
    blocks, masses, orient, q, K = geometry(6, edges, cut, pi)
    M = [(1 if side == 0 else -1) * q[i] * total(delta[v] for v in S)
         for i, (_, _, S, side) in enumerate(orient)]
    check(all(total(delta[v] for v in B) == 0 for B in blocks), 'endpoint alternative cut balance')
    positive = [i for i, x in enumerate(M) if x > 0]
    check(len(positive) == 1 and any(x < 0 for x in M), 'endpoint cone sign pattern')
    r = [F(1)] * len(M)
    pos = positive[0]
    r[pos] = -total(M[i] for i in range(len(M)) if i != pos) / M[pos]
    check(all(x > 0 for x in r) and total(a * b for a, b in zip(M, r)) == 0,
          'endpoint explicit strictly positive null vector')
    trace = total(r[i] * K[i][i] for i in range(len(r)))
    r = [x / trace for x in r]
    check(total(r[i] * K[i][i] for i in range(len(r))) == 1,
          'endpoint trace-one unit-gap certificate')
    cost_upper = 2 * total(1 / x for x in r)
    return {'cut': cut, 'oriented_internal_edges': [(a, b) for a, b, _, _ in orient],
            'resistances': list(map(str, r)), 'certified_cost_upper': str(cost_upper),
            'unit_activity_fast_rate_lower': str(1 / cost_upper),
            'unit_activity_fast_rate_lower_decimal': float(1 / cost_upper)}


def main():
    cases = [generated_case(n, 1000 + 17 * n + j) for n in [4, 5, 6, 8, 10] for j in range(3)]
    result = {'status': 'pass', 'check_count': TESTS, 'cases': cases,
              'endpoint_witness': endpoint_positive_witness(),
              'scope': 'Independent finite rational identities and floating-point spectral checks; finite examples only.',
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'manuscript_sha256': hashlib.sha256((ROOT.parent / 'paper.md').read_bytes()).hexdigest()}
    result['check_count'] = TESTS
    (ROOT / 'independent_tree_checks.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'status': 'pass', 'check_count': TESTS,
                      'cases': len(cases), 'max_gap_relative_error': max(c['gap_relative_error'] for c in cases),
                      'max_small_tau_fast_error': max(c['branches'][-1]['relative_fast_limit_error'] for c in cases),
                      'endpoint_witness': result['endpoint_witness']}, indent=2))


if __name__ == '__main__':
    main()
