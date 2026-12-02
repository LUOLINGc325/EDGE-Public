"""Exact univariate sign certificate for the full-class leading constant.

The rational root boxes and polynomial signs are exact. Decimal evaluations of
omega_star and its arcosh expression are illustrative, not interval certificates.
"""
from pathlib import Path
import json
import sympy as s

t=s.symbols('t', real=True)
P=5391684*t**3+3066741*t**2-21784359*t+13325084
Q=3594456*t**2-7341030*t+3745639
count=0
def assert_exact(c):
    global count
    count+=1
    if not bool(c):raise AssertionError(count)

boxes_P=[(s.Rational(-2541326,10**6),s.Rational(-2541325,10**6)),
         (s.Rational(970999,10**6),s.Rational(971000,10**6)),
         (s.Rational(1001535,10**6),s.Rational(1001536,10**6))]
boxes_Q=[(s.Rational(994554,10**6),s.Rational(994555,10**6)),
         (s.Rational(1047765,10**6),s.Rational(1047766,10**6))]
for polynomial,boxes in [(P,boxes_P),(Q,boxes_Q)]:
    assert_exact(s.Poly(polynomial,t).count_roots(-s.oo,s.oo)==len(boxes))
    for low,high in boxes:
        assert_exact(s.Poly(polynomial,t).count_roots(low,high)==1)
        assert_exact(polynomial.subs(t,low)*polynomial.subs(t,high)<0)

r=s.Rational(563,1700);q=1-r;T=s.Rational(3,2);S=s.Rational(43,18);h=s.Rational(387,850)
v=[r/t,h,q,T-t*h,S-t*q]
M=s.Matrix(3,3,lambda i,j:v[i+j]);L=s.Matrix(2,2,lambda i,j:3*v[i+j+1]-v[i+j+2]-2*v[i+j])
minors=[s.factor((t*M)[:j,:j].det()) for j in range(1,4)]+[s.factor((t*L)[:j,:j].det()) for j in range(1,3)]
expected=[r,-3*t*(199692*t-213377)/2890000,-t*t*Q/17340000,
          (1185*t-1126)/1700,-t*P/26010000]
for a,b in zip(minors,expected):assert_exact(s.cancel(a-b)==0)
assert_exact(s.Rational(1126,1185)<boxes_P[1][0])
assert_exact(boxes_P[1][1]<boxes_Q[0][0])
assert_exact(boxes_Q[0][1]<1)
assert_exact(1<boxes_P[2][0])
assert_exact(boxes_P[2][1]<boxes_Q[1][0])
assert_exact(boxes_Q[1][1]<s.Rational(213377,199692))
assert_exact(P.subs(t,1)<0)
assert_exact(Q.subs(t,1)<0)
# Thus for t>0 all five strict inequalities hold exactly between the smaller
# root of Q and the largest root of P. Other P-sign interval lies at negative t.
lower=s.Rational(15105,14792)-s.sqrt(112910961)/399384
upper=s.CRootOf(P,2)
assert_exact(s.simplify(Q.subs(t,lower))==0)
assert_exact(lower>boxes_Q[0][0]);assert_exact(lower<boxes_Q[0][1])
omega=1/s.sqrt(upper)
kappa=s.acosh(2*(s.sqrt(s.Rational(1,4)+omega**2)+s.sqrt(1+omega**2)))
result={'exact_assertions':count,'all_passed':True,
        'fixed_parameters':{'ell':1,'U':2,'B':1,'m':0,'r':str(r),'T':str(T),'S':str(S),'k':str(h)},
        'strict_t_interval':{'lower_expression':str(lower),'upper_expression':str(upper),
                             'lower_decimal':str(s.N(lower,45)),'upper_decimal':str(s.N(upper,45))},
        'root_isolation':{'method':'Exact Sturm real-root counts and rational sign tests',
                           'P':str(P),'P_boxes':[[str(x) for x in b] for b in boxes_P],
                           'Q':str(Q),'Q_boxes':[[str(x) for x in b] for b in boxes_Q]},
        'scaled_principal_minors':[str(x) for x in minors],
        'omega_star_decimal':str(s.N(omega,45)),
        'kappa_star_decimal':str(s.N(kappa,45)),
        'sharp_leading_coefficient_decimal':str(s.N(1/kappa,45)),
        'decimal_values_are_rigorous_intervals':False,
        'scope':'Exact algebraic endpoint certificate; rounded transcendental coefficient for illustration.'}
out=Path(__file__).resolve().parents[1]/'results/frequency_endpoint.json'
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['exact_assertions','all_passed','omega_star_decimal','sharp_leading_coefficient_decimal']}))
