#!/usr/bin/env python3
"""Exact finite-measurement certificate, not a numerical spectral proof.

The density perturbation is (1+s^2)(q(t)-P4(t))/(a-b),
t=(a-s)/(a-b), q(t)=t^(-2/3)/3. A polynomial moment correction
matches normalization, the first two ordinary moments, and both
loaded-equilibrium kernels exactly. All checks below use rationals.
"""
from pathlib import Path
import json
import hashlib
import platform
import sympy as sp


def main():
    t = sp.Symbol('t', nonnegative=True)
    b, a = sp.Rational(3, 100), sp.Rational(17, 100)
    width = a - b
    s = a - width*t

    def q_integral(poly):
        return sp.factor(sum(coef / (3*power[0]+1)
                             for power, coef in sp.Poly(sp.expand(poly), t).terms()))

    legendre = [sp.legendre(n, 2*t-1) for n in range(5)]
    coeffs = [sp.factor((2*n+1)*q_integral(legendre[n])) for n in range(5)]
    polynomial = sp.expand(sum(c*p for c,p in zip(coeffs,legendre)))
    checks=[]
    for k in range(5):
        rhs=sp.integrate(sp.expand(t**k*polynomial),(t,0,1))
        lhs=sp.Rational(1,3*k+1)
        assert sp.simplify(lhs-rhs)==0
        checks.append({'name':f'power_moment_t_{k}', 'exact_residual':'0'})

    # Multiplying the five measurement kernels by (1+s^2)
    # produces polynomials of degrees at most four.
    measurements={'mass':1+s*s, 'mean_s':s*(1+s*s),
                  'second_moment_s':s*s*(1+s*s),
                  'equilibrium_J0':sp.Integer(1), 'equilibrium_J1':s}
    for name,poly in measurements.items():
        residue=q_integral(poly)-sp.integrate(sp.expand(poly*polynomial),(t,0,1))
        assert sp.factor(residue)==0
        checks.append({'name':name,'exact_residual':'0'})

    # On [0,1], Bernstein basis terms are nonnegative and sum to one.
    power_coeff=[sp.expand(polynomial).coeff(t,j) for j in range(5)]
    bernstein=[sp.factor(sum(power_coeff[j]*sp.binomial(k,j)/sp.binomial(4,j)
                             for j in range(k+1))) for k in range(5)]
    recon=sp.expand(sum(bernstein[k]*sp.binomial(4,k)*t**k*(1-t)**(4-k)
                        for k in range(5)))
    assert sp.expand(recon-polynomial)==0
    bound=max(abs(v) for v in bernstein)
    eta=sp.Rational(1,1000)
    relative_lower=sp.factor(1-eta*(1+a*a)*bound)
    assert relative_lower>sp.Rational(1,2)
    tv_upper=sp.factor(eta*(1+a*a)*(1+bound)/2)
    result={
        'scope':'Exact rational finite-measurement construction only; no spectral roots computed',
        'density_definition':'rho_eta(s)=[1+eta*(1+s^2)*(t^(-2/3)/3-P4(t))]/(a-b), t=(a-s)/(a-b)',
        'a':str(a),'b':str(b),'eta':str(eta),'beta':'2/3',
        'moment_correction_coefficients_shifted_legendre':[str(v) for v in coeffs],
        'P4_expanded':str(polynomial),'P4_bernstein_coefficients':[str(v) for v in bernstein],
        'P4_absolute_upper_bound':str(bound),
        'rho_over_rho0_lower_bound':str(relative_lower),
        'total_variation_upper_bound':str(tv_upper),
        'predicted_fixed_density_exponent_from_theorem_6_1':'3/5',
        'checks':checks+[{'name':'Bernstein_reconstruction','exact_residual':'0'},
                         {'name':'density_positive_lower_bound_gt_one_half','passed':True}],
        'python':platform.python_version(),'sympy':sp.__version__,
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'not_interval_spectrum_certificate':True,
    }
    output=Path(__file__).resolve().parents[1]/'results/exact_measurement_certificate.json'
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
