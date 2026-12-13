#!/usr/bin/env python3
"""Exact rational diagnostics for the six-state thermal family; no SDP solver or Lean is used.

Every assertion is a finite certificate, not a proof of the universal theorems.
Run with Python 3.10+; the standard library suffices. -O does not disable checks.
"""
from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'exact_resources_checks.json'
CHECKS = 0


def require(ok, message):
    global CHECKS
    CHECKS += 1
    if not ok:
        raise ValueError(message)


def sumf(xs):
    return sum(xs, F(0))


def sqrt_interval(x: F, digits=24):
    require(x > 0, 'positive square-root input')
    scale = 10**digits
    k = math.isqrt(x.numerator * scale * scale // x.denominator)
    lo, hi = F(k, scale), F(k+1, scale)
    require(lo*lo <= x < hi*hi, 'rational square-root enclosure')
    return lo, hi


def component(edges, root, omit):
    found = {root}
    frontier = [root]
    while frontier:
        a = frontier.pop()
        for x, y in edges:
            if frozenset((x, y)) == frozenset(omit):
                continue
            if x == a and y not in found:
                found.add(y)
                frontier.append(y)
            if y == a and x not in found:
                found.add(x)
                frontier.append(x)
    return found


def determinant(matrix):
    a = [row[:] for row in matrix]
    out = F(1)
    for i in range(len(a)):
        pivot = next((j for j in range(i, len(a)) if a[j][i]), None)
        if pivot is None:
            return F(0)
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            out = -out
        p = a[i][i]
        out *= p
        for j in range(i+1, len(a)):
            ratio = a[j][i]/p
            for k in range(i+1, len(a)):
                a[j][k] -= ratio*a[i][k]
    return out


EDGES = [(0, 1), (0, 2), (2, 3), (0, 4), (4, 5)]
INTERNAL = [(0, 1), (0, 2), (2, 3), (4, 5)]
SUBTREES = [{1}, {2, 3}, {3}, {5}]
SIGMA = [F(1), F(1), F(1), F(-1)]
BLOCKS = [{0, 1, 2, 3}, {4, 5}]
BLOCK_OF = [0, 0, 0, 1]
H = 1
POS = [0, 2, 3]


def run_one(k):
    q = F(35, 17) - F(1, 10**k)
    t = (35-17*q)/(85*(q*q+1))
    z = q*t
    s = F(7, 17)*t - t*t
    require(0 < s <= F(1, 10000), 'thermal parameter range')
    require(z*z+z/F(5) == s, 'A pair perturbation identity')
    require(t*t-F(7, 17)*t == -s, 'B pair perturbation identity')
    w = [F(3, 5)+z, F(6, 5), F(5, 17)+t,
         F(20, 17), F(15, 13), F(3, 13)]
    Z = sumf(w)
    require(sumf(x*x for x in w) == Z, 'two Gibbs normalizations')
    pi = [x/Z for x in w]
    p = [x*x/Z for x in w]
    delta = [p[i]-pi[i] for i in range(6)]
    require(sumf(pi) == sumf(p) == 1, 'probability normalization')
    require(min(pi) > F(3, 65), 'uniform positive equilibrium bound')
    require(min(p) > 0, 'positive thermal preparation')
    require(len(set(w)) == 6, 'distinct physical energies')
    sorted_w = sorted(w)
    require(all(sorted_w[i+1]/sorted_w[i] >= F(52, 51)
                for i in range(5)), 'uniform energy spacing via weight ratios')
    require(sumf(delta[:2]) == s/Z, 'A discrepancy')
    require(sumf(delta[2:4]) == -s/Z, 'B discrepancy')
    require(sumf(delta[4:]) == 0, 'C discrepancy')
    balanced = []
    for edge in EDGES:
        part = component(EDGES, edge[0], edge)
        if sumf(delta[i] for i in part) == 0:
            balanced.append(edge)
    require(balanced == [(0, 4)], 'unique balanced tree cut')
    m = [sumf(pi[i] for i in B) for B in BLOCKS]
    mass = [sumf(pi[i] for i in S) for S in SUBTREES]
    disc = [sumf(delta[i] for i in S) for S in SUBTREES]
    M = [SIGMA[i]*disc[i]*mass[i]/m[BLOCK_OF[i]] for i in range(4)]
    K = [[F(0) for _ in range(4)] for _ in range(4)]
    for i in range(4):
        for j in range(4):
            if BLOCK_OF[i] == BLOCK_OF[j]:
                K[i][j] = (sumf(pi[v] for v in SUBTREES[i] & SUBTREES[j])
                           - mass[i]*mass[j]/m[BLOCK_OF[i]])
    for size in range(1, 5):
        require(determinant([row[:size] for row in K[:size]]) > 0,
                'exact Sylvester test for positive definite variance matrix')
    beta = mass[H]/(Z*m[0])
    require(M[H] == -s*beta, 'sole small negative constraint coefficient')
    require(all(M[i] > 0 for i in POS), 'positive remaining coefficients')
    require(K[H][H]/beta == F(9, 5)+z, 'critical constant simplification')

    # Exact feasible primal and rigorous scalar lower bound; radicals enclosed.
    intervals = {i: sqrt_interval(M[i]) for i in POS}
    v = {i: 1/intervals[i][0] for i in POS}
    D = sumf(M[i]*v[i] for i in POS)
    r = [F(0) for _ in range(4)]
    r[H] = 1/(K[H][H]+s*beta/D*sumf(v[i]*K[i][i] for i in POS))
    for i in POS:
        r[i] = s*beta*r[H]*v[i]/D
    require(all(x > 0 for x in r), 'positive primal resistances')
    require(sumf(M[i]*r[i] for i in range(4)) == 0,
            'exact preparation equality for primal')
    require(sumf(K[i][i]*r[i] for i in range(4)) == 1,
            'exact trace-one positive semidefinite certificate')
    upper = 2*sumf(1/x for x in r)
    sqrt_sum_lo = sumf(intervals[i][0] for i in POS)
    lower = 2*K[H][H]/(s*beta)*sqrt_sum_lo**2 + 2*K[H][H]
    require(0 < lower <= upper, 'exact finite optimal-cost enclosure')

    # Exact inverse-eigenvector realization. Time tau is separate from s.
    qmass = [mass[i]/m[BLOCK_OF[i]] for i in range(4)]
    u = [F(0) for _ in range(6)]
    for i, (parent, child) in enumerate(INTERNAL):
        u[child] = u[parent] + SIGMA[i]*qmass[i]*r[i]
    center = sumf(pi[i]*u[i] for i in range(6))
    u = [x-center for x in u]
    f0 = [1/m[0] if i < 4 else -1/m[1] for i in range(6)]
    L = max(abs(sumf(pi[v]*u[v] for v in SUBTREES[i])
                /(SIGMA[i]*qmass[i])) for i in range(4))
    tau = min(F(1, 10000), 1/(4*(1+L)))
    f = [f0[i]+tau*u[i] for i in range(6)]
    require(sumf(pi[i]*f[i] for i in range(6)) == 0,
            'exact mean-zero slow vector')
    require(sumf(delta[i]*f[i] for i in range(6)) == 0,
            'exact thermal cancellation')
    conductances = {}
    for i, (parent, child) in enumerate(INTERNAL):
        c = tau*sumf(pi[v]*f[v] for v in SUBTREES[i])/(f[child]-f[parent])
        conductances[(parent, child)] = c
        require(c >= F(3, 4)/r[i], 'internal gap at least three quarters')
    conductances[(0, 4)] = tau*sumf(pi[v]*f[v] for v in BLOCKS[0])/(f[0]-f[4])
    require(all(c > 0 for c in conductances.values()), 'full support')
    Hf = [F(0) for _ in range(6)]
    for (i, j), c in conductances.items():
        Hf[i] += c*(f[i]-f[j])/pi[i]
        Hf[j] += c*(f[j]-f[i])/pi[j]
    for i in range(6):
        require(Hf[i] == tau*f[i], 'exact eigen-equation at state '+str(i))
    require(tau < F(3, 4), 'slow eigenvalue below certified second rate')
    A = 2*sumf(conductances.values())
    fixed = {edge: c/A for edge, c in conductances.items()}
    require(2*sumf(fixed.values()) == 1, 'exact fixed activity')
    require(all(c <= 12*min(pi[i], pi[j]) for (i, j), c in fixed.items()),
            'fixed nu=12 physical Arrhenius caps')
    ratio_lower = F(3, 4)/tau
    require(ratio_lower >= 7500, 'certified spectral separation')
    return {
        'rational_parameter_q': str(q), 's_exact': str(s),
        's_decimal': float(s), 'pi': list(map(str, pi)), 'p': list(map(str, p)),
        'balanced_cut': [0, 4], 'M': list(map(str, M)),
        'K': [list(map(str, row)) for row in K],
        'primal_resistance': list(map(str, r)),
        'cost_lower_exact': str(lower), 'cost_upper_exact': str(upper),
        's_times_cost_lower': float(s*lower),
        's_times_cost_upper': float(s*upper),
        'enclosure_relative_width': float((upper-lower)/lower),
        'fixed_activity': 1, 'attempt_frequency': 12,
        'time_parameter_tau_exact': str(tau),
        'certified_spectral_ratio_lower': str(ratio_lower),
        'fixed_activity_conductances': {str(e): str(c) for e, c in fixed.items()},
        'exact_finite_certificates_passed': True,
    }


def check_endpoint():
    w = [F(3, 5), F(6, 5), F(5, 17), F(20, 17), F(15, 13), F(3, 13)]
    Z = sumf(w)
    pi = [x/Z for x in w]
    delta = [x*(x-1)/Z for x in w]
    require(Z == F(5144, 1105), 'endpoint normalization constant')
    mplus = sumf(pi[:4]); mminus = sumf(pi[4:])
    coeff = [delta[1]*pi[1]/mplus, delta[3]*pi[3]/mplus,
             -delta[5]*pi[5]/mminus]
    expected = [F(33813, 1787540), F(24375, 1519409), F(425, 66872)]
    require(coeff == expected, 'endpoint exact critical coefficients')
    intervals = [sqrt_interval(a, 30) for a in coeff]
    clo = F(18, 5)*sumf(x[0] for x in intervals)**2
    chi = F(18, 5)*sumf(x[1] for x in intervals)**2
    # The additional balanced endpoint cut has internal signs +,0,-,-.
    B = component(EDGES, 2, (0, 2))
    require(B == {2, 3} and sumf(delta[i] for i in B) == 0,
            'additional endpoint balanced cut')
    require(delta[1] > 0 and delta[5] < 0 and -delta[3] < 0,
            'endpoint alternate cut positive cone has both signs')
    return {'C_th_lower_exact': str(clo), 'C_th_upper_exact': str(chi),
            'C_th_decimal': float((clo+chi)/2),
            'inverse_C_th_decimal': float(2/(clo+chi)),
            'endpoint_additional_feasible_cut': [0, 2]}


def main():
    cases = [run_one(k) for k in [3, 4, 5, 6, 7]]
    endpoint = check_endpoint()
    record = {
        'status': 'pass', 'arithmetic': 'fractions.Fraction and integer isqrt',
        'assertions': CHECKS, 'cases': cases, 'endpoint': endpoint,
        'scope': 'Exact finite certificates for the explicit thermal family, convex primal/lower enclosures and exact inverse eigenvectors. Universal claims are proved in Section 24, not inferred from these checks.',
        'sdp_solver_used': False, 'lean_used': False,
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    OUT.write_text(json.dumps(record, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps({'status': 'pass', 'assertions': CHECKS,
                     'cases': [{k: d[k] for k in ['s_decimal','s_times_cost_lower',
                                's_times_cost_upper','enclosure_relative_width']}
                               for d in cases], 'endpoint': endpoint,
                     'output': str(OUT)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
