#!/usr/bin/env python3
"""Finite-part endpoint approximation in the complete finite-sound model.

The finite part is computed by an analytically subtracted, regular integral
at zero loading, not by extrapolating values of a divergent response.
All numbers are finite-precision diagnostics, not interval certificates.
The companion full_roots_rerun.json is produced by the preserved original
four-state solver, which retains the exact loaded equilibrium and density
forcing. No claim of numerical independence is made for those full roots.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import platform
import sys
import mpmath as mp


def geometry(dps):
    mp.mp.dps = dps
    a, ell, m, C = mp.mpf(17)/100, mp.mpf(3)/100, mp.mpf(100), mp.mpf(1000)
    Z = mp.sqrt(C)
    G, rho, width = m*Z, 1/(a-ell), a-ell
    def low(x):
        A = 1+C*(x*x+m*m)
        return mp.sqrt(2*C*m*m/(A+mp.sqrt(A*A-4*C*m*m)))
    x = mp.findroot(lambda x: G*a-2*x*a/(1+a*a)-low(x), (1600,1650))
    h = low(x)
    rg = (h*h-1)/(h*C*x)
    vz = m*(h*h-1)/(h*h*x)
    N = C*rg*rg+1+1/(h*h)+vz*vz
    slope = G-2*x*(1-a*a)/(1+a*a)**2
    return dict(a=a,ell=ell,m=m,C=C,Z=Z,G=G,rho=rho,width=width,x=x,h=h,rg=rg,vz=vz,N=N,slope=slope)


def projections(s, z, g):
    """Velocity and density terms projected with v* W/(v* W v)."""
    x,m,h,rg,vz,rho,N = (g[k] for k in ('x','m','h','rg','vz','rho','N'))
    wx,wy,wz = -2*s/(1+s*s), s*s/(1+s*s), g['Z']*s
    px,py,pz = 1-rg*wx, -mp.j/(2*h)-rg*wy, vz-rg*wz
    hz = z+mp.j/s
    den = hz*hz-1
    Bxx, Bxy = mp.j*hz/(s*den), -2/(s*den)
    Byx, Bzz = 1/(2*s*den), mp.j/(s*hz)
    ux,uy,uz = Bxx*px+Bxy*py, Byx*px+Bxx*py, Bzz*pz
    vel = rho*(ux-1+(2*mp.j/h)*(uy+mp.j/(2*h))+vz*(uz-vz))/(s*N)
    residue = rho*(wx+2*mp.j*wy/h+vz*wz)*(x*ux+m*uz)/(s*N)
    return vel,residue


def finite_part(dps):
    g = geometry(dps)
    a,width,x,G = (g[k] for k in ('a','width','x','G'))
    unused,Aa = projections(a,mp.mpf(0),g)
    b = Aa/g['slope']
    def regular(u):
        s = a-u
        coefficient = G-2*x*(1-a*s)/((1+s*s)*(1+a*a))
        t = u*coefficient
        vel,As = projections(s,t,g)
        return vel+(As/coefficient-b)/u
    # Gauss-Legendre quadrature uses interior nodes, so no evaluation of 0/0.
    regular_integral = mp.quad(regular,[0,width/4,width/2,width],method='gauss-legendre')
    c = mp.j*(regular_integral+b*mp.log(g['slope']*width))
    return g,b,c,regular_integral


def record(z,digits=60):
    return {'real':mp.nstr(mp.re(z),digits),'imag':mp.nstr(mp.im(z),digits)}


def solve_reduced(mu,b,c):
    L = -mp.log(mu)
    q = mp.j*b
    first = q*L
    second = q*(L-mp.log(L))+c-q*mp.log(q)
    f = lambda t: t+mp.j*b*(-L+mp.log(t))-c
    t = mp.findroot(f,second,df=lambda t:1+mp.j*b/t,maxsteps=100)
    if not mp.im(t)>0:
        raise ValueError('Selected reduced root is not in the upper half-plane')
    if abs(f(t)) > mp.mpf(10)**(-mp.mp.dps+12):
        raise ValueError('Reduced root residual is too large')
    return mu*t,mu*first,mu*second,abs(f(t))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--dps',type=int,default=80)
    p.add_argument('--full-roots',type=Path,default=Path(__file__).resolve().parents[1]/'results'/'full_roots_rerun.json')
    p.add_argument('--output',type=Path,default=Path(__file__).resolve().parents[1]/'results'/'finite_part_check.json')
    args=p.parse_args()
    g0,b0,c0,I0=finite_part(args.dps-20)
    g,b,c,I=finite_part(args.dps)
    stability=max(abs(b-b0),abs(c-c0))
    full=json.loads(args.full_roots.read_text()) if args.full_roots.exists() else None
    roots={r['mu']:r for r in full['roots']} if full else {}
    data={
      'schema':'regularized-endpoint-finite-part-check-v1',
      'status':'finite_precision_numerical_diagnostic_only',
      'versions':{'python':sys.version,'mpmath':mp.__version__,'platform':platform.platform()},
      'dps_pair':[args.dps-20,args.dps],
      'definition':'c=i*[integral_0^width (V(a-u,t(u))+A(a-u,t(u))/t(u)-b/u) du + b log(dprime*width)], b=A(a,0)/dprime, t(u)=h-d(a-u). V and A are complete velocity and density projections, including -r*w.',
      'normal_form':'delta = -i*mu*b*Log(delta) + mu*c; Log is principal, root is selected in the upper half-plane near i*mu*b*log(1/mu)',
      'geometry':{k:mp.nstr(v,60) for k,v in g.items()},
      'b':record(b),'c':record(c),'regular_integral':record(I),
      'precision_pair_max_change':mp.nstr(stability,15),
      'full_root_source':str(args.full_roots.name) if full else None,
      'full_root_method':'Preserved original four-state solver re-executed; its integration is binary64. Finite-part implementation is separate and uses mpmath throughout.',
      'limitations':['Not interval arithmetic; repeated precision is a consistency check, not a certified error bound.','Full-root comparisons inherit the binary64 quadrature precision of the preserved solver. Differences below that resolution are not evidence for or against the claimed asymptotic error order.','These are roots at an exactly tuned upper-edge wavenumber, not maxima over wavenumber.'],
      'samples':[]}
    for mus in ['1e-6','1e-10','1e-20']:
        mu=mp.mpf(mus)
        red,first,second,res=solve_reduced(mu,b,c)
        row={'mu':mus,'reduced_delta':record(red),'leading_delta':record(first),'two_term_delta':record(second),'normalized_reduced_residual':mp.nstr(res,12)}
        if mus in roots:
            fr=roots[mus]
            actual=mp.mpc(fr['delta']['real'],fr['delta']['imag'])
            row.update(full_delta_binary64=fr['delta'],full_numerical_acceptance_passed=fr['numerical_acceptance_passed'],growth=mp.nstr(actual.imag,18),reduced_growth_relative_error=mp.nstr(abs(red.imag-actual.imag)/actual.imag,20),leading_growth_relative_error=mp.nstr(abs(first.imag-actual.imag)/actual.imag,20),two_term_growth_relative_error=mp.nstr(abs(second.imag-actual.imag)/actual.imag,20),complex_error=mp.nstr(abs(red-actual),20),complex_error_over_mu2_L2=mp.nstr(abs(red-actual)/(mu*mu*mp.log(mu)**2),20),comparison_resolution='limited_by_binary64_full_integral')
        data['samples'].append(row)
        print(json.dumps(row),flush=True)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'b':record(b),'c':record(c),'precision_change':mp.nstr(stability,15),'output':str(args.output)}),flush=True)


if __name__=='__main__':
    main()
