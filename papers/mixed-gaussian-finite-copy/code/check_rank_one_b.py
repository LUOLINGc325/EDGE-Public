"""Finite diagnostics for Theorem R and its exact candidate list.

Floating-point diagnostics complement, and do not establish, the written theorem.
"""
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial as P

def real_roots(poly):
    coef=np.trim_zeros(np.asarray(poly.coef),'b')
    if len(coef)<=1:
        return []
    return [float(z.real) for z in P(coef).roots() if abs(z.imag)<1e-7*(1+abs(z.real))]

def scalar(mu,h,u,a):
    p=1/mu;al=mu*mu-1;u1,u2=u
    def evaluate(x):
        x=min(p,max(0.,x));W=mu-al*x;rr=np.sqrt(max(0.,x*(p-x)))
        if abs(u2)<1e-14:
            r=0.
        else:
            r=float(np.clip(u1*W/(al*u2),-rr,rr))
        z=(1-mu*x-al*r*r)/W
        A=np.array([[x,r],[r,z]])
        return float(2*a*(u@A@u)+.5*h*h*x*x),A
    if abs(u2)<1e-14:
        return evaluate(p),evaluate
    x=P([0.,1.]);W=mu-al*x
    candidates=[0.,p]
    for poly in [h*h*x*W*W-2*a*u2*u2,
                 u1*u1*W*W-al*al*u2*u2*x*(p-x)]:
        candidates.extend(z for z in real_roots(poly) if -1e-8<=z<=p+1e-8)
    t=P([0.,1.])
    poly=2*a*(u1+u2*t)*(u2-u1*t)*(1+t*t)-h*h*p*t
    candidates.extend(p/(1+z*z) for z in real_roots(poly))
    return max((evaluate(xx) for xx in candidates),key=lambda z:z[0]),evaluate

def pure(mu,m,rng):
    U,R=np.linalg.qr(rng.normal(size=(m,m))+1j*rng.normal(size=(m,m)))
    U=U@np.diag(np.exp(-1j*np.angle(np.diag(R))))
    ss=rng.uniform(0,1,m)
    if rng.random()<.5:
        ss[rng.integers(m)]=0.
    eig=np.r_[1/(mu+ss),ss/(mu*ss+1)]
    O=np.block([[U.real,-U.imag],[U.imag,U.real]])
    return (O*eig)@O.T

def run():
    rng=np.random.default_rng(27112691);rows=[]
    smallest_trace_slack=1.;smallest_global_slack=1.;grid_excess=-1.
    minimum_feasible_eigenvalue=1.
    for i in range(160):
        m=[1,2,3,5][i%4];mu=float(np.exp(rng.uniform(np.log(1.05),np.log(15))))
        h=float(rng.uniform(.2,2));theta=float(rng.uniform(-np.pi,np.pi));u=np.array([np.cos(theta),np.sin(theta)])
        a=float(np.exp(rng.uniform(-6,1)))
        K=pure(mu,m,rng)
        if i%2:
            t=rng.uniform(0,1);K=t*K+(1-t)*pure(mu,m,rng)
        H=np.diag(np.r_[np.full(m,h),np.zeros(m)])
        v=np.r_[u[0],np.zeros(m-1),u[1],np.zeros(m-1)]
        X=K[:m,:m];xx=X[0,0];p=1/mu
        tsl=(m-1)*p*p+xx*xx-np.trace(X@X)
        smallest_trace_slack=min(smallest_trace_slack,float(tsl))
        (f1,A),ev=scalar(mu,h,u,a)
        FF=float(2*a*v@K@v+.5*np.trace(K@H@K@H))
        gap=(m-1)*h*h/(2*mu*mu)+f1-FF
        smallest_global_slack=min(smallest_global_slack,gap)
        gg=max(ev(x)[0] for x in np.linspace(0,p,301))
        grid_excess=max(grid_excess,gg-f1)
        J=np.array([[0,1],[-1,0]])
        BB=(mu*np.eye(2)+1j*J)/(mu*mu-1)
        minimum_feasible_eigenvalue=min(minimum_feasible_eigenvalue,float(np.linalg.eigvalsh(A).min()),float(np.linalg.eigvalsh(BB-A).min()))
        assert tsl>=-1e-9 and gap>=-1e-8 and gg<=f1+1e-8
        rows.append({'m':m,'mu':mu,'h':h,'a':a,'theta':theta,'trace_slack':float(tsl),'total_gap':gap,'scalar_value':f1})
    out={'status':'PASS_finite_floating_point_diagnostics','seed':27112691,'cases':len(rows),
         'copy_numbers':[1,2,3,5],'includes_mixed_precision_and_homodyne_limits':True,
         'smallest_trace_bound_slack':smallest_trace_slack,'smallest_global_bound_slack':smallest_global_slack,
         'largest_grid_excess_over_root_candidates':grid_excess,
         'minimum_scalar_feasibility_eigenvalue':minimum_feasible_eigenvalue,
         'universal_theorem_proved_by_computation':False,'rows':rows}
    Path(__file__).with_name('rank_one_b_checks.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='rows'},indent=2))

if __name__=='__main__':run()
