"""Exact proof certificate for the full physical 4-node budget simplex.

Reads the saved rational covariance, verifies the original-coordinate Lyapunov
identity, reconstructs the objective, and proves the denominator and cost gap
signs with a degree-12 triangular Bernstein certificate. Numerical diagnostics
are separate and never used to establish global optimality.
"""
from pathlib import Path
from math import comb
import hashlib, json, time
import sympy as sp
import numpy as np
from scipy.linalg import solve_continuous_lyapunov

root=Path(__file__).resolve().parent
s,t=sp.symbols('s t')
source_names=['finite_budget_objective.txt','finite_budget_covariance.json','finite_budget_symbolic_meta.json','finite_budget_gap_polynomial.txt']
source_hashes={f:hashlib.sha256((root/f).read_bytes()).hexdigest() for f in source_names}
J=sp.sympify((root/source_names[0]).read_text(),locals={'s':s,'t':t})
N,D=sp.fraction(J)
J0=sp.cancel(J.subs({s:0,t:0}));a,b=sp.fraction(J0)
assert J0==sp.Rational(928400441225000,441929640493539)

# Build physical M,D,K independently, then permute conventional (position,velocity)
# coordinates to the author's (x,v,y,w) ordering.
delta=sp.Rational(1,10)
B=sp.diag(s,t)+(1-s-t)*sp.Matrix([[1,-1],[-1,1]])
M=sp.diag(1,1,delta**2,delta**2)
Cd=sp.diag(sp.Rational(23,20),sp.Rational(17,20))
K=sp.BlockMatrix([[sp.eye(2),-sp.eye(2)/2],[-sp.eye(2)/2,Cd]]).as_explicit()
Damp=sp.BlockDiagMatrix(sp.eye(2),delta**2*B).as_explicit()
Astandard=sp.BlockMatrix([[sp.zeros(4),sp.eye(4)],[-M.inv()*K,-M.inv()*Damp]]).as_explicit()
perm=[0,1,4,5,2,3,6,7]
A=Astandard.extract(perm,perm)
Qstandard=sp.zeros(8);Qstandard[6,6]=Qstandard[7,7]=delta**-4
Q=Qstandard.extract(perm,perm)
O=sp.Matrix([[0,0,2,-2,0,0,0,0]])
rows=json.loads((root/'finite_budget_covariance.json').read_text())['srepr']
P=sp.Matrix([[sp.sympify(v) for v in row] for row in rows])
assert P==P.T
print('verifying original-coordinate rational covariance',flush=True)
start=time.time()
residual=A*P+P*A.T+Q
pairs=[(i,j) for i in range(8) for j in range(i,8)]
for i,j in pairs:
    assert sp.cancel(residual[i,j])==0,(i,j)
assert sp.cancel((O*P*O.T)[0]-J)==0
assert sp.cancel(sp.sympify((root/'finite_budget_gap_polynomial.txt').read_text(),locals={'s':s,'t':t})-(N-J0*D))==0
print('36 exact balances and objective passed, seconds=',time.time()-start,flush=True)

# Degree elevation to the common total degree is explicit.
def triangular_bernstein(poly,degree):
    poly=sp.Poly(poly,s,t)
    assert poly.total_degree()<=degree
    out={}
    for i in range(degree+1):
        for j in range(degree+1-i):
            out[i,j]=sum(c*sp.Rational(comb(i,u)*comb(j,v),comb(degree,u+v)*comb(u+v,u))
                         for (u,v),c in poly.terms() if u<=i and v<=j)
    return out

def reconstruct(coeffs,degree):
    return sp.Poly(sp.expand(sum(v*comb(degree,i)*comb(degree-i,j)*s**i*t**j*(1-s-t)**(degree-i-j)
                     for (i,j),v in coeffs.items())),s,t)

def serialize(coeffs,degree):
    return [{'i':i,'j':j,'k':degree-i-j,'value':str(v)} for (i,j),v in coeffs.items()]

positive_denominator=sp.Poly(-D,s,t)
positive_gap=sp.Poly(a*D-b*N,s,t)
degree=max(positive_denominator.total_degree(),positive_gap.total_degree())
assert degree==12
bd=triangular_bernstein(positive_denominator,degree)
bp=triangular_bernstein(positive_gap,degree)
assert len(bd)==len(bp)==91
assert all(v>0 for v in bd.values())
assert bp[0,0]==0
assert all(v>0 for ij,v in bp.items() if ij!=(0,0))
assert reconstruct(bd,degree)==positive_denominator
assert reconstruct(bp,degree)==positive_gap

min_gap=min(v for v in bp.values() if v>0)
max_den=max(bd.values())
margin=sp.cancel(min_gap/(b*max_den))
assert margin==sp.Rational(5682811840825887294161805625,390603614293497250871001489042)

# Diagnostics only: exact closed objective versus a separately assembled floating
# Lyapunov solve. Full-domain proof is the Bernstein certificate above.
rng=np.random.default_rng(38016)
params=[(0.,0.),(1.,0.),(0.,1.),(.5,.5),(.2,.3),(.01,0.),(0.,.01)]
params += [(float(v[0]),float(v[1])) for v in rng.dirichlet([1,1,1],size=40)]
f=sp.lambdify((s,t),J,'numpy');af=sp.lambdify((s,t),A,'numpy')
Qf=np.asarray(Q,dtype=float);Of=np.asarray(O,dtype=float)
diag=[]
for ss,tt in params:
    aa=np.asarray(af(ss,tt),dtype=float)
    pp=solve_continuous_lyapunov(aa,-Qf)
    jj=float((Of@pp@Of.T)[0,0]);closed=float(f(ss,tt))
    rel=abs(jj-closed)/max(1.,abs(jj),abs(closed))
    residual=np.linalg.norm(aa@pp+pp@aa.T+Qf)/np.linalg.norm(Qf)
    eigmax=float(np.max(np.linalg.eigvals(aa).real))
    assert eigmax<0
    assert rel<1e-7,(ss,tt,jj,closed,rel)
    diag.append({'s':ss,'t':tt,'full_lyapunov':jj,'closed_form':closed,'relative_difference':rel,'normalized_equation_residual':residual,'max_drift_real_part':eigmax})
points=[(i/100,j/100) for i in range(101) for j in range(101-i)]
vals=[float(f(ss,tt)) for ss,tt in points]
argmin=points[int(np.argmin(vals))]

cert={'status':'exact_global_certificate_passed',
 'inputs_sha256':source_hashes,'physical_parameters':{'delta':'1/10','omega':'3','hidden_budget':'s+t+e=1; physical hidden conductance budget delta^2=1/100','retained_shunts':['1','1'],'retained_capacitances':['1','1'],'hidden_capacitances':['1/100','1/100'],'noise_intensities':['1','1'],'output':'2(v1-v2)'},
 'domain':{'s':'>=0','t':'>=0','s+t':'<=1','e':'1-s-t'},
 'verified_original_coordinate_lyapunov_balances':36,'matrix_dimension':8,'covariance_symmetry_verified':True,'objective_reconstructed_from_covariance':True,
 'objective_form':'J=N/D from finite_budget_objective.txt','J_min':str(J0),'unique_minimizer':{'s':'0','t':'0','e':'1'},
 'positive_denominator_polynomial':'-D','positive_gap_polynomial':'a*D-b*N, with J_min=a/b',
 'bernstein_degree':degree,'basis':'binom(12,i)*binom(12-i,j)*s^i*t^j*(1-s-t)^(12-i-j)',
 'positive_denominator_coefficients':serialize(bd,degree),'positive_gap_coefficients':serialize(bp,degree),
 'denominator_strictly_positive_coefficients':91,'gap_strictly_positive_coefficients':90,'gap_zero_coefficients':[{'i':0,'j':0,'k':12}],
 'bernstein_polynomial_reconstruction_verified':True,
 'global_gap_bound':{'statement':'J(s,t)-J_min >= margin*(s+t)','margin':str(margin),'decimal':float(margin),'min_positive_gap_bernstein_coefficient':str(min_gap),'max_denominator_bernstein_coefficient':str(max_den)},
 'scientific_diagnostics':{'point_count':len(diag),'points':diag,'grid_size':len(points),'grid_argmin':argmin,'grid_min':min(vals),'grid_max':max(vals),'grid_is_global_proof':False},
 'scope':'Exact finite original-circuit full-budget theorem for delta=1/10,omega=3,g=1. No uniform extension to other delta or detuning values and no Lean claim.'}
(root/'FINITE_BUDGET_CERTIFICATE.json').write_text(json.dumps(cert,indent=2)+'\n')
print(json.dumps({'exact_global_certificate':'PASS','J_min':str(J0),'positive_coefficients':[91,90],'margin':str(margin),'exact_balances':36,'numerical_diagnostics':len(diag),'max_diagnostic_relative_difference':max(x['relative_difference'] for x in diag),'max_residual':max(x['normalized_equation_residual'] for x in diag),'seconds':time.time()-start}),flush=True)
