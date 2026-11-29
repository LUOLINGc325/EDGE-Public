#!/usr/bin/env python3
"""Recompute exact finite certificates; numerical values are explicitly labelled.

Run from the continuation directory: python3 code/verify_baseline.py
This program is not a Lean proof or a proof of any universal theorem.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.optimize import linprog

ROOT = Path(__file__).resolve().parents[1]
R = sp.Rational


def serialize(x):
    if isinstance(x, sp.MatrixBase):
        return [[str(x[i, j]) for j in range(x.cols)] for i in range(x.rows)]
    if isinstance(x, (list, tuple)):
        return [serialize(z) for z in x]
    if isinstance(x, dict):
        return {str(k): serialize(v) for k, v in x.items()}
    if isinstance(x, sp.Basic):
        return str(x)
    return x


def construct(roots, bath_root):
    z = sp.symbols('z')
    n = len(roots) + 1
    polynomial = sp.Poly(sp.prod(z-r for r in roots), z)
    coefficients = [polynomial.nth(i) for i in range(n)]
    order = sorted(range(n), key=lambda i: coefficients[i])
    f = sp.Matrix([coefficients[i] for i in order])
    w = sp.Matrix([bath_root**i for i in order])
    pi = w / sum(w)
    c = sp.Matrix([
        sp.factor(-sum(pi[j]*f[j] for j in range(i+1))/(f[i+1]-f[i]))
        for i in range(n-1)
    ])
    L = sp.zeros(n)
    for i in range(n-1):
        L[i, i+1] = c[i]/pi[i]
        L[i+1, i] = c[i]/pi[i+1]
    for i in range(n):
        L[i, i] = -sum(L[i, j] for j in range(n))
    return polynomial, order, f, pi, c, L


def main():
    checks = []

    def check(name, condition, scope):
        condition = bool(condition)
        checks.append({'name': name, 'pass': condition, 'scope': scope})
        if not condition:
            raise AssertionError(name)

    roots = [R(1, 2), R(1, 4), R(1, 8), R(1, 16)]
    P, order, f, pi, c, L = construct(roots, R(1, 4))
    n = L.rows
    check('exact polynomial factorization',
          sp.factor(P.as_expr()) == (2*P.gens[0]-1)*(4*P.gens[0]-1)*(8*P.gens[0]-1)*(16*P.gens[0]-1)/1024,
          'five-state rational example')
    check('exact single-valley energy order', order == [3, 1, 0, 2, 4], 'five-state example')
    check('positive edge conductances', all(x > 0 for x in c), 'exact rational comparisons')
    check('strictly increasing target eigenfunction', all(f[i+1] > f[i] for i in range(n-1)), 'exact rational comparisons')
    check('zero row sums', L*sp.ones(n, 1) == sp.zeros(n, 1), 'exact matrix identity')
    check('detailed balance', sp.diag(*pi)*L == L.T*sp.diag(*pi), 'exact matrix identity')
    check('stationarity', L.T*pi == sp.zeros(n, 1), 'exact matrix identity')
    check('zero bath projection', (pi.T*f)[0] == 0, 'exact rational identity')
    check('target eigenpair at lambda=1', L*f == -f, 'exact matrix identity')
    check('all prescribed projections exactly zero',
          all(sum(r**order[i]*f[i] for i in range(n)) == 0 for r in roots),
          'four rational polynomial roots including the bath')
    check('no multiple polynomial roots', sp.gcd(P, P.diff()).degree() == 0, 'exact polynomial gcd')
    x = P.gens[0]
    expected_char = x*(x-1)*(268119*x**3-1742293*x**2+3257728*x-1816320)/268119
    check('characteristic polynomial', sp.expand((-L).charpoly(x).as_expr()-expected_char) == 0, 'exact rational polynomial')

    # A second exact polynomial example tests nonconsecutive and repeated roots.
    other_roots = [R(1, 5), R(1, 20), R(1, 20), R(1, 100), R(1, 1000)]
    P2, order2, f2, pi2, c2, L2 = construct(other_roots, R(1, 5))
    check('repeated-root example eigenpair', L2*f2 == -f2, 'six-state rational example; only an algebraic diagnostic')
    check('repeated-root multiplicity', P2.eval(R(1, 20)) == 0 and P2.diff().eval(R(1, 20)) == 0 and P2.diff().diff().eval(R(1, 20)) != 0,
          'exact multiplicity two at one target; not a claim of robust multiplicity')

    # Second-round identities. Slopes and thermal rows are computed separately
    # from the completion routine, then checked against its exact output.
    cumulative = [sum(pi[j] for j in range(i+1)) for i in range(n-1)]
    G = sp.Matrix(n-1, n-1, lambda i, j:
                  cumulative[min(i, j)]*(1-cumulative[max(i, j)]))
    d_raw = sp.Matrix([f[i+1]-f[i] for i in range(n-1)])
    d = d_raw/sum(d_raw)
    target_roots = [R(1, 2), R(1, 8), R(1, 16)]
    H = sp.Matrix([[cumulative[i]-sum(r**order[j] for j in range(i+1))/sum(r**j for j in range(n))
                    for i in range(n-1)] for r in target_roots])
    check('Green-coordinate identity', G*d == sp.diag(*c)*d, 'exact five-state identity at gap one')
    check('Green matrix positive definite', all(G[:j, :j].det() > 0 for j in range(1, n)), 'exact Sylvester certificate for this matrix')
    check('thermal constraints annihilate slopes', H*d == sp.zeros(3, 1), 'exact three-target constraints')
    check('thermal constraint rank', H.rank() == 3, 'exact rank: one-dimensional kinetic ray in this example')
    check('normalized slope vector', d == sp.Matrix([R(15,32), R(1,64), R(9,64), R(3,8)]), 'exact rational vector')
    directed = [L[i,j] for i in range(n) for j in range(n) if i != j and L[i,j] != 0]
    maximum_rate, minimum_rate = max(directed), min(directed)
    b = sp.Matrix([min(pi[i], pi[i+1]) for i in range(n-1)])
    ratios = [sp.factor(b[i]*d[i]/(G*d)[i]) for i in range(n-1)]
    optimum = min(ratios)
    check('unit-ceiling optimum', optimum == R(31,90), 'exact value on the uniquely feasible slope ray')
    check('maximum base directed rate', maximum_rate == R(90,31), 'exact rate bound')
    check('minimum base directed rate', minimum_rate == R(2,31), 'exact rate bound')
    check('sharp rate-floor threshold', minimum_rate/maximum_rate == R(1,45), 'exact endpoint ratio')
    check('optimal rates fit unit ceilings', all(0 < optimum*x <= 1 for x in directed), 'exact inequalities at the optimum')
    check('strictly excessive gap infeasible on the unique ray',
          any((R(31,90)+R(1,1000))*c[i] > b[i] for i in range(n-1)),
          'exact counter-certificate using independently checked rank three')

    # A separate monotone energy order produces a same-sign row, an exact
    # separation witness independent of the constructive example.
    ordered_pi = sp.Matrix([R(1,4)**i for i in range(n)])
    ordered_pi /= sum(ordered_pi)
    cold = sp.Matrix([R(1,8)**i for i in range(n)])
    cold /= sum(cold)
    no_go_row = sp.Matrix([sum(ordered_pi[:i+1])-sum(cold[:i+1]) for i in range(n-1)])
    check('monotone-energy impossibility witness', all(v < 0 for v in no_go_row), 'exact strictly negative thermal row')

    # Check derivative formulas symbolically in z=exp(-beta), independently of
    # the finite-difference and eigenvalue calculations used for illustrations.
    z = P.gens[0]
    Z = sum(z**i for i in range(n))
    M = P.as_expr()/Z
    probs = [z**i/Z for i in order]
    energy_mean = sum(probs[i]*order[i] for i in range(n))
    first_from_cov = -(sum(probs[i]*f[i]*order[i] for i in range(n))-M*energy_mean)
    second_from_moments = sum(probs[i]*(f[i]-M)*(order[i]-energy_mean)**2 for i in range(n))
    check('Gibbs first derivative identity', sp.factor(-z*sp.diff(M,z)-first_from_cov) == 0, 'exact rational function identity')
    check('Gibbs second derivative identity', sp.factor(z*sp.diff(M,z)+z*z*sp.diff(M,z,2)-second_from_moments) == 0, 'exact rational function identity')
    derivative_slopes = [sp.factor((-z*sp.diff(M,z)).subs(z,r)) for r in target_roots]
    check('all target derivative slopes nonzero', all(t != 0 for t in derivative_slopes), 'exact simple-root sensitivity')
    V = (f.T*sp.diag(*pi)*f)[0]

    # LP and spectral checks are numerical diagnostics, not exact certificates.
    gf, hf, bf = np.array(G,dtype=float), np.array(H,dtype=float), np.array(b,dtype=float).reshape(-1)
    numerical_lp = []
    for gap, expected in [(0.2,True),(float(R(31,90)),True),(0.35,False),(0.5,False)]:
        answer = linprog(np.zeros(n-1), A_ub=gap*gf-np.diag(bf), b_ub=np.zeros(n-1),
                         A_eq=np.vstack([hf,np.ones(n-1)]), b_eq=np.array([0.,0.,0.,1.]),
                         bounds=[(0,None)]*(n-1), method='highs')
        numerical_lp.append({'gap':gap,'feasible':bool(answer.success),'expected':expected,'status':int(answer.status)})
        if bool(answer.success) != expected:
            raise AssertionError('Numerical LP diagnostic disagrees with exact frontier')

    # Evaluate the symmetric representative for informative numerical eigenvalues.
    pi_float = np.array(pi, dtype=float).reshape(-1)
    L_float = np.array(L, dtype=float)
    sym = -np.sqrt(pi_float)[:, None]*L_float/np.sqrt(pi_float)[None, :]
    ev = np.linalg.eigvalsh(sym)

    payload = {
        'verification_kind': 'finite exact certificates and labelled floating-point diagnostics',
        'universal_theorems_proved_by': 'written arguments, subject to independent review',
        'lean_executed': False,
        'checks': checks,
        'exact_checks_passed': len(checks),
        'numerical_lp_diagnostics': numerical_lp,
        'example': {
            'bath_inverse_temperature': '2*log(2)',
            'target_inverse_temperatures': ['log(2)', '3*log(2)', '4*log(2)'],
            'polynomial': P.as_expr(), 'energy_order': order, 'pi': pi,
            'slow_function': f, 'conductances': c, 'generator': L,
            'characteristic_polynomial': sp.factor(expected_char),
            'approximate_decay_rates': ev.tolist(),
            'floating_symmetric_residual': float(np.max(np.abs(sym-sym.T))),
            'Green_matrix': G, 'thermal_constraint_matrix': H, 'normalized_slopes': d,
            'unit_rate_ceiling_optimal_gap': optimum,
            'largest_feasible_common_rate_floor': minimum_rate/maximum_rate,
            'unnormalized_target_derivatives': derivative_slopes,
            'bath_slow_function_variance': V,
            'monotone_energy_infeasibility_row': no_go_row,
        },
    }
    out = ROOT/'results'
    out.mkdir(exist_ok=True)
    (out/'baseline_rerun.json').write_text(json.dumps(serialize(payload), indent=2, ensure_ascii=False)+'\n')
    print(json.dumps({'exact_checks_passed': len(checks), 'approximate_decay_rates': ev.tolist(), 'lean_executed': False}))


if __name__ == '__main__':
    main()
