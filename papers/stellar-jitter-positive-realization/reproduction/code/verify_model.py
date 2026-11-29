#!/usr/bin/env python3
"""Exact polynomial certificates plus independent observer-hemisphere quadrature.

No data are fitted. Finite computations diagnose, rather than prove, the general
theorems. The analytic construction and proof are in the manuscript.
"""
from __future__ import annotations
import argparse
import json
import math
from functools import lru_cache
from pathlib import Path
import numpy as np
import sympy as sp
from numpy.polynomial.legendre import leggauss
from scipy.special import lpmv, gammaln

Z = sp.symbols('z', real=True)

@lru_cache(None)
def moment(l, power):
    p = sp.Poly(sp.legendre(l, Z) * Z**power, Z)
    return sum(coef / (degree[0] + 1) for degree, coef in p.terms())

def normalization(l, m):
    return math.sqrt((2*l+1)/(4*math.pi)*math.exp(gammaln(l-m+1)-gammaln(l+m+1)))

def legendre_values(l, m, c):
    v = lpmv(m,l,c)
    prev = lpmv(m,l-1,c) if l>m else 0.0
    dv = (l*c*v-(l+m)*prev)/(c*c-1)
    n = normalization(l,m)
    return n*v,n*dv

def response(l,m,c,a,b):
    s = math.sqrt(1-c*c)
    v,dv = legendre_values(l,m,c)
    f = 2*math.pi*float(a*moment(l,1)+b*moment(l,2))
    h = 2*math.pi*float(a*moment(l,2)/2+b*moment(l,3)/3)
    # X is increasing longitude (east), Y increasing colatitude (meridional).
    return np.array([f*v,1j*m*h*v/s,-s*h*dv],dtype=complex)

def coefficient_bound(l,m):
    # |P_l^m(z)| <= coefficient l1 norm of d^m P_l / dz^m, |z|<=1.
    poly = sp.Poly(sp.diff(sp.legendre(l,Z),Z,m),Z)
    return normalization(l,m)*float(sum(abs(v) for v in poly.all_coeffs()))

def construct(c,u,target):
    M = max(target)
    L = max(10,M+5)
    a,b = 1-u,u
    F0 = math.pi*(a+2*b/3)
    coefs=[]
    residual=0.0
    singular=[]
    for m,(x,y) in sorted(target.items()):
        ls = list(range(m,L+1))
        matrix = np.column_stack([response(l,m,c,a,b) for l in ls])
        rhs = np.array([0,F0*x,F0*y],dtype=complex)
        sol,_,_,sv = np.linalg.lstsq(matrix,rhs,rcond=None)
        residual=max(residual,float(np.linalg.norm(matrix@sol-rhs)))
        singular.append(float(sv[-1]))
        coefs.extend((l,m,q) for l,q in zip(ls,sol))
    bound=sum(abs(q)*coefficient_bound(l,m) for l,m,q in coefs)
    eps=0.2/bound if bound else 1.0
    return coefs,eps,bound,residual,min(singular)

def surface(points,coefs):
    zz=np.clip(points[...,2],-1,1)
    phi=np.arctan2(points[...,1],points[...,0])
    out=np.zeros_like(zz)
    for l,m,q in coefs:
        out += np.real(q*normalization(l,m)*lpmv(m,l,zz)*np.exp(1j*m*phi))
    return out

def hemisphere_grid(c,phase,nmu=36,nphi=128):
    s=math.sqrt(1-c*c)
    o=np.array([s*math.cos(phase),s*math.sin(phase),c])
    ex=np.array([-math.sin(phase),math.cos(phase),0])
    ey=np.array([c*math.cos(phase),c*math.sin(phase),-s])
    nodes,weights=leggauss(nmu)
    mu=(nodes+1)/2
    weights=weights/2
    az=2*math.pi*np.arange(nphi)/nphi
    radius=np.sqrt(1-mu*mu)
    xx=radius[:,None]*np.cos(az)
    yy=radius[:,None]*np.sin(az)
    pts=mu[:,None,None]*o+xx[...,None]*ex+yy[...,None]*ey
    area=np.broadcast_to(weights[:,None]*2*math.pi/nphi,xx.shape)
    return pts,mu[:,None],xx,yy,area

def direct_response(l,m,c,a,b):
    pts,mu,x,y,area=hemisphere_grid(c,0,nmu=32,nphi=96)
    zz=np.clip(pts[...,2],-1,1)
    ph=np.arctan2(pts[...,1],pts[...,0])
    inten=normalization(l,m)*lpmv(m,l,zz)*np.exp(1j*m*ph)
    light=inten*mu*(a+b*mu)*area
    return np.array([light.sum(),(x*light).sum(),(y*light).sum()])

def exact_certificates():
    mismatches=[]
    for l in range(4,41,2):
        if sp.simplify(moment(l,3)*(l-3)*(l+4)+6*moment(l,1)) != 0:
            mismatches.append(l)
    P3=sp.assoc_legendre(3,1,Z)
    P5=sp.assoc_legendre(5,1,Z)
    W=sp.simplify(P3*sp.diff(P5,Z)-P5*sp.diff(P3,Z))
    expected=sp.Rational(135,8)*Z*(1-Z**2)*(35*Z**4-14*Z**2+3)
    wronskian_ok=sp.simplify(W-expected)==0
    low={}
    # Remove the common positive 2pi and row factors; keep exact polynomial roots.
    for m,ls in [(1,[1,2,3]),(2,[2,3,4])]:
        columns=[]
        for l in ls:
            P=sp.assoc_legendre(l,m,Z)
            columns.append(sp.Matrix([moment(l,1)*P,moment(l,2)*P/2,moment(l,2)*sp.diff(P,Z)/2]))
        det=sp.factor(sp.det(sp.Matrix.hstack(*columns)))
        low[f'm{m}_degrees_'+','.join(map(str,ls))]=str(det)
    # Exact strictly positive construction at cos(i)=3/5 and limb u=3/5.
    # A surface h=sum r_l P_l^1(cos(theta))*sin(phi) produces
    # target (cos(phi), (2/5)*sin(phi)); no rounded inverse is used.
    c=sp.Rational(3,5)
    s=sp.Rational(4,5)
    a=sp.Rational(2,5)
    b=sp.Rational(3,5)
    alpha=sp.Rational(2,5)
    ls=[4,6,8]
    columns=[]
    for l in ls:
        P=sp.assoc_legendre(l,1,Z)
        v=sp.simplify(P.subs(Z,c))
        dv=sp.simplify(sp.diff(P,Z).subs(Z,c))
        f=a*moment(l,1)+b*moment(l,2)
        h=a*moment(l,2)/2+b*moment(l,3)/3
        columns.append(sp.Matrix([f*v,h*v/s,s*h*dv]))
    A=sp.Matrix.hstack(*columns)
    rhs=sp.Matrix([0,a/2+b/3,-alpha*(a/2+b/3)])
    sol=A.inv()*rhs
    budget=sum(abs(q)*sum(abs(v) for v in sp.Poly(sp.diff(sp.legendre(l,Z),Z),Z).all_coeffs()) for l,q in zip(ls,sol))
    epsilon=1/(5*budget)
    # A second implementation verifies these linear identities with Fraction.
    from fractions import Fraction
    def frac(x):
        num,den=sp.fraction(x)
        return Fraction(int(num),int(den))
    rational_check=all(sum(frac(A[i,j])*frac(sol[j]) for j in range(3))==frac(rhs[i]) for i in range(3))
    exact_surface={'inclination_cos':'3/5','limb_a':'2/5','limb_b':'3/5','target':'(cos phase, (2/5) sin phase)',
                   'unnormalized_sine_coefficients':{str(l):str(q) for l,q in zip(ls,sol)},
                   'coefficient_l1_bound':str(budget),'epsilon':str(epsilon),
                   'global_analytic_surface_lower_bound':'4/5',
                   'exact_constant_flux':'4*pi/5',
                   'fraction_reverification':rational_check,
                   'matrix_determinant':str(A.det())}
    assert rational_check
    return {'linear_limb_moment_identity_even_degrees_4_to_40':not mismatches,
            'odd_3_5_wronskian_exact':wronskian_ok,
            'low_degree_exact_determinants':low,'exact_positive_surface':exact_surface}

def main(out):
    out.mkdir(parents=True,exist_ok=True)
    exact=exact_certificates()
    max_kernel_error=0.0
    checks=0
    for c in [0.17,0.6,0.91]:
        for u in [0.0,0.37,1.0]:
            for l in range(0,11):
                for m in range(l+1):
                    direct=direct_response(l,m,c,1-u,u)
                    predicted=response(l,m,c,1-u,u)
                    max_kernel_error=max(max_kernel_error,float(np.max(np.abs(direct-predicted))))
                    checks+=1
    rank_grid=[]
    for c in [1/3,math.sqrt(32/65),1/math.sqrt(7),0.8]:
        for L in range(0,13):
            ranks=[]
            for m in range(L+1):
                A=np.column_stack([response(l,m,c,1,0) for l in range(m,L+1)])
                ranks.append(int(np.linalg.matrix_rank(A,tol=1e-10)))
            rank_grid.append({'c':c,'L':L,'block_ranks':ranks,
                              'real_rank':ranks[0]+2*sum(ranks[1:])})
    min_sigma=math.inf
    full_rank_trials=0
    for c in np.linspace(.05,.95,19):
        for u in np.linspace(0,1,11):
            for m in range(1,9):
                L=max(10,m+5)
                A=np.column_stack([response(l,m,c,1-u,u) for l in range(m,L+1)])
                sigma=float(np.linalg.svd(A,compute_uv=False)[-1])
                min_sigma=min(min_sigma,sigma)
                full_rank_trials+=1
                if sigma<1e-12:
                    raise AssertionError((c,u,m,sigma))
    target={1:(1+0j,-0.45j),2:(0.13+0.08j,0.09-0.04j),3:(0.04-0.03j,0.02j)}
    examples=[]
    for u in [0.0,0.6,1.0]:
        c=.6
        coefs,eps,bound,resid,sigma=construct(c,u,target)
        F0=math.pi*(1-u/3)
        records=[]
        for phase in np.linspace(0,2*math.pi,37):
            pts,mu,xx,yy,area=hemisphere_grid(c,phase,nmu=36,nphi=128)
            intensity=1+eps*surface(pts,coefs)
            light=intensity*mu*(1-u+u*mu)*area
            F=float(light.sum())
            observed=np.array([np.sum(xx*light),np.sum(yy*light)])/F
            wanted=eps*np.array([sum(np.real(x*np.exp(1j*m*phase)) for m,(x,y) in target.items()),
                                 sum(np.real(y*np.exp(1j*m*phase)) for m,(x,y) in target.items())])
            records.append({'phase':float(phase),'flux':F,'centroid':observed.tolist(),
                            'target':wanted.tolist(),'sample_minimum':float(intensity.min())})
        row={'c':c,'linear_limb_u':u,'degree':max(l for l,m,q in coefs),'epsilon':eps,
             'coefficient_bound':bound,'analytic_budget_lower_bound_float':1-eps*bound,
             'linear_solve_residual':resid,'smallest_singular_value':sigma,
             'maximum_flux_error':max(abs(r['flux']-F0) for r in records),
             'maximum_centroid_error':max(float(np.max(np.abs(np.array(r['centroid'])-r['target']))) for r in records),
             'records':records,
             'coefficients':[{'l':l,'m':m,'re':float(q.real),'im':float(q.imag)} for l,m,q in coefs]}
        examples.append(row)
    summary={'scope':'finite exact arithmetic and independent quadrature; not Lean or continuum proof',
             'exact':exact,'direct_quadrature_kernel_cases':checks,'maximum_kernel_error':max_kernel_error,
             'full_rank_grid_cases':full_rank_trials,'minimum_grid_singular_value':min_sigma,
             'rank_grid':rank_grid,'examples':examples}
    assert exact['linear_limb_moment_identity_even_degrees_4_to_40']
    assert exact['odd_3_5_wronskian_exact']
    assert max_kernel_error<1e-10
    assert all(r['maximum_flux_error']<1e-10 and r['maximum_centroid_error']<1e-10 for r in examples)
    (out/'verification.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps({k:v for k,v in summary.items() if k not in ['rank_grid','examples']},indent=2))
    print(json.dumps([{k:r[k] for k in ['linear_limb_u','epsilon','analytic_budget_lower_bound_float','maximum_flux_error','maximum_centroid_error']} for r in examples],indent=2))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=Path(__file__).resolve().parents[1]/'results')
    main(parser.parse_args().output)
