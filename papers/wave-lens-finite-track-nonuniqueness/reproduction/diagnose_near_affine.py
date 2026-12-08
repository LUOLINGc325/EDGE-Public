"""Finite symbolic/numerical checks; not a proof or a rigorous interval certificate."""
from pathlib import Path
import json
import sympy as S
import mpmath as mp

eps, beta, b1, b2, phi, u = S.symbols('eps beta b1 b2 phi u', real=True, nonzero=True)

def E(b):
    return (S.exp(-S.I*eps*b*(phi+u))-S.exp(-S.I*eps*b*phi))/(-S.I*eps*b)

checks = {}
checks['scalar_E_first_derivative'] = S.simplify(S.diff(E(beta),u)-S.exp(-S.I*eps*beta*(phi+u))) == 0
checks['scalar_E_second_derivative'] = S.simplify(S.diff(E(beta),u,2)+S.I*eps*beta*S.exp(-S.I*eps*beta*(phi+u))) == 0
e_series = S.series(E(beta),eps,0,3).removeO().expand()
checks['E_removable_value'] = S.simplify(e_series.subs(eps,0)-u) == 0
checks['E_first_epsilon_coefficient'] = S.simplify(e_series.coeff(eps,1)+S.I*beta*(phi*u+u**2/2)) == 0
c_series = S.series((E(b2)-E(b1))/(-S.I*eps*(b2-b1)),eps,0,2).removeO().expand()
checks['C_removable_value'] = S.simplify(c_series.subs(eps,0)-(phi*u+u**2/2)) == 0
checks['C_limiting_first_derivative'] = S.simplify(S.diff(c_series.subs(eps,0),u)-(phi+u)) == 0
checks['C_limiting_second_derivative'] = S.simplify(S.diff(c_series.subs(eps,0),u,2)-1) == 0

R,x,y,bb,ee = S.symbols('R x y bb ee', real=True)
RR=(x*x+y*y)/2
pot=bb*RR+ee*RR**2
checks['quadratic_core_laplacian'] = S.simplify(S.diff(pot,x,2)+S.diff(pot,y,2)-(2*bb+8*ee*RR)) == 0

r1,r2=S.Rational(3,4),S.Rational(1,2)
lam1,lam2=S.Rational(4,3),S.Integer(4)
mphi=S.Rational(23,32)
Eraw=r1*r1+ r2*r2/2
cJ=mphi*(lam2-lam1)/2
checks['explicit_raw_noise_constant_33_over_46'] = S.simplify(Eraw/cJ-S.Rational(33,46)) == 0
assert all(checks.values()), checks

mp.mp.dps=80
left,right=mp.mpf(1)/8,mp.mpf(7)/8
mid=(left+right)/2
half=(right-left)/2
def zeta(r):
    t=(r-mid)/half
    if abs(t)>=1:
        return mp.mpf(0)
    return mp.exp(1-1/(1-t*t))
def f(r):
    return [mp.cos(r),mp.sin(r),r*r*mp.cos(r),r*r*mp.sin(r)]
G=mp.matrix(4)
for p in range(4):
    for q in range(4):
        G[p,q]=mp.quad(lambda r:zeta(r)*f(r)[p]*f(r)[q],[left,mid,right])
Gi=G**-1
ev=mp.eigsy(G,eigvals_only=True)
assert ev[0]>0
duality=max(abs((G*Gi)[p,q]-(1 if p==q else 0)) for p in range(4) for q in range(4))
assert duality<mp.mpf('1e-65')
gram={
    'scope':'80-digit quadrature illustration only; positivity in the theorem is analytic',
    'annulus_R':[str(left),str(right)],
    'effective_frequencies':[1],
    'basis':['cos(R)','sin(R)','R^2 cos(R)','R^2 sin(R)'],
    'eigenvalues':[mp.nstr(v,25) for v in ev],
    'condition_number':mp.nstr(ev[3]/ev[0],25),
    'inverse_duality_max_residual':mp.nstr(duality,10),
}
report={'symbolic_checks':checks,'symbolic_checks_passed':len(checks),'gram_diagnostic':gram,
        'proof_status':'finite checks support algebra only; no formalization and no interval-certified numerical lower constant'}
out=Path(__file__).resolve().parent / 'near_affine_diagnostics.json'
out.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
