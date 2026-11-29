"""Recheck the displayed exact surface through Cartesian hemisphere monomials.
This does not call the manuscript response formulas, Legendre moments, or
verify_model.py. Integration returns the coefficient of pi exactly.
"""
from pathlib import Path
import sympy as S
import json, hashlib
root=Path(__file__).resolve().parents[1]
cert=json.loads((root/'results/model_certificates.json').read_text())['exact']['exact_positive_surface']
mu,u,v,z=S.symbols('mu u v z',real=True)
c=S.Rational(3,5);si=S.Rational(4,5);a=S.Rational(2,5);b=S.Rational(3,5)

def hemisphere_integral_over_pi(expr):
    """u=sqrt(1-mu²)cos(az), v=sqrt(1-mu²)sin(az), dΩ=dmu daz."""
    out=0
    for (p,q,r),coef in S.Poly(S.expand(expr),mu,u,v).terms():
        if q%2 or r%2:continue
        j=q//2;k=r//2
        angular=2*S.factorial(2*j)*S.factorial(2*k)/(4**(j+k)*S.factorial(j)*S.factorial(k)*S.factorial(j+k))
        radial=sum((-1)**h*S.binomial(j+k,h)/S.Rational(p+2*h+1) for h in range(j+k+1))
        out+=coef*angular*radial
    return S.factor(out)

nx=si*mu+c*v;nz=c*mu-si*v
columns=[]
for ell in [4,6,8]:
    deriv=S.diff(S.legendre(ell,z),z).subs(z,nz)
    h_phase0=-u*deriv
    h_quarter=-nx*deriv
    weight=mu*(a+b*mu)
    columns.append(S.Matrix([hemisphere_integral_over_pi(h_quarter*weight),hemisphere_integral_over_pi(h_phase0*u*weight),hemisphere_integral_over_pi(h_quarter*v*weight)]))
B=S.Matrix.hstack(*columns)
coefs=S.Matrix([S.Rational(cert['unnormalized_sine_coefficients'][str(l)]) for l in [4,6,8]])
observed=B*coefs
wanted=S.Matrix([0,S.Rational(4,5),S.Rational(8,25)])
assert observed==wanted,(observed,wanted)
budget=sum(abs(q)*sum(abs(t) for t in S.Poly(S.diff(S.legendre(l,z),z),z).all_coeffs()) for l,q in zip([4,6,8],coefs))
epsilon=S.Rational(cert['epsilon'])
assert budget==S.Rational(cert['coefficient_l1_bound'])
assert 1-epsilon*budget==S.Rational(4,5)
report={
 'method':'exact Cartesian monomial integration over observer hemisphere; no kernel response formulas imported',
 'model_certificate_sha256':hashlib.sha256((root/'results/model_certificates.json').read_bytes()).hexdigest(),
 'response_order':['flux at quarter phase','X first moment at phase zero','Y first moment at quarter phase'],
 'response_in_units_pi':[str(q) for q in observed],
 'normalized_centroid_before_epsilon':['cos(phi)','(2/5)sin(phi)'],
 'epsilon':str(epsilon),'global_intensity_lower_bound':'4/5','all_exact_checks_passed':True,
 'note':'This checks the displayed finite exact example; it does not prove the continuum theorem or validate the numerical least-squares examples as instances of the analytic jet construction.'
}
(root/'results/exact_physical_certificate.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
