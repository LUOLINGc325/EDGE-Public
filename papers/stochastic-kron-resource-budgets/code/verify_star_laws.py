from fractions import Fraction as R
from pathlib import Path
import json, math
import numpy as np
import sympy as sp
from scipy.optimize import brentq
from scipy.linalg import solve_continuous_lyapunov

r,a,q,lam,t,H,d,z=sp.symbols('r a q lam t H d z',positive=True)
F0=d*(1+d*z+H*z*z)
Ft=z*d*(d+H*z+(1-t*H)**2/(t*d+z))
assert sp.factor(F0-Ft-d*(t*d+t*H*(2-t*H)*z)/(t*d+z))==0
l=2*q*a/(1+a*a)**2
mi=q*(1+3*a*a)/(1+a*a)**2
assert sp.factor(q/(1+r*r)+l*r-mi-q*(r-a)**2*(2*a*r+a*a-1)/((1+a*a)**2*(1+r*r)))==0
assert sp.factor(q/(1+r*r)+q*r/2-q-q*r*(r-1)**2/(2*(1+r*r)))==0

# Construct exact heterogeneous active, inactive and threshold designs at common lambda.
lam=R(1,3)
active=[R(3,2),R(2),R(7,3)]
qs=[lam*(1+x*x)**2/(2*x) for x in active]+[R(1,4),2*lam]
sols=[]
for threshold in [R(0),R(1)]:
 rs=active+[R(0),threshold]
 numerator=sum(qi/(1+x*x) for qi,x in zip(qs,rs))
 G=numerator/lam+sum(rs);D=G-sum(rs)
 assert numerator/D==lam
 # The threshold choice leaves G invariant because both are scalar minimizers.
 sols.append({'G':str(G),'lambda':str(lam),'q':[str(x) for x in qs],'r':[str(x) for x in rs],'D':str(D)})
assert sols[0]['G']==sols[1]['G']
# Verify exact deficit decomposition on finite rational competitors.
G=R(sols[0]['G']);exact_competitors=0
for seed in range(1,101):
 rs=[R((seed*(i+3))%13,11) for i in range(5)]
 if sum(rs)>=G:continue
 D=G-sum(rs)
 deficit=sum(qi/(1+x*x) for qi,x in zip(qs,rs))-lam*D
 gaps=[]
 for qi,x in zip(qs,rs):
  if qi<2*lam:gaps.append(x*(lam-qi*x/(1+x*x)))
  elif qi==2*lam:gaps.append(qi*x*(x-1)**2/(2*(1+x*x)))
  else:
   aa=active[len(gaps)]
   gaps.append(qi*(x-aa)**2*(2*aa*x+aa*aa-1)/((1+aa*aa)**2*(1+x*x)))
 assert deficit==sum(gaps) and deficit>=0
 exact_competitors+=1

# Convergence diagnostics: compare original-coordinate physical covariance against
# the exact weak-coupling coefficient for fixed positive designs. No optimization claim.
physical=[]
for n in [1,2,4]:
 HH=10.;tt=.01;GG=3.*n;gg=GG/math.sqrt(HH)
 rs=np.linspace(.4,1.2,n);zs=rs/math.sqrt(HH);dd=gg-sum(zs)
 qv=np.linspace(.7,1.4,n)
 weak=sum(qi/(2*zi*dd*(dd+HH*zi+(1-tt*HH)**2/(tt*dd+zi))) for qi,zi in zip(qv,zs))
 for kk in [.08,.04,.02,.01]:
  K=np.diag([HH]+[1.]*n);K[0,1:]=K[1:,0]=-kk
  mass=np.array([1.]+[tt]*n)
  D=np.diag([dd,*zs])
  nn=n+1
  A=np.block([[np.zeros((nn,nn)),np.eye(nn)],[-K/mass[:,None],-D/mass[:,None]]])
  noise=np.zeros((2*nn,2*nn));noise[nn+1:,nn+1:]=np.diag(qv/tt**2)
  P=solve_continuous_lyapunov(A,-noise)
  ratio=P[nn,nn]/kk**2/weak
  err=np.linalg.norm(A@P+P@A.T+noise)/np.linalg.norm(noise)
  physical.append({'n':n,'H':HH,'t':tt,'kappa':kk,'normalized_to_weak_coefficient':ratio,'relative_disagreement':abs(ratio-1),'lyapunov_relative_residual':err})
 for i in range(len(physical)-3,len(physical)):
  assert physical[i]['relative_disagreement']<physical[i-1]['relative_disagreement']

out={'symbolic_identities':3,'exact_heterogeneous_threshold_optimizers':sols,'exact_nonnegative_deficit_competitors':exact_competitors,'physical_covariance_diagnostics':physical,'scope':'Exact polynomial identities and rational examples; numerical convergence diagnostics. Universal results rely on the written proofs; no Lean or finite-kappa error certificate.'}
Path(__file__).with_name('star_laws_checks.json').write_text(json.dumps(out,indent=2)+'\n')
print('3 symbolic identities; 2 exact threshold optimizers; ',exact_competitors,'exact competitors; ',len(physical),' physical diagnostics')
print('worst physical Lyapunov residual:',max(x['lyapunov_relative_residual'] for x in physical))
