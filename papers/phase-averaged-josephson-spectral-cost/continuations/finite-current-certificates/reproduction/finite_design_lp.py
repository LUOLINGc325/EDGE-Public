"""Finite physical positive-array LP diagnostics; not a proof certificate.

The continuum upper/lower enclosures recorded here use analytic derivative
bounds, but floating LP values still require independent interval verification.
"""
from __future__ import annotations
import argparse
import json
import math
from pathlib import Path
import numpy as np
import mpmath as mp
from scipy.optimize import linprog


def physical_coefficients(sigma: float, degree: int = 120):
    mp.mp.dps = 65
    sig = mp.mpf(str(sigma))
    s = mp.sqrt(1-sig)
    rho = (1-s)/(1+s)
    scale = (1+s)/2
    extra = 220
    c = [mp.mpf(1), mp.mpf('.5')]
    for k in range(1, degree+extra+1):
        c.append(c[-1]*(mp.mpf(k)-mp.mpf('.5'))/(k+1))
    a = []
    for k in range(1, degree+1):
        b = 1-mp.fsum(c[k+l]/c[k]*c[l]*rho**(2*l) for l in range(1, extra+1))
        a.append(scale*k*c[k]*rho**k*b)
    return np.array([float(z) for z in a]), float(rho), float(scale)


def sine_matrix(angles, harmonics):
    return np.sin(np.multiply.outer(angles, harmonics))


def kernel_matrix(theta, psi, a, t):
    k = np.arange(1, len(a)+1)
    b = 2*((-1.)**(k-1))*a*np.exp(-t*k*k)
    return ((np.sin(np.outer(theta,k))*b) @ np.cos(np.outer(psi,k)).T
            -(np.cos(np.outer(theta,k))*b) @ np.sin(np.outer(psi,k)).T)


def solve(sigma=.95, t=0., r=1/24, source_count=512, phase_count=2048,
          degree=100, slack_fraction=.01):
    a, rho, scale = physical_coefficients(sigma, degree)
    ks=np.arange(1, degree+1)
    psi=2*np.pi*np.arange(source_count)/source_count
    theta=2*np.pi*np.arange(phase_count)/phase_count
    km=kernel_matrix(theta, psi, a,t)
    c=km[0]
    out={"sigma":sigma,"t":t,"r":r,"source_count":source_count,
         "phase_count":phase_count,"degree":degree,
         "status":"floating_diagnostic_not_interval_certificate"}
    results={}
    for kind,rr in [('upper',r),('lower',r*(1-slack_fraction))]:
        g=km+rr*c[None,:]
        ans=linprog(-c, A_ub=-g, b_ub=np.zeros(phase_count),
                    A_eq=np.ones((1,source_count)), b_eq=np.ones(1),
                    bounds=(0,None), method='highs',
                    options={'dual_feasibility_tolerance':1e-9,
                             'primal_feasibility_tolerance':1e-9,
                             'ipm_optimality_tolerance':1e-12})
        if not ans.success:
            out[kind]={'failure':ans.message}
            continue
        w=np.maximum(ans.x,0)
        w/=w.sum()
        nuhat=w @ np.exp(-1j*np.outer(psi,ks))
        # Elementary physical tail: a_k <= scale*k*C_k*rho^k <= scale*rho^k/2.
        tail0=scale*rho**(degree+1)/(1-rho)
        tail2=scale*rho**(degree+1)*((degree+1)**2/(1-rho)
             +2*(degree+1)*rho/(1-rho)**2+rho*(1+rho)/(1-rho)**3)
        b=a*np.exp(-t*ks*ks)
        f=km @ w
        m0=float(c@w)
        curvature=2*np.sum(ks*ks*b*np.abs(nuhat))+tail2
        residual=np.min(f+r*m0)-curvature*(2*np.pi/phase_count)**2/8-(1+r)*tail0
        info={'objective':m0,'min_output_grid':float(np.min(f)),
              'peak_output_grid':float(np.max(f)),
              'ratio_grid':float(-np.min(f)/np.max(f)),
              'physical_tail_sup':tail0,'curvature_bound':float(curvature),
              'all_phase_margin_analytic_float':float(residual),
              'arms':[{'grid_index':int(i),'weight':float(wi)} for i,wi in enumerate(w) if wi>1e-11]}
        if kind=='upper':
            lamb=np.maximum(-ans.ineqlin.marginals,0)
            total=lamb.sum()
            sh=(1+r*total)+(lamb@np.exp(1j*np.outer(theta,ks)))
            curvdual=2*np.sum(ks*ks*b*np.abs(sh))+(1+(1+r)*total)*tail2
            hv=c+g.T @ lamb
            disc=float(np.max(hv))
            gap=curvdual*(2*np.pi/source_count)**2/8+(1+(1+r)*total)*tail0
            info.update({'dual_mass':float(total),'dual_grid_max':disc,
                         'dual_continuum_remainder_analytic_float':float(gap),
                         'all_source_upper_analytic_float':float(disc+gap),
                         'dual':[{'grid_index':int(i),'weight':float(z)} for i,z in enumerate(lamb) if z>1e-11]})
        out[kind]=info
    out['single_arm_peak']=(1-math.sqrt(1-sigma))/2
    return out


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--sigma',type=float,default=.95)
    ap.add_argument('--t',type=float,default=.0)
    ap.add_argument('--r',type=float,default=1/24)
    ap.add_argument('--source-count',type=int,default=512)
    ap.add_argument('--phase-count',type=int,default=2048)
    ap.add_argument('--degree',type=int,default=100)
    ap.add_argument('--slack-fraction',type=float,default=.01)
    ap.add_argument('--output',type=Path)
    args=ap.parse_args()
    vals=vars(args).copy();target=vals.pop('output')
    out=solve(**vals)
    if target:
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:({q:v for q,v in z.items() if q not in ['arms','dual']}|{'arm_count':len(z.get('arms',[]))}) if isinstance(z,dict) else z for k,z in out.items()},indent=2))


if __name__=='__main__':
    main()
