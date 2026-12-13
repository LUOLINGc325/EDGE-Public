"""Exact full-circuit covariance on a complete two-resistor budget simplex.

This script generates a rational candidate by an exact linear solve. The
separate verify_finite_budget.py checks its original physical Lyapunov
equations, objective and complete-domain sign certificate. Generation alone
is not a verification claim, and no numerical grid is a proof.
"""
from pathlib import Path
import json, time
import sympy as sp
from sympy.polys.matrices import DomainMatrix

root=Path(__file__).resolve().parent
s,t=sp.symbols('s t')
delta=sp.Rational(1,10); omega=sp.Rational(3); g=sp.Integer(1)
I=sp.eye(2); Z=sp.zeros(2)
edge=g-s-t
B=sp.Matrix([[s+edge,-edge],[-edge,t+edge]])
C=I+delta*sp.diag(omega/2,-omega/2)
drift=sp.BlockMatrix([[Z,I,Z,Z],[-I,-I,I/2,Z],
                      [Z,Z,Z,I],[I/(2*delta**2),Z,-C/delta**2,-B]]).as_explicit()
noise=sp.zeros(8);noise[6,6]=noise[7,7]=delta**-4
pairs=[(i,j) for i in range(8) for j in range(i,8)]
v=sp.symbols('p:'+str(len(pairs)))
P=sp.zeros(8)
for (i,j),x in zip(pairs,v): P[i,j]=P[j,i]=x
eq=drift*P+P*drift.T+noise
L,rhs=sp.linear_eq_to_matrix([eq[i,j] for i,j in pairs],v)
started=time.time();print('solving',L.shape,flush=True)
dm=DomainMatrix.from_Matrix(L).to_field()
db=DomainMatrix.from_Matrix(rhs).convert_to(dm.domain)
xnum,xden=dm.solve_den(db,method='rref')
x=xnum.to_Matrix()/dm.domain.to_sympy(xden)
print('solved_seconds',time.time()-started,flush=True)
psol=P.subs(dict(zip(v,list(x))))
output=sp.Matrix([[0,0,2,-2,0,0,0,0]])
J=sp.cancel((output*psol*output.T)[0])
num,den=sp.fraction(J)
(root/'finite_budget_objective.txt').write_text(str(J)+'\n')
J0=sp.cancel(J.subs({s:0,t:0}))
gap=sp.factor(num-J0*den)
(root/'finite_budget_gap_polynomial.txt').write_text(str(gap)+'\n')
(root/'finite_budget_covariance.json').write_text(json.dumps({'srepr':[[sp.srepr(e) for e in row] for row in psol.tolist()]},indent=2))
meta={'delta':str(delta),'omega':str(omega),'edge':'1-s-t',
      'output':'2(v1-v2)','endpoint':str(J0),'gap':str(gap),
      'numerator_total_degree':sp.Poly(num,s,t).total_degree(),
      'denominator_total_degree':sp.Poly(den,s,t).total_degree(),
      'seconds':time.time()-started}
(root/'finite_budget_symbolic_meta.json').write_text(json.dumps(meta,indent=2))
print(json.dumps({k:v for k,v in meta.items() if k!='gap'}),flush=True)
