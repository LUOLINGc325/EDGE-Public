#!/usr/bin/env python3
"""Exact algebra and a rational finite-scenario false-acceptance certificate.

Run from the case directory: python3 code/verify_exact.py
These finite checks supplement, and do not replace, the analytic proofs.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import sympy as S

ROOT = Path(__file__).resolve().parents[1]
checks = []


def zero(name, expression):
    assert S.factor(expression) == 0, name
    checks.append(name)


def yes(name, value):
    assert value, name
    checks.append(name)


r, g, al, be, a, b, p, q = S.symbols('r g alpha beta a b p q', positive=True)
D = r*al*be+r*(al+be)*g-g*g*(r-1)**2/4
Q = S.Matrix([[al+g, -g*(1+r)/2], [-g*(1+r)/2, r*(be+g)]])
v = Q.inv()*S.Matrix([a, r*b])/2
h = (S.Matrix([a, r*b]).T*v)[0]/2
support = r*((be+g)*a*a+g*(1+r)*a*b+r*(al+g)*b*b)/(4*D)
kappa = al*b-be*a
g1 = 2*r*kappa/((r-1)*(a+r*b))
g2 = 2*(be*a-al*b*r)/((r-1)*(a+b))
zero('general_support', h-support)
zero('general_support_derivative', S.diff(h, g)+(v[0]-v[1])*(v[0]-r*v[1]))
zero('equal_voltage_branch', h.subs(g, g1)-(a+r*b)**2/(4*(al+be*r)))
zero('weighted_voltage_branch', h.subs(g, g2)-r*(a+b)**2/(4*(al*r+be)))
zero('g1_strict_derivative_numerator', S.diff(g1, r)+2*kappa*(a+b*r*r)/((r-1)**2*(a+b*r)**2))
zero('g2_strict_derivative', S.diff(g2, r)-2*kappa/((a+b)*(1-r)**2))
c = b*b-4*be*q
e = 2*a*b-4*(al*q+be*p)
f = a*a-4*al*p
zero('conic_discriminant', e*e-4*c*f-16*((al*q-be*p)**2+kappa*(b*p-a*q)))
E = r*((be+g)*a*a+g*(1+r)*a*b+r*(al+g)*b*b)-4*(p+r*q)*D
coeffs = [g*g*q,
          (al+g)*b*b+g*a*b-4*q*(al*be+(al+be)*g)+g*g*(p-2*q),
          (be+g)*a*a+g*a*b-4*p*(al*be+(al+be)*g)+g*g*(q-2*p),
          g*g*p]
zero('endpoint_cubic_coefficients', E-sum(x*r**(3-i) for i, x in enumerate(coeffs)))

u,w,d,z,t,step = S.symbols('u w d z t step', real=True)
x,y = u-w,u+w
P1 = x*((1-d)-(1+g)*x+g*y)
P2 = y*((1+d)-(1+g)*y+g*x)
zero('contrast_sum', P1+P2-(2*u*(1-u)+2*d*w-2*(1+2*g)*w*w))
zero('contrast_difference', P2-P1-(2*d*u+2*w*(1-2*(1+g)*u)))
A0=t+g*(1+t)
B0=2*(1+g)
L=-t+d*d/A0
K=1+d*d*B0/(A0*(A0+B0*step))+(1+2*g)*d*d/(A0+B0*step)**2
eta=-t*step-step*step+d*d*step/(A0+B0*step)-(1+2*g)*d*d*step*step/(A0+B0*step)**2
zero('contrast_exact_ray_identity', eta-(L*step-K*step*step))
yes('contrast_voltage_sum_exclusion', F(255,512)>F(131,288))
yes('contrast_denominator', F(461,512)>F(9,10))
yes('contrast_quadratic_coefficient', 1+F(5,12)+F(125,324)==F(146,81)<2)
yes('contrast_voltage_positive', F(495,1024)>F(85,18432))


def power(gv, xv, yv):
    return (xv*(1-(1+gv)*xv+gv*yv), yv*(F(3,2)-(1+gv)*yv+gv*xv))


z0=F(11,16)
active=F(3,11)
p0=power(active,z0,z0)
increment=F(1,200000)
target=tuple(x+increment for x in p0)
certificates=[]
for gv in [F(4,21),F(1,2)]:
    A=1-2*z0;B=F(3,2)-2*z0
    determinant=A*B-z0*gv*(A+B)
    direction=((B-2*z0*gv)/determinant,(A-2*z0*gv)/determinant)
    radius=(gv-active)**2/F(400)
    witness=tuple(z0+radius*x for x in direction)
    actual=power(gv,*witness)
    yes('endpoint_positive_voltage_'+str(gv),min(witness)>0)
    yes('endpoint_supersolution_'+str(gv),all(x>=y for x,y in zip(actual,target)))
    yes('endpoint_increment_bound_'+str(gv),increment<=(gv-active)**2/F(800))
    certificates.append({'conductance':str(gv),'positive_supersolution':list(map(str,witness)),
                         'delivered_power':list(map(str,actual)),
                         'componentwise_slack':list(map(str,[x-y for x,y in zip(actual,target)]))})
rr=F(3)
yes('active_support_violated',target[0]+rr*target[1]-(p0[0]+rr*p0[1])==F(1,50000))
conic=4*(target[1]-target[0])**2+3*target[0]-2*target[1]
yes('extra_conic_violated',conic==increment>0)
cv=F(9,4)-4*target[1]
ev=3-4*sum(target)
rv=-ev/(2*cv)
yes('extra_conic_branch_active',cv>0 and 2<rv<4)

result={'status':'passed','exact_checks':len(checks),'checks':checks,
        'symbolic_engine':S.__version__,
        'rational_counterexample':{'sources':['1','3/2'],'source_line_conductances':['1','1'],
         'uncertain_interval':['4/21','1/2'],'baseline_z':str(z0),'active_missing_g':str(active),
         'baseline_power':list(map(str,p0)),'common_increment':str(increment),
         'target_power':list(map(str,target)),'endpoint_certificates':certificates,
         'violated_support_margin':'1/50000','violated_conic_margin':str(conic),
         'conic_vertex':str(rv)},
        'scope':'Exact finite algebraic checks and rational certificates; the manuscript supplies the universal proofs.',
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(ROOT/'results').mkdir(exist_ok=True)
(ROOT/'results'/'exact_verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':result['status'],'exact_checks':len(checks),'output':'results/exact_verification.json'}))
