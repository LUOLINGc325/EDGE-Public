#!/usr/bin/env python3
"""Exact algebra and rational isolation accompanying the written zero-phase proof.
The all-control theorem is proved in the manuscript, not by this finite program.
"""
import argparse
import json
from pathlib import Path
import sympy as s
x, alpha = s.symbols('x alpha')
m = (97 - 4*alpha)/240
L = m-x/2+alpha*x**4/12+(4-3*alpha)*x**6/30+(8*alpha-9)*x**8/240
N = 171+125*x+79*x**2+33*x**3-13*x**4-27*x**5-9*x**6
Q = 12+20*x+28*x**2+16*x**3-16*x**4-24*x**5-8*x**6
W = 4*x**9+24*x**8+112*x**7+392*x**6+960*x**5+1189*x**4+382*x**3-447*x**2-384*x-96
assert s.expand(240*((1+x)*L-m*(1-x)**2)-x*(1-x)**2*(N-alpha*Q)) == 0
assert s.expand(s.diff(N,x)*Q-N*s.diff(Q,x)-20*W) == 0
coefs=s.Poly(W,x).all_coeffs()
signs=[s.sign(v) for v in coefs if v]
changes=sum(a!=b for a,b in zip(signs,signs[1:]))
assert changes == 1 and W.subs(x,0)<0 and W.subs(x,1)>0
assert s.cancel((N/Q).subs(x,s.Rational(2,3)))<9
# The positive-polynomial inequalities in the manuscript use x^k <= x^j,
# for 0 <= x <= 1 and k >= j. Verify the exact residual decompositions.
Qlower=12+20*x-4*x**2
Qres=16*x**2*(1-x**2)+24*x**2*(1-x**3)+8*x**2*(1-x**4)-16*x**2*(1-x)
# A direct nonnegative decomposition avoids subtracting a remainder:
Qcert=(12+20*x-4*x**2)+32*x**2*(1-x)+16*x**3*(1-x)+24*x**3*(1-x**2)+8*x**3*(1-x**3)
assert s.expand(Q-Qcert)==0
Ncert=171+125*x+30*x**2+33*x**3+13*x**2*(1-x**2)+27*x**2*(1-x**3)+9*x**2*(1-x**4)
assert s.expand(N-Ncert)==0
lo=s.Rational(6809554393383161935,10**19)
hi=s.Rational(6809554393383161936,10**19)
assert W.subs(x,lo)<0<W.subs(x,hi)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def mul(a,b):
    z=[aa*bb for aa in a for bb in b]
    return (min(z),max(z))
def eval_interval(poly,interval):
    out=(s.S.Zero,s.S.Zero)
    for c in s.Poly(poly,x).all_coeffs():out=add(mul(out,interval),(c,c))
    return out
Ni=eval_interval(N,(lo,hi));Qi=eval_interval(Q,(lo,hi))
assert Qi[0]>0
Ri=(Ni[0]/Qi[1],Ni[1]/Qi[0])
alpha_lo=s.Rational(82312508747694,10**13)
alpha_hi=s.Rational(82312508747695,10**13)
assert alpha_lo<Ri[0]<Ri[1]<alpha_hi
# Explicit reference gradient at q0.
c=s.symbols('c', positive=True)
pref=8*c/(1+x)**3
U=x*(1+x)/(2*(1-x))
Z=2*c*(1-x)**2/(1+x)**2
Htail=c*(1-x)/(1+x)
W0=(1+2*x-x**2)/2
assert s.factor(pref*U+Htail-2*Z*W0/(1-x)**3+c)==0
assert s.simplify(s.integrate(pref*x,(x,0,1))-c)==0
out={
 'kind':'exact_zero_phase_algebra_and_root_isolation',
 'all_assertions_passed':True,
 'universal_optimality_proved_by_finite_check':False,
 'switching_factorization_verified':True,
 'ratio_derivative_verified':True,
 'denominator_positive_decomposition_verified':True,
 'numerator_positive_decomposition_verified':True,
 'descartes_positive_sign_changes':changes,
 'W_endpoint_signs':[int(s.sign(W.subs(x,0))),int(s.sign(W.subs(x,1)))],
 'critical_position_rational_interval':[str(lo),str(hi)],
 'critical_position_interval_decimals':[str(s.N(lo,24)),str(s.N(hi,24))],
 'critical_alpha_rational_interval':[str(alpha_lo),str(alpha_hi)],
 'critical_alpha_interval_decimals':[str(s.N(alpha_lo,24)),str(s.N(alpha_hi,24))],
 'reference_gradient_zero_verified':True,
 'reference_first_moment_verified':True,
 'dependencies':{'sympy':s.__version__}
}
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'))
path=parser.parse_args().output
path.parent.mkdir(parents=True,exist_ok=True)
path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
