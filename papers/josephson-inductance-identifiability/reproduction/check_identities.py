#!/usr/bin/env python3
"""Exact symbolic certificates for the algebra in the manuscript.

These checks verify finite identities, not analytic inversion, measure theory,
experimental validity, novelty, or Lean kernel acceptance.
"""
import json
import sympy as s

x,t,p,b,d,mu,A,C=s.symbols('x t p b d mu A C', positive=True)
R,S=s.symbols('R S', real=True)
L=x**5-5*p*x**2+10*p**2-5*p**2/x
U=-x**5/4+5*p*x**2/4+10*p**2-10*p**2/x
checks={}
def check(name, expr):
    assert s.factor(expr)==0, (name, s.factor(expr))
    checks[name]='exact_zero'

check('lower_boundary_derivative',s.diff(L,x)-5*(x**3-p)**2/x**2)
check('upper_boundary_derivative',s.diff(U,x)-5*(4*p-x**3)*(x**3+2*p)/(4*x**2))
check('boundary_gap',U-L-5*(x**3-p)*(4*p-x**3)/(4*x))
check('defect_factorization',L.subs(p,t**3)-(10*t**6-9*t**5)-(x-t)**3/x*(x**3+3*t*x**2+6*t**2*x+5*t**3))
r=-(1+b)**-3; q=(1-9*b)/(1+b)**6
m1=s.Rational(4,3)*(1+r)
m2=s.Rational(16,45)*(q+4+5*r)
check('pure_sine_apparent_variance',m2-m1**2+s.Rational(16,45)*b**3*(b**3+6*b**2+15*b+15)/(1+b)**6)
Q=4+3*(d+2)/(d**2+d+1)**2
check('thermal_Q',Q-((10-9*d)+4*d**6-5*d**3)/(d**3-1)**2)
check('thermal_Q_derivative',s.diff(Q,d)+9*(d**2+3*d+1)/(d**2+d+1)**3)
y,z,T=s.symbols('y z T',real=True)
expr=s.sin(y)/s.sqrt(1-T*s.sin(y/2)**2)
series=s.series(expr,y,0,7).removeO().expand()
expected=y+(T/8-s.Rational(1,6))*y**3+(3*T**2/s.Integer(128)-T/32+s.Rational(1,120))*y**5
check('single_channel_series',series-expected)
K=(1-T*z/2)/(1-T*z)**s.Rational(3,2)
check('sample_sensitivity',s.diff(T/s.sqrt(1-T*z),T)-K)
# Complete fifth-order composition, independent of the displayed inversion.
D,E,k=s.symbols('D E k')
inv=x*y-k*D*x**4*y**3+(3*k**2*D**2*x**7-k*E*x**6)*y**5
forward=inv/x+k*D*inv**3+k*E*inv**5
check('inverse_series_composition',s.series(forward,y,0,7).removeO()-y)
X=t*(1-3*mu/4)**(-s.Rational(1,3))
defect=(L.subs({p:t**3,x:X})-(10*t**6-9*t**5))
check('sharp_cubic_coefficient',s.limit(defect/mu**3,mu,0)-s.Rational(15,64)*t**5)
# Thermal two-point moment construction, with arbitrary moments in its domain.
v,w=s.symbols('v w')
lo=v/2; hi=2*w/v-v; denom=4*w-3*v*v
wlo=4*(w-v*v)/denom; whi=v*v/denom
check('thermal_weights_sum',wlo+whi-1)
check('thermal_first_moment',wlo*lo+whi*hi-v)
check('thermal_second_moment',wlo*lo**2+whi*hi**2-w)
print(json.dumps({'status':'passed','sympy_version':s.__version__,'identity_count':len(checks),'checks':checks,'scope':'Finite symbolic identities only; no Lean validation.'},indent=2))
