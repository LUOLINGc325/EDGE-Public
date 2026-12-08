"""Exact diagnostics for the developmental robust-fiber derivation.

These symbolic equalities do not replace the written statistical proofs.
Run from any directory with Python and SymPy; the JSON report goes next to
the continuation's results directory.
"""
from pathlib import Path
import hashlib
import json
import sympy as s

t, u, z = s.symbols('t u z', real=True, nonzero=True)
d = 18*t*t+1
A = s.Matrix([[-s.Rational(1,2),-s.Rational(2,3),2*t],
              [-s.Rational(1,3),-s.Rational(1,2),-t],[-t,-t,0]])
H1 = s.Matrix([[5,-3,0],[-3,2,0],[0,0,1]])
b1 = s.Matrix([1,0,0])
b2 = s.Matrix([0,1,u])
h11=8+4*(18*t*t+25)*u*u/d-288*t*u/d
h12=-6-2*(18*t*t+35)*u*u/d+204*t*u/d
h22=5+(18*t*t+49)*u*u/d-144*t*u/d
h13=u*((18*t*t+5)*u-12*t)/(3*t*d)
h23=u*((18*t*t-7)*u+24*t)/(6*t*d)
h33=1+((648*t**4+630*t*t+1)*u*u+(-1512*t**3+12*t)*u)/(36*t*t*d)
H=s.Matrix([[h11,h12,h13],[h12,h22,h23],[h13,h23,h33]])

checks = {}
def zero(name, expr):
    expressions = list(expr) if isinstance(expr,s.MatrixBase) else [expr]
    checks[name] = all(s.simplify(x)==0 for x in expressions)
    if not checks[name]:
        raise AssertionError(name)

zero('first_probe_identity',A*H1+H1*A.T+b1*b1.T)
zero('second_probe_identity',A*H+H*A.T+b2*b2.T)
zero('characteristic_polynomial',(z*s.eye(3)-A).det()-(z**3+z**2+(t*t+s.Rational(1,36))*z+t*t/2))
zero('unknown_amplitude_cancellation',h11-2*h22+2-2*u*u)
zero('slope_formula',s.diff(h11,t)-u*(5184*t*t-288-3456*u*t)/d**2)
hp=s.simplify(H.subs(t,1))
hm=s.simplify(H.subs(t,-1))
Delta=hp-hm
zero('frobenius_difference',sum(x*x for x in Delta)-(6791332*u*u+4474*u**4)/3249)
P=(247488012*u**6-849326820*u**5+1545689971*u**4
   -1756289676*u**3+1537203132*u*u-921676320*u+320013504)
disc_p=s.factor(s.discriminant((hp-z*H1).det(),z))
disc_m=s.factor(s.discriminant((hm-z*H1).det(),z))
zero('positive_branch_discriminant',disc_p-u*u*(66*u*u+269*u-318)**2*P/462099499776)
zero('negative_branch_discriminant',disc_m-u*u*(66*u*u-269*u-318)**2*P.subs(u,-u)/462099499776)
zero('discriminant_leading_coefficient',s.limit(disc_p/u**2,u,0)-s.Rational(25281,361))
for sign in (1,-1):
    M=A.subs(t,sign)
    ctrl=s.factor(s.Matrix.hstack(b2,M*b2,M**2*b2).det())
    expected=-(36*u**3-192*sign*u*u+233*u-114*sign)/54
    zero(f'controllability_{sign:+}',ctrl-expected)
    response=H.subs(t,sign)
    for uu in (s.Rational(1,10000),s.Rational(1,1000),s.Rational(1,100)):
        cov=response.subs(u,uu)
        checks[f'pd_response_{sign:+}_{uu}']=all(cov[:k,:k].det()>0 for k in (1,2,3))
        if not checks[f'pd_response_{sign:+}_{uu}']:
            raise AssertionError('positive definiteness diagnostic')

root=Path(__file__).resolve().parents[1]
paper=root/'paper.zh.md'
report={
    'kind':'exact_symbolic_development_diagnostics',
    'external_peer_review':False,
    'formal_mathematical_audit':False,
    'paper_sha256':hashlib.sha256(paper.read_bytes()).hexdigest(),
    'sympy_version':s.__version__,
    'checks':checks,
    'all_passed':all(checks.values()),
    'scope':'Exact matrix identities, polynomial identities and six finite positive-definiteness diagnostics; not a substitute for the general proofs .',
}
out=root/'reproduction'/'robust_fiber_exact.json'
out.parent.mkdir(parents=True,exist_ok=True)
out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'all_passed':report['all_passed'],'checks':len(checks),'report':str(out)},ensure_ascii=False))
