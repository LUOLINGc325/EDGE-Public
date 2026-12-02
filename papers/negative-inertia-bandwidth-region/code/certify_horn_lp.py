"""Generate exact rational primal/dual certificates for each Horn event order.

SciPy suggests coefficients; every retained certificate is checked with Fraction.
The numerical solver is not trusted for any final inequality.
"""
from fractions import Fraction as Q
from pathlib import Path
import json,sys
import numpy as np
from scipy.optimize import linprog
from horn_capacity import horn,dyck,matrices

def rat(x): return Q(float(x)).limit_denominator(1000000)

def make(n,d,k):
 triples=[t for r in range(1,n) for t in horn(n,r)]
 rows=[];maximum=Q(0)
 for word in dyck(n,d):
  A,b,tr,c,pp,zz=matrices(word,n,d,k,triples)
  sol=linprog(-c,A_ub=A,b_ub=b,A_eq=[tr],b_eq=[d],bounds=(0,None),method='highs')
  if not sol.success:raise RuntimeError('unexpected infeasible word: retain explicit certificate if extended')
  x=list(map(rat,sol.x)); u=[rat(-v) for v in sol.ineqlin.marginals];v=rat(-sol.eqlin.marginals[0])
  assert all(t>=0 for t in x) and all(t>=0 for t in u)
  assert sum(Q(int(t))*z for t,z in zip(tr,x))==d
  assert all(sum(Q(int(a))*z for a,z in zip(row,x))<=int(rhs) for row,rhs in zip(A,b))
  assert all(sum(u[i]*int(A[i,j]) for i in range(len(u)))+v*int(tr[j])>=int(c[j]) for j in range(len(x)))
  primal=sum(Q(int(t))*z for t,z in zip(c,x))
  dual=sum(t*int(rhs) for t,rhs in zip(u,b))+v*d
  assert primal==dual
  maximum=max(maximum,primal)
  rows.append({'word':''.join('p' if t==1 else 'z' for t in word),'primal_gaps':[str(t) for t in x],
   'dual_horn':[[i,str(t)] for i,t in enumerate(u) if t], 'dual_trace':str(v),'optimum':str(primal)})
 return {'schema':'exact-rational-horn-lp-certificates-v1','N_budget':n,'d':d,'k':k,
  'normalization':'T_k / (0.5 log lambda)','horn_triples':len(triples),'words':len(rows),
  'maximum':str(maximum),'certificates':rows,'all_primal_and_dual_checks':'PASS'}

if __name__=='__main__':
 n,d,k=map(int,sys.argv[1:4]);out=Path(sys.argv[4]);r=make(n,d,k)
 out.write_text(json.dumps(r,indent=2)+'\n')
 print(json.dumps({key:v for key,v in r.items() if key!='certificates'}))
