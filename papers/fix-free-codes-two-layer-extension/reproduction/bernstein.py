import sympy as s
from math import comb
from itertools import product
x,y,z=s.symbols("x y z")
u=(1+x)/2;t=x+(1-x)*y/2;w=u-t;h=t+w*z;D=h-x;cost=x*t*(2*u-t)-x*x/4
F=s.cancel((t*t*(h+w)*(4*w*(w+1-D)-D*(1-D))-4*w*cost)/(1-x))
G=s.cancel(t*t*(h+w)*(x+w*h)-h*cost)
def bern(poly):
 a=s.Poly(poly,x,y,z);d=a.degree_list();return [sum(coef*s.prod(s.Rational(comb(i,j),comb(k,j)) for i,j,k in zip(ij,indices,d)) for indices,coef in a.terms() if all(i>=j for i,j in zip(ij,indices))) for ij in product(*[range(l+1) for l in d])]
# A convenience wrapper enumerating all coefficients after affine restriction.
r=s.Rational(3,10)
for label,f in [('low',F.subs({x:r*x,y:r*y})),('large shift',G.subs(y,r+(1-r)*y)),('large x',G.subs(x,r+(1-r)*x))]:
 coefficients=bern(f)
 assert min(coefficients)>=0
 print(label,s.Poly(f,x,y,z).degree_list(), len(coefficients),min(coefficients))
