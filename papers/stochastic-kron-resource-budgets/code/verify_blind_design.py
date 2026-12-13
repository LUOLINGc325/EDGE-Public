"""Exact rational proof certificate for the fixed 6%-regret resistor policy."""
from __future__ import annotations
import hashlib
import json
from math import comb
from pathlib import Path
import sympy as sp

y, a, t = sp.symbols('y a t')
x = sp.Rational(37,40)
K = sp.Rational(53,50)
p = 1-x*x
q = (1-x)*(1+3*x)
F = sp.expand(K*(1+x)*(a+q)*(a+1-y*y)-(1+y)*(a+p)*(a+(1-y)*(1+3*y)))
A,B,C = sp.Poly(F,a).all_coeffs()
assert sp.cancel(A-(2081-2000*y)/2000) == 0
assert sp.cancel(B-(9600000*y**3-3329600*y**2-10062000*y+4716293)/3200000) == 0
assert sp.cancel(C-693*(y-1)*(y+1)*(2000*y-2001)/3200000) == 0
D = sp.expand(4*A*C-B*B)
D_written = (-9*y**6+sp.Rational(6243,1000)*y**5
    +sp.Rational(64204439,4000000)*y**4-sp.Rational(9480369,800000)*y**3
    -sp.Rational(22051511783,3200000000)*y**2
    +sp.Rational(14675426883,2560000000)*y
    -sp.Rational(3774887610649,10240000000000))
assert sp.expand(D-D_written)==0


def bernstein(poly,left,right,degree):
    power=sp.Poly(sp.expand(poly.subs(y,left+(right-left)*t)),t)
    assert power.degree()<=degree
    coeff=[sp.factor(sum(power.nth(j)*sp.Rational(comb(k,j),comb(degree,j))
                   for j in range(k+1))) for k in range(degree+1)]
    rebuilt=sum(coeff[k]*comb(degree,k)*t**k*(1-t)**(degree-k) for k in range(degree+1))
    assert sp.expand(rebuilt-power.as_expr())==0
    return coeff


rows=[
 ('B', B, sp.Rational(0), sp.Rational(1,2), 3, sp.Rational(1,100)),
 ('B', B, sp.Rational(10,11), sp.Rational(1), 3, sp.Rational(1,200)),
 ('D', D, sp.Rational(1,2), sp.Rational(31,44), 6, sp.Rational(1,25)),
 ('D', D, sp.Rational(31,44), sp.Rational(71,88), 6, sp.Rational(1,5000)),
 ('D', D, sp.Rational(71,88), sp.Rational(577,704), 6, sp.Rational(1,200000)),
 ('D', D, sp.Rational(577,704), sp.Rational(293,352), 6, sp.Rational(1,20000)),
 ('D', D, sp.Rational(293,352), sp.Rational(151,176), 6, sp.Rational(1,2000)),
 ('D', D, sp.Rational(151,176), sp.Rational(10,11), 6, sp.Rational(1,400)),
]
cert=[]
for name,poly,left,right,degree,lower in rows:
    coefficients=bernstein(poly,left,right,degree)
    assert all(c>=lower for c in coefficients)
    cert.append({'polynomial':name,'left':str(left),'right':str(right),'degree':degree,
                 'claimed_coefficient_lower_bound':str(lower),
                 'actual_min_coefficient':str(min(coefficients)),
                 'coefficients':[str(c) for c in coefficients]})

assert A.subs(y,1)==sp.Rational(81,2000)
assert sp.Rational(160,151)<K
assert x+2*sp.Rational(3,80)==1
# Exact adjacency and coverage check for the middle discriminant intervals.
middle=[r for r in rows if r[0]=='D']
assert middle[0][2]==sp.Rational(1,2)
assert middle[-1][3]==sp.Rational(10,11)
assert all(middle[i][3]==middle[i+1][2] for i in range(len(middle)-1))

base=Path(__file__).resolve().parent
result={'status':'passed_exact_rational_certificate',
 'claim':'For all detunings and all stable physical two-node allocations, the fixed policy is within 53/50 of the optimum infimum.',
 'edge_fraction':'37/40','each_grounding_shunt_fraction':'3/80','competitive_upper_bound':'53/50',
 'zero_detuning_exact_ratio':'160/151',
 'scalar_polynomial_identities':4,
 'bernstein_intervals':len(cert),
 'positive_bernstein_coefficients':sum(len(c['coefficients']) for c in cert),
 'certificate':cert,
 'limitations':['Envelope covariance model, not by itself a finite-capacitance circuit guarantee.',
                'This is a feasible 6% policy, not a proof of the exact minimax blind constant.',
                'Exact rational polynomial certificate; no floating grid is used.'],
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(base/'BLIND_DESIGN_CERTIFICATE.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='certificate'},indent=2))
