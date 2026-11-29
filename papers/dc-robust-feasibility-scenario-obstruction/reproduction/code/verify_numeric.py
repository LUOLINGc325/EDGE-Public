#!/usr/bin/env python3
"""Independent finite diagnostics; no continuum proof or certified float claims."""
from pathlib import Path
import hashlib
import json
import numpy as np

ROOT=Path(__file__).resolve().parents[1]


def endpoint_coefficients(p, g, pars=(1.,1.,1.,1.5)):
    al,be,a,b=pars
    p1,p2=p
    k=al*be+(al+be)*g
    return np.array([g*g*p2,(al+g)*b*b+g*a*b-4*p2*k+g*g*(p1-2*p2),
                     (be+g)*a*a+g*a*b-4*p1*k+g*g*(p2-2*p1),g*g*p1])


def endpoint_margin(p,g,pars=(1.,1.,1.,1.5)):
    c=endpoint_coefficients(p,g,pars)
    roots=np.roots([3*c[0],2*c[1],c[2]])
    values=[c[-1]]+[np.polyval(c,x.real) for x in roots if abs(x.imag)<1e-9 and x.real>0]
    return min(values)


def algebraic_robust(p,l=4/21,u=.5,pars=(1.,1.,1.,1.5),tol=1e-10):
    if min(p)<0:return False
    if endpoint_margin(p,l,pars)<-tol or endpoint_margin(p,u,pars)<-tol:return False
    al,be,a,b=pars
    kappa=al*b-be*a
    if kappa<0:return algebraic_robust(p[::-1],l,u,(be,al,b,a),tol)
    if abs(kappa)<1e-13:return True
    def rho(g):
        c=2*kappa+g*(b-a)
        return (c+np.sqrt(c*c+4*a*b*g*g))/(2*b*g)
    low,high=rho(u),rho(l)
    c=b*b-4*be*p[1]
    e=2*a*b-4*(al*p[1]+be*p[0])
    if c>0 and low < -e/(2*c) < high:
        return (al*p[1]-be*p[0])**2+kappa*(b*p[0]-a*p[1])<=tol
    return True


def direct_voltage_feasible(p,g,pars=(1.,1.,1.,1.5)):
    """Eliminate y from the original power equations, not from a support test."""
    al,be,a,b=map(float,pars)
    p1,p2=map(float,p)
    x=np.poly1d([1.,0.])
    N=(al+g)*x*x-a*x+p1
    polynomial=N*(b*g*x-(be+g)*N+g*g*x*x)-p2*g*g*x*x
    for root in np.roots(polynomial):
        if abs(root.imag)>1e-7 or root.real<=1e-8:continue
        xv=float(root.real);yv=float(np.polyval(N,xv)/(g*xv))
        if yv<=1e-8:continue
        actual=np.array([xv*(a-(al+g)*xv+g*yv),yv*(b-(be+g)*yv+g*xv)])
        if np.max(np.abs(actual-np.asarray(p)))<1e-6:return True
    return False


def main():
    rng=np.random.default_rng(20261129)
    voltage_checks=0;skipped_near_boundary=0;voltage_disagreements=[]
    for k in range(1200):
        pars=tuple(rng.uniform(.5,2.,4));g=float(rng.uniform(.1,2.))
        p=tuple(rng.uniform(.001,1.,2))
        margin=endpoint_margin(p,g,pars)
        if abs(margin)<1e-6:
            skipped_near_boundary+=1;continue
        algebraic=margin>=0
        direct=direct_voltage_feasible(p,g,pars)
        voltage_checks+=1
        if algebraic!=direct:voltage_disagreements.append({'pars':pars,'g':g,'p':p,'margin':margin})
    grid_disagreements=[];grid_calls=0
    for k in range(500):
        p=tuple(rng.uniform([0.,0.],[.5,.7]))
        analytic=algebraic_robust(p)
        sampled=all(endpoint_margin(p,float(g))>=-1e-10 for g in np.linspace(4/21,.5,301))
        grid_calls+=301
        if analytic!=sampled:grid_disagreements.append({'p':p,'analytic':analytic,'sampled':sampled})
    assert not voltage_disagreements,voltage_disagreements[:3]
    # A grid can miss an infeasible interval; exact-but-not-sampled disagreement is expected in principle.
    assert all(not x['analytic'] and x['sampled'] for x in grid_disagreements)
    result={'status':'passed','seed':20261129,'direct_voltage_quartic_comparisons':voltage_checks,
        'excluded_near_boundary_cases':skipped_near_boundary,'direct_voltage_disagreements':voltage_disagreements,
        'robust_random_demands':500,'grid_resolution':301,'nominal_grid_evaluations':grid_calls,
        'sampling_false_acceptances_found':grid_disagreements,
        'scope':'Floating-point diagnostics; quartic root finding is independent of the support criterion. A finite grid is not a robust certificate.',
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (ROOT/'results'/'numeric_verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ['status','direct_voltage_quartic_comparisons','robust_random_demands','grid_resolution']}))


if __name__=='__main__':main()
