#!/usr/bin/env python3
"""Exact rational checks for the active-capacitance continuation.

Finite algebra checks support, but do not replace, the arbitrary-size proofs.
All ranks and equalities are exact SymPy arithmetic; no floating decisions.
"""
import itertools
import json
import math
from pathlib import Path
import random
import time

import sympy as S

R = S.Rational
I = S.I
checks = []


def check(name, actual, expected=True):
    if actual != expected:
        raise AssertionError((name, actual, expected))
    checks.append(name)


def graph(n, edges):
    evecs = []
    gs = []
    G = S.zeros(n)
    for j, (u, v) in enumerate(edges):
        b = S.zeros(n, 1)
        b[u] = 1
        b[v] = -1
        g = R((j % 7) + 2, (j % 3) + 1)
        evecs.append(b)
        gs.append(g)
        G += g * b * b.T
    ground = R(3, 2)
    G[0, 0] += ground
    return G, evecs, gs, ground


def covariance(evecs, gs, temps):
    n = evecs[0].rows
    Q = S.zeros(n)
    for b, g, t in zip(evecs, gs, temps):
        Q += g * t * b * b.T
    return Q


def settings(c0, tuners):
    out = [c0.copy()]
    labels = [()]
    steps = {i: R(1, i + 3) for i in tuners}
    for i in tuners:
        for multiplier in (1, 2):
            c = c0.copy()
            c[i] += multiplier * steps[i]
            out.append(c)
            labels.append((i,) * multiplier)
    for i, j in itertools.combinations(tuners, 2):
        c = c0.copy()
        c[i] += steps[i]
        c[j] += steps[j]
        out.append(c)
        labels.append((i, j))
    return dict(zip(labels, out)), steps


def recover_low_order(G, Q, ports, c0):
    n = G.rows
    hidden = [v for v in range(n) if v not in ports]
    W = G.inv() * Q * G.inv()
    if not hidden:
        return W, {(): c0.copy()}, []
    anchor = hidden[-1]
    tuners = hidden[:-1]
    data, steps = settings(c0, tuners)
    O = [v for v in ports if v != 0]
    out = S.zeros(n)
    for o in O:
        for p in O:
            out[o, p] = W[o, p]
    l = {label: (W * c).extract(O, [0]) for label, c in data.items()}
    baseline = l[()]
    for idx, o in enumerate(O):
        for i in tuners:
            out[o, i] = out[i, o] = (l[(i,)][idx] - baseline[idx]) / steps[i]
        measured = sum(out[o, p] * c0[p] for p in O)
        tuned = sum(out[o, i] * c0[i] for i in tuners)
        out[o, anchor] = out[anchor, o] = (baseline[idx] - measured - tuned) / c0[anchor]
    f = {}
    for label, c in data.items():
        q = (c.T * W * c)[0]
        subtract = sum(c[o] * out[o, p] * c[p] for o in O for p in O)
        subtract += 2 * sum(c[o] * out[o, h] * c[h] for o in O for h in hidden)
        f[label] = q - subtract
    for i in tuners:
        out[i, i] = (f[(i, i)] - 2 * f[(i,)] + f[()]) / (2 * steps[i] ** 2)
    for i, j in itertools.combinations(tuners, 2):
        out[i, j] = out[j, i] = (f[(i, j)] - f[(i,)] - f[(j,)] + f[()]) / (2 * steps[i] * steps[j])
    for i in tuners:
        derivative = (f[(i,)] - f[()] - steps[i] ** 2 * out[i, i]) / steps[i]
        out[i, anchor] = out[anchor, i] = (derivative / 2 - sum(out[i, j] * c0[j] for j in tuners)) / c0[anchor]
    out[anchor, anchor] = (f[()] - sum(c0[i] * out[i, j] * c0[j] for i in tuners for j in tuners) - 2 * c0[anchor] * sum(out[i, anchor] * c0[i] for i in tuners)) / c0[anchor] ** 2
    return out, data, tuners


def finite_design(G, evecs, gs, ground, ports, configs, omega):
    rows = []
    O = [v for v in ports if v != 0]
    for c in configs.values():
        Rc = (G + I * omega * S.diag(*c)).inv().applyfunc(S.expand)
        responses = [(Rc * b).applyfunc(S.expand) for b in evecs]
        for o, p in itertools.combinations_with_replacement(O, 2):
            rows.append([S.expand(g * z[o] * S.conjugate(z[p])).as_real_imag()[0] for g, z in zip(gs, responses)])
        for o in O:
            rows.append([S.expand(-ground * g * z[0] * S.conjugate(z[o]) / omega).as_real_imag()[1] for g, z in zip(gs, responses)])
        rows.append([S.expand(ground ** 2 * g * z[0] * S.conjugate(z[0]) / omega ** 2) for g, z in zip(gs, responses)])
    return S.Matrix(rows)


def main():
    started = time.monotonic()
    rng = random.Random(401204)
    cases = []
    for n in range(2, 7):
        complete = list(itertools.combinations(range(n), 2))
        path = [(i, i + 1) for i in range(n - 1)]
        sparse = path + [edge for edge in complete if edge not in path and rng.randrange(3) == 0]
        for name, edges in [('complete', complete), ('path', path), ('sparse', sparse)]:
            G, bs, gs, ground = graph(n, edges)
            Ginv = G.inv()
            temps = [R(2 * j + 3, j + 2) for j in range(len(edges))]
            Q = covariance(bs, gs, temps)
            c0 = S.Matrix([R(j + 2, j + 1) for j in range(n)])
            W = G.inv() * Q * G.inv()
            check(f'{name}-{n}-root-column', W[:, 0] == S.zeros(n, 1))
            for p in range(1, n + 1):
                ports = list(range(p))
                recovered, configs, tuners = recover_low_order(G, Q, ports, c0)
                check(f'{name}-{n}-p{p}-W', recovered == W)
                check(f'{name}-{n}-p{p}-Q', G * recovered * G == Q)
                h = n - p
                check(f'{name}-{n}-p{p}-config-count', len(configs), h * (h + 1) // 2 if h else 1)
                check(f'{name}-{n}-p{p}-positive', all(all(v > 0 for v in c) for c in configs.values()))
                check(f'{name}-{n}-p{p}-untuned-fixed', all(all(c[j] == c0[j] for j in range(n) if j not in tuners) for c in configs.values()))
                if n <= 4 and name != 'path' and p <= min(n - 1, 2):
                    A = finite_design(G, bs, gs, ground, ports, configs, R(1, 11))
                    check(f'{name}-{n}-p{p}-positive-frequency-rank', A.rank(), len(edges))
                if p == 1:
                    A0 = S.Matrix([[g * (b.T * Ginv * c)[0] ** 2 for g, b in zip(gs, bs)] for c in configs.values()])
                    check(f'{name}-{n}-curvature-rank', A0.rank(), len(edges))
                    pivot_rows = A0.T.rref()[1]
                    check(f'{name}-{n}-m-selected-rows', A0[list(pivot_rows), :].det() != 0)
            cases.append({'n': n, 'graph': name, 'internal_edges': len(edges), 'port_counts_checked': list(range(1, n + 1))})
            print(f'reconstruction {name} n={n} complete', flush=True)

    # Complete-graph fixed-pair obstruction, across all permitted settings.
    lower_bounds = []
    for n in range(3, 6):
        edges = list(itertools.combinations(range(n), 2))
        G, bs, gs, ground = graph(n, edges)
        c0 = S.Matrix([R(j + 2, j + 1) for j in range(n)])
        u, v = n - 2, n - 1
        b = S.zeros(n, 1)
        b[u], b[v] = 1, -1
        M = b * b.T
        invC = S.diag(*[1 / x for x in c0])
        deltaQ = (G * invC * M + M * invC * G) / 2
        check(f'lower-{n}-nonzero', deltaQ != S.zeros(n))
        check(f'lower-{n}-zero-row-sums', deltaQ * S.ones(n, 1) == S.zeros(n, 1))
        deltaT = [-deltaQ[i, j] / g for (i, j), g in zip(edges, gs)]
        check(f'lower-{n}-physical-edge-span', covariance(bs, gs, deltaT) == deltaQ)
        eps = 1 / (2 * max(abs(x) for x in deltaT) + 1)
        check(f'lower-{n}-positive-alternatives', all(1 + sign * eps * x > 0 for x in deltaT for sign in (-1, 1)))
        for p in range(1, n - 1):
            ports = list(range(p))
            tuners = [j for j in range(p, n - 2)]
            for index in range(3):
                c = c0.copy()
                for j in tuners:
                    c[j] += R(index + 1, j + 2)
                invCnew = S.diag(*[1 / x for x in c])
                check(f'lower-{n}-p{p}-setting{index}-same-Q', (G * invCnew * M + M * invCnew * G) / 2 == deltaQ)
                omega = R(index + 1, 5)
                Rc = (G + I * omega * S.diag(*c)).inv().applyfunc(S.expand)
                spectrum = Rc * deltaQ * Rc.conjugate().T
                check(f'lower-{n}-p{p}-setting{index}-full-spectrum-zero', all(S.expand(spectrum[i, j]) == 0 for i in ports for j in ports))
        lower_bounds.append({'n': n, 'untuned_hidden_pair': [u, v], 'ports_checked': list(range(1, n - 1))})
        print(f'fixed-pair lower bound n={n} complete', flush=True)

    # The original five-node balanced bridge, arbitrary capacitances.
    edges = [(0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (2, 4)]
    n = 5
    bs = []
    G = S.zeros(n)
    for u, v in edges:
        b = S.zeros(n, 1)
        b[u], b[v] = 1, -1
        bs.append(b)
        G += b * b.T
    G[0, 0] += 1
    gs, ground = [S.Integer(1)] * 6, S.Integer(1)
    Q = covariance(bs, gs, [R(j + 3, j + 2) for j in range(6)])
    c0 = S.Matrix([R(j + 2, j + 1) for j in range(n)])
    ports = [0, 1]
    W, configs, tuners = recover_low_order(G, Q, ports, c0)
    A = finite_design(G, bs, gs, ground, ports, configs, R(1, 13))
    check('bridge-positive-frequency-rank', A.rank(), 6)

    # Exact port-only loading congruence, including negative allowed loading.
    C = S.diag(*c0)
    D = S.diag(R(1, 3), -c0[1] / 3)
    E = S.eye(n)[:, ports]
    Cp = C + E * D * E.T
    omega = R(3, 7)
    Rc = (G + I * omega * C).inv().applyfunc(S.expand)
    Rp = (G + I * omega * Cp).inv().applyfunc(S.expand)
    totalQ = Q.copy()
    Tground = R(5, 4)
    totalQ[0, 0] += Tground
    Y = E.T * Rc * totalQ * Rc.conjugate().T * E
    Yp = E.T * Rp * totalQ * Rp.conjugate().T * E
    transfer = (S.eye(2) + I * omega * (E.T * Rc * E) * D).inv().applyfunc(S.expand)
    difference = Yp - transfer * Y * transfer.conjugate().T
    check('multiport-loading-exact-congruence', all(S.expand(v) == 0 for v in difference))

    # Positive-frequency polynomial interpolation of the ground temperature.
    samples = []
    z = S.Symbol('z')
    for j in range(1, n + 1):
        omega = R(j, 7)
        F = G + I * omega * C
        Rc = F.inv().applyfunc(S.expand)
        y = (Rc * totalQ * Rc.conjugate().T)[0, 0]
        den = S.expand(F.det() * S.conjugate(F.det()))
        samples.append((omega ** 2, S.expand(den * y)))
    numerator = S.interpolate(samples, z)
    recovered_ground = S.simplify(ground * numerator.subs(z, 0) / G.det() ** 2)
    check('positive-frequency-ground-recovery', recovered_ground, Tground)

    # Correlated conserved covariance: fixed hardware can be a path.
    n = 4
    G, bs, gs, ground = graph(n, [(0, 1), (1, 2), (2, 3)])
    c0 = S.Matrix([R(j + 2, j + 1) for j in range(n)])
    v = S.Matrix([0, 0, 1, -1])
    M = v * v.T
    invC = S.diag(*[1 / x for x in c0])
    deltaQ = (G * invC * M + M * invC * G) / 2
    Pi = S.eye(n) - S.ones(n) / n
    row_bound = max(sum(abs(deltaQ[i, j]) for j in range(n)) for i in range(n))
    eps = 1 / (2 * (1 + row_bound))
    # Use the actual path edges, not merely an arbitrary basis of 1-perp.
    # This checks the manuscript's existing-spanning-tree representation.
    B = S.Matrix.hstack(*bs)
    for sign in (-1, 1):
        Qc = Pi + sign * eps * deltaQ
        restricted = B.T * Qc * B
        for size in range(1, n):
            check(f'correlated-path-sign{sign}-positive-minor-{size}', restricted[:size, :size].det() > 0)
        check(f'correlated-path-sign{sign}-conservation', Qc * S.ones(n, 1) == S.zeros(n, 1))
        restored, configs, _ = recover_low_order(G, Qc, [0], c0)
        check(f'correlated-path-sign{sign}-full-access-reconstruction', G * restored * G == Qc)
    for index in range(3):
        c = c0.copy()
        c[1] += R(index + 1, 7)
        Rc = (G + I * R(1, 9) * S.diag(*c)).inv().applyfunc(S.expand)
        check(f'correlated-path-inaccessible-pair-{index}', S.expand((Rc * deltaQ * Rc.conjugate().T)[0, 0]) == 0)
    Bplus = (B.T * B).inv() * B.T
    Qc = Pi + eps * deltaQ
    Kcorr = Bplus * Qc * Bplus.T
    check('correlated-existing-tree-incidence-representation', B * Kcorr * B.T == Qc)

    report = {
        'status': 'PASS',
        'checks': len(checks),
        'exact_arithmetic': 'SymPy integers, rationals and rational complex matrices',
        'floating_rank_decisions': False,
        'runtime_seconds': round(time.monotonic() - started, 3),
        'reconstruction_cases': cases,
        'fixed_pair_lower_bound_cases': lower_bounds,
        'bridge_internal_edge_rank': 6,
        'ground_temperature_from_positive_frequencies': str(recovered_ground),
        'names': checks,
        'limits': 'Finite exact checks, not arbitrary-size proof, external review, novelty certification, or a value gate.'
    }
    dest = Path(__file__).resolve().parent / 'exact_verification_results.json'
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({k: v for k, v in report.items() if k not in {'names', 'reconstruction_cases', 'fixed_pair_lower_bound_cases'}}, indent=2))


if __name__ == '__main__':
    main()
