"""Independent finite polynomial checks for the integrated development audit.
No numerical sampling is used; no Lean verification is claimed.
"""
import json
import sympy as S
s,v,u=S.symbols('s v u')
checks=[]
def check(name, expression):
    assert S.cancel(expression)==0, name
    checks.append(name)
W=-10*s*u**2-S.Rational(45,8)*u/s+5*u/s**2-S.Rational(45,32)/s**3+S.Rational(45,8)/s**4-4/s**5
vu=S.Rational(2,3)*u*s**4+s**2/2-S.Rational(2,3)*s
A=2*s**4-2*s**3-11*s**2*v+16*s*v+8*v**2
B=4*s**5-4*s**4-25*s**3*v+23*s**2*v+34*s*v**2-24*v**2
check('fiber_first_derivative',S.diff(W,s)+S.Rational(45,16)*A.subs(v,vu)/s**8)
check('fiber_second_derivative',8*s**7*S.diff(W,s,2)-(u*s**3*(240-90*s)-135*s*s+900*s-960))
check('exact_resultant',S.resultant(A,B,s)-10368*v**7*(49*v**3-1888*v**2+9408*v+8192))
P=[None,s,s*s-2*v,s**3-3*s*v,s**4-4*s*s*v+2*v*v]
c=[S.binomial(2*k,k)/4**k for k in range(4)]
H=[S.expand(sum(c[l]*c[k-l]*P[l+1]*P[k-l+1] for l in range(k+1))) for k in range(4)]
h=[S.expand((H[k]-(H[k-1] if k else 0))/c[k]) for k in range(4)]
check('A_from_moment_residual',3*(h[2]-s*h[1]+v*h[0])-A)
check('B_from_moment_residual',S.Rational(15,2)*(h[3]-s*h[2]+v*h[1])-B)
s0=S.Rational(4961,8386);u0=S.Rational(371333560129,122097755681)
check('fold_zero_first_derivative',S.diff(W,s).subs({s:s0,u:u0}))
check('fold_exact_curvature',S.diff(W,s,2).subs({s:s0,u:u0})-S.Rational(-130239465156941118362347542390,73957903095934689325628321))
print(json.dumps({'kind':'independent_exact_development_checks','checks':checks,'passed':len(checks),'lean_verification':False},indent=2))
