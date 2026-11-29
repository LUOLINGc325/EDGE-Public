"""Direct incompressible dust response; exploratory verification, not a proof."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad, quad_vec
from scipy.optimize import root


def setup(mu: float, ell: float = 0.0, *, b: float = .1, a: float = .2,
          K: float = 100.0, beta: float = 0.0):
    # beta=0 is a constant, normalized density. Positive beta tapers to zero.
    def density(s):
        return (beta+1)/(a-b)**(beta+1)*(a-s)**beta
    j0=mu*quad(lambda s: density(s)/(1+s*s),b,a,epsabs=1e-13)[0]
    j1=mu*quad(lambda s: density(s)*s/(1+s*s),b,a,epsabs=1e-13)[0]
    U,V=1+j0,j1
    D=U*U+V*V
    L=np.log(1/mu)
    q=np.sqrt(ell*mu*L) if ell else mu
    p=np.sqrt(1-q*q)
    qZ=2*p*(U+a*V)/((1+a*a)*D)
    m=quad(lambda s: density(s)/s,b,a,epsabs=1e-13)[0]
    return dict(mu=mu,ell=ell,b=b,a=a,K=K,beta=beta,density=density,
                U=U,V=V,D=D,L=L,q=q,p=p,qZ=qZ,m=m)


def response(lam: complex, cfg, tol=1e-10):
    mu,b,a,K=cfg['mu'],cfg['b'],cfg['a'],cfg['K']
    U,V,D,q,p=cfg['U'],cfg['V'],cfg['D'],cfg['q'],cfg['p']
    qZ=cfg['qZ']
    def integrand(u):
        t=np.exp(-u)
        width=a-b
        s=a-width*t
        f=-2*p*s*width*t*(U*(s+a)+V*(a*s-1))/(D*(1+a*a)*(1+s*s))
        z=lam-K*f
        h=z+1j/s
        den=h*h-1
        bxx=(1j/s)*h/den
        bxy=-2/(s*den)
        byx=1/(2*s*den)
        bzz=(1j/s)/h
        vel=np.array([[q*q*bxx+p*p*bzz,q*q*bxy],[byx,bxx]],dtype=complex)
        wx=-2*s*(U+s*V)/((1+s*s)*D)
        wy=s*(U*s-V)/((1+s*s)*D)
        projected_w=np.array([q*q*wx-p*qZ*s,wy])
        # Written this way to avoid subtracting O(1/q) terms.
        compression=np.array([p*(bxx-bzz),p*bxy])
        density_jacobian=(cfg['beta']+1)*t**(cfg['beta']+1)
        return density_jacobian/s*(vel-np.eye(2)+K*np.outer(projected_w,compression)/z)
    fp=2*p*a*(2*U*a-V*(1-a*a))/(D*(1+a*a)**2)
    peak=max(0.0,np.log(K*fp*(a-b)/abs(lam)))
    upper=max(50.0,peak+45.0)
    points=[x for x in (peak-4,peak,peak+4) if 0<x<upper]
    integral,err=quad_vec(integrand,0,upper,epsabs=tol,epsrel=tol,
                          points=points,limit=600)
    return 1j*mu*integral,float(err)


def determinant(lam,cfg,tol=1e-10):
    M,err=response(lam,cfg,tol)
    q=cfg['q']
    C=np.array([[0,2j*q*q],[-.5j,0]],dtype=complex)
    d=np.linalg.det(lam*np.eye(2)-C-M)
    return complex(d),err


def solve(mu,ell=0.0,**kwargs):
    c=setup(mu,ell,**kwargs)
    if c['beta'] != 0:
        raise ValueError("The logarithmic root prediction requires beta=0; tapered densities need a different diagnostic.")
    rho_a=1/(c['a']-c['b'])
    scale=np.sqrt(mu*c['L'])
    target=np.sqrt(rho_a/(4*c['a'])-ell)
    def fun(y):
        lam=scale*(y[0]+1j*np.exp(y[1]))
        d,_=determinant(lam,c)
        d=d/(scale*scale)
        return [d.real,d.imag]
    sol=root(fun,[0.,np.log(target)],tol=1e-9)
    lam=scale*(sol.x[0]+1j*np.exp(sol.x[1]))
    d,err=determinant(lam,c,tol=1e-12)
    return dict(mu=mu,ell=ell,K=c['K'],q=c['q'],Z=c['qZ']/c['q'],
                lambda_real=float(lam.real),lambda_imag=float(lam.imag),
                predicted_growth=float(scale*target),
                growth_ratio=float(lam.imag/(scale*target)),
                normalized_residual=float(abs(d)/(scale*scale)),
                quadrature_error=float(err),solver_success=bool(sol.success),
                solver_message=str(sol.message))


if __name__=='__main__':
    rows=[]
    for ell in [0.0,3.125]:
        for mu in [1e-3,1e-4,1e-6,1e-8,1e-10,1e-14,1e-20]:
            r=solve(mu,ell)
            rows.append(r)
            print(json.dumps(r),flush=True)
    dest=Path(__file__).resolve().parents[1]/'results/endpoint_log_coordinate_results.json'
    dest.write_text(json.dumps(rows,indent=2)+'\n')
