"""Actual finite FIR constructions with rational nonvanishing/budget bounds.

The coefficients of P are rational. The FIR is the finite polynomial
sum_{j=0}^K P(z)^j/j!. No floating root finder certifies nonvanishing:
the exact rational relative Taylor-tail bound is strictly below one.
Frequency grids only diagnose rate convergence and reconstruction.
"""
from fractions import Fraction
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

from check_resource_frontier import constant_weight_param, point_minimizer


def make_case(budget: Fraction, order: int, delay: int) -> dict:
    target_b = float(budget)
    multiplier = brentq(
        lambda lam: constant_weight_param(lam)['b'] - target_b,
        0.005, 100.0, xtol=2e-12,
    )
    exact_value_formula = constant_weight_param(multiplier)['V']
    points = 16384
    omega = -math.pi + (np.arange(points) + 0.5)*2*math.pi/points
    wrapped = (omega + math.pi/2) % math.pi - math.pi/2
    theta = np.array([math.copysign(point_minimizer(abs(x), 1, multiplier), x)
                      for x in wrapped])
    theta *= 0.97
    sine_coefficients = [Fraction(int(round(
        2*float(np.mean(theta*np.sin(j*omega)))*10**12)), 10**12)
        for j in range(1, order+1)]
    # The analytic polynomial is P(z)=-sum_j sine_j z^(delay*j).
    radius = sum(abs(x) for x in sine_coefficients)
    squared_phase_norm = sum(x*x for x in sine_coefficients)/2
    exponent_upper = (2*radius.numerator + radius.denominator-1)//radius.denominator
    exp_upper = Fraction(3**exponent_upper)
    truncation = 0
    while True:
        relative_tail = exp_upper*radius**(truncation+1)/math.factorial(truncation+1)
        if relative_tail < Fraction(1,10**10):
            break
        truncation += 1
    log_error_upper = relative_tail/(1-relative_tail)
    assert relative_tail < 1
    assert budget > log_error_upper
    assert squared_phase_norm < (budget-log_error_upper)**2
    p = np.zeros(points, dtype=complex)
    for j,coef in enumerate(sine_coefficients, 1):
        p -= float(coef)*np.exp(-1j*delay*j*omega)
    h = np.ones(points, dtype=complex)
    term = np.ones(points, dtype=complex)
    for j in range(1,truncation+1):
        term *= p/j
        h += term
    relative_error = h*np.exp(-p)-1
    assert np.max(np.abs(relative_error)) < float(relative_tail)*1.05+2e-14
    # A normalized branch comes from log h=P+log(h exp(-P)).
    normalized_log = p + np.log1p(relative_error)
    phase = normalized_log.imag
    log_gain = normalized_log.real
    gain_norm = float(np.sqrt(np.mean((log_gain-np.mean(log_gain))**2)))
    phase_norm = float(np.sqrt(np.mean(phase**2)))
    assert gain_norm <= target_b+1e-10
    rate_factor_free = float(np.mean(np.sin(delay*omega-phase)**2))
    assert rate_factor_free >= exact_value_formula-2e-7
    rho = 0.5
    max_reconstruction = 0.0
    max_rate_identity = 0.0
    for idx in np.linspace(0,points-1,257,dtype=int):
        s = np.array([[1,rho*np.exp(1j*delay*omega[idx])],
                      [rho*np.exp(-1j*delay*omega[idx]),1]])
        response = np.diag([h[idx],1])
        inverse = np.diag([1/h[idx],1])
        source = inverse@s@inverse.conj().T
        restored = response@source@response.conj().T
        max_reconstruction = max(max_reconstruction,float(np.max(abs(restored-s))))
        direct = 0.5*(np.trace(np.linalg.solve(source.T,source)).real-2)
        formula = 2*rho*rho/(1-rho*rho)*math.sin(delay*omega[idx]-phase[idx])**2
        max_rate_identity = max(max_rate_identity,abs(direct-formula))
    assert max_reconstruction < 1e-11
    assert max_rate_identity < 1e-10
    return {
        'budget_rational':str(budget),
        'delay':delay,
        'analytic_polynomial_sine_coefficients_rational':[str(x) for x in sine_coefficients],
        'analytic_polynomial_degree_bound':order*delay,
        'exponential_taylor_order':truncation,
        'fir_degree_bound':order*delay*truncation,
        'sum_absolute_coefficients_rational':str(radius),
        'exact_squared_target_phase_norm':str(squared_phase_norm),
        'relative_tail_bound_rational':str(relative_tail),
        'exact_nonvanishing_bound_passed':True,
        'exact_budget_upper_bound_passed':True,
        'nonvanishing_reason':'|h/exp(P)-1| <= 3^ceil(2R) R^(K+1)/(K+1)! < 1 on closed disc',
        'budget_reason':'||Im log h||_2 <= sqrt(sum sine_j^2/2)+delta/(1-delta) < rational budget',
        'grid_points':points,
        'gain_ripple_grid':gain_norm,
        'normalized_phase_rms_grid':phase_norm,
        'gain_phase_parseval_grid_error':abs(gain_norm-phase_norm),
        'grid_loss':rate_factor_free,
        'exact_variational_formula_numerically_evaluated':exact_value_formula,
        'loss_excess_grid':rate_factor_free-exact_value_formula,
        'reconstruction_max_error':max_reconstruction,
        'direct_inverse_transpose_rate_max_error':max_rate_identity,
    }


def main():
    rows=[make_case(b,order,k) for b,order in
          [(Fraction(1,4),24),(Fraction(1,2),64),(Fraction(3,4),160)]
          for k in [1,3]]
    result={
        'scope':'Six actual finite polynomial response pairs. Exact rational tail and resource bounds; finite numerical rate/reconstruction diagnostics.',
        'all_passed':True,'cases':rows,
        'universal_proof':'Separate written proof; these finite checks do not establish the general theorems.',
        'lean_compilations':0,
    }
    output=Path(__file__).with_name('fir_realization_diagnostics.json')
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'cases':len(rows),'all_passed':True,
                      'max_rate_identity_error':max(x['direct_inverse_transpose_rate_max_error'] for x in rows),
                      'budgets':[{'b':x['budget_rational'],'delay':x['delay'],
                                  'degree':x['fir_degree_bound'],'loss_excess':x['loss_excess_grid']} for x in rows]},indent=2))


if __name__=='__main__':
    main()
