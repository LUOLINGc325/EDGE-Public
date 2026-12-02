"""Independent finite checks of the compact-support characterization.

Exact algebra and rational interior certificates are distinguished from floating
diagnostics. No finite computation substitutes for the manuscript's theorems.
Run from the continuation directory: python3 code/verify_compact.py
"""
from pathlib import Path
import json
import math
import numpy as np
import sympy as s
from scipy.optimize import brentq, minimize_scalar

OUT = Path(__file__).resolve().parents[1] / 'results' / 'compact_checks.json'
checks = []

def exact(name, value):
    ok = bool(value)
    checks.append({'name': name, 'passed': ok, 'kind': 'exact_symbolic_or_rational'})
    if not ok:
        raise AssertionError(name)

t, r, h, T, S, lo, hi = s.symbols('t r h T S lo hi', positive=True)
q = 1-r
v = [r/t, h, q, T-t*h, S-t*q]
M = s.Matrix(3, 3, lambda i,j: v[i+j])
L = s.Matrix(2, 2, lambda i,j: (lo+hi)*v[i+j+1]-v[i+j+2]-lo*hi*v[i+j])
exact('normalization under inverse weighting', s.simplify(t*v[0]+v[2]-1)==0)
exact('first original moment under inverse weighting', s.simplify(t*v[1]+v[3]-T)==0)
exact('second original moment under inverse weighting', s.simplify(t*v[2]+v[4]-S)==0)

nodes = [s.Rational(1), s.Rational(4,3), s.Rational(5,3), s.Rational(2)]
w = [s.Rational(1,4)]*4
mean = sum(a*b for a,b in zip(nodes,w))
second = sum(a*a*b for a,b in zip(nodes,w))
rr = sum(b/(1+a*a) for a,b in zip(nodes,w))
hh = sum(b*a/(1+a*a) for a,b in zip(nodes,w))
subs = {lo:1, hi:2, t:1, r:rr, h:hh, T:mean, S:second}
MM, LL = M.subs(subs), L.subs(subs)
exact('example mean 3/2', mean==s.Rational(3,2))
exact('example second moment 43/18', second==s.Rational(43,18))
exact('example frequency ratio 563/1700', rr==s.Rational(563,1700))
exact('example stiffness 387/850', hh==s.Rational(387,850))
for label, mat in [('Hankel',MM),('localizer',LL)]:
    for d in range(1,mat.rows+1):
        exact(f'{label} positive leading principal minor {d}', mat[:d,:d].det()>0)
for direction in [-1,1]:
    sub = dict(subs); sub[h] = hh+direction*s.Rational(1,10**6)
    for label,mat in [('Hankel',M.subs(sub)),('localizer',L.subs(sub))]:
        for d in range(1,mat.rows+1):
            exact(f'margin {direction:+} {label} minor {d}', mat[:d,:d].det()>0)

# A norm bound for removing 10^-7 of ANY probability reference on [1,2].
# ||M_ref|| <= max (1+tau^2+tau^4)/(1+tau^2) = 21/5.
# ||L_ref|| <= max (tau-1)(2-tau) = 1/4.
eps = s.Rational(1,10**7)
exact('reference removal Hankel lower eigenvalue bound', MM.det()/s.trace(MM)**2>eps*s.Rational(21,5))
exact('reference removal localizer lower eigenvalue bound', LL.det()/s.trace(LL)>eps/s.Integer(4))

# Exact symbolic moment identities for the two extremal spectrum families.
a,c = s.symbols('a c', real=True)
V = S-T*T
b = T+V/(T-a)
pa = V/(V+(T-a)**2)
pb = 1-pa
exact('two-atom mean',s.factor(pa*a+pb*b-T)==0)
exact('two-atom second moment',s.factor(pa*a*a+pb*b*b-S)==0)
pl = (S-(c+hi)*T+c*hi)/((lo-c)*(lo-hi))
pc = (S-(lo+hi)*T+lo*hi)/((c-lo)*(c-hi))
pu = (S-(lo+c)*T+lo*c)/((hi-lo)*(hi-c))
exact('endpoint-interior family mass',s.factor(pl+pc+pu-1)==0)
exact('endpoint-interior family mean',s.factor(pl*lo+pc*c+pu*hi-T)==0)
exact('endpoint-interior family second moment',s.factor(pl*lo*lo+pc*c*c+pu*hi*hi-S)==0)

def threshold(xs, ps, ratio, inertia=0.0):
    xs,ps=np.asarray(xs,dtype=float),np.asarray(ps,dtype=float)
    qa=1-ratio
    low=qa/(ratio*float(xs.max())**2)
    high=qa/(ratio*float(xs.min())**2)
    fun=lambda z:float(np.sum(ps/(1+z*xs*xs))-ratio)
    z=brentq(fun,low*(1-1e-12),high*(1+1e-12),xtol=2e-14)
    return inertia*z+float(np.sum(ps*z*xs/(1+z*xs*xs))),z

# Distinct validation: compare the transfer-function threshold with the actual
# finite-state differential matrix, including the algebraic massless reduction.
rng=np.random.default_rng(5413207)
spectral=[]
for j in range(48):
    n=int(rng.integers(2,8)); xs=rng.uniform(1,2,n); ps=rng.dirichlet(np.ones(n))
    ratio=float(rng.uniform(.15,.85)); inertia=0.0 if j%2==0 else float(rng.uniform(.03,.3))
    kc,z=threshold(xs,ps,ratio,inertia)
    for factor in [.85,1.15]:
        stiffness=factor*kc
        if inertia==0:
            A=np.zeros((n+1,n+1))
            A[0,0]=-stiffness/ratio; A[0,1:]=ps/ratio
            for i in range(n):
                A[i+1,0]=-stiffness/(ratio*xs[i])
                A[i+1,1:]=ps/(ratio*xs[i])
                A[i+1,i+1]-=1/xs[i]
        else:
            A=np.zeros((n+2,n+2)); A[0,1]=1
            A[1,0]=-stiffness/inertia; A[1,1]=-ratio/inertia; A[1,2:]=ps/inertia
            for i in range(n): A[i+2,1]=1/xs[i]; A[i+2,i+2]=-1/xs[i]
        vals=np.linalg.eigvals(A)
        unstable=int(np.count_nonzero(vals.real>1e-8))
        expected=2 if factor<1 else 0
        if unstable!=expected: raise AssertionError(('spectral diagnostic',j,factor,vals))
        spectral.append({'case':j,'n':n,'inertia':inertia,'factor':factor,'positive_real_roots':unstable,'largest_real_part':float(vals.real.max())})

summary={
 'scope':'Exact symbolic/rational checks and 96 independent floating spectral diagnostics; not a formal proof.',
 'exact_assertions':len(checks),'exact_all_passed':all(c['passed'] for c in checks),
 'example':{'T':str(mean),'S':str(second),'r':str(rr),'k_m0':str(hh),'omega':1,
            'M2':[[str(x) for x in MM.row(i)] for i in range(3)],
            'L1':[[str(x) for x in LL.row(i)] for i in range(2)],
            'M2_minors':[str(MM[:i,:i].det()) for i in range(1,4)],
            'L1_minors':[str(LL[:i,:i].det()) for i in range(1,3)],
            'reference_fraction':str(eps)},
 'floating_spectral_cases':len(spectral),'spectral':spectral,'checks':checks
}
OUT.parent.mkdir(parents=True,exist_ok=True)
OUT.write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps({k:summary[k] for k in ['exact_assertions','exact_all_passed','floating_spectral_cases']}))
