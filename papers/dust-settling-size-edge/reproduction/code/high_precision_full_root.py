#!/usr/bin/env python3
"""High-precision quadrature diagnostic of the original four-state root.

This reuses only exact geometry/algebra from the preserved baseline program.
Matrix response, all quadrature operations and root corrections use mpmath.
No interval certification is claimed; independent quadrature orders are
compared before retaining the displayed digits.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import sys
import time
import mpmath as mp

import finite_part_check as fp

CASE=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location('preserved_geometry',CASE/'code'/'finite_sound_verify.py')
base=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=base
spec.loader.exec_module(base)
NODE_CACHE={}


def matrix_max(a):
    return max(abs(z) for z in a)


def legendre(order):
    key=(mp.mp.dps,order)
    if key not in NODE_CACHE:
        x,w=mp.gauss_quadrature(order,'legendre')
        NODE_CACHE[key]=list(zip(x,w))
    return NODE_CACHE[key]


def response(delta,e,order):
    a,ell,x,m,U,V,D,G,Z = (e[k] for k in ['a','ell','x','kz','U','V','D','G','Z'])
    width=a-ell
    P,T,Ti=e['modes'],e['T'],e['Ti']
    left=P.transpose_conj()*T
    right=Ti*P
    leftv=left[:,1:4]
    rightv=right[1:4,:]
    rrow=right[0:1,:]
    def drift(s):
        return mp.matrix([-2*s*(U+s*V)/(D*(1+s*s)),s*(U*s-V)/(D*(1+s*s)),Z*s])
    def B(s,z):
        hz=z+mp.j/s
        den=hz*hz-1
        return mp.matrix([[mp.j*hz/(s*den),-2/(s*den),0],[1/(2*s*den),mp.j*hz/(s*den),0],[0,0,mp.j/(s*hz)]])
    k=mp.matrix([[x,0,m]])
    def integrand(q):
        t=mp.exp(-q)
        u=width*t
        s=a-u
        coefficient=G-2*x*(U*(1-a*s)+V*(s+a))/(D*(1+s*s)*(1+a*a))
        gap=u*coefficient
        z=delta+gap
        w=drift(s)
        inputs=rightv-w*rrow
        bp=B(s,z)*inputs
        return (t/s)*(leftv*(bp-rightv)+(leftv*w)*(k*bp)/z)
    peak=max(mp.mpf(0),mp.log(width*e['dprime']/abs(delta)))
    upper=max(mp.mpf(80),peak+90)
    # Resolve the entire scale range and the near-real internal resonance.
    center=mp.log(width*e['dprime']/(-delta.real)) if delta.real<0 else peak
    widthq=max(mp.mpf('.003'),delta.imag/abs(delta.real)) if delta.real else mp.mpf(1)
    points=[mp.mpf(0),upper,peak]
    points += [mp.mpf(j) for j in range(4,int(upper),4)]
    points += [center+t*widthq for t in [-10,-4,-1,0,1,4,10]]
    points=sorted(set(p for p in points if 0<=p<=upper))
    total=mp.matrix(4,4)
    nodes=legendre(order)
    for low,high in zip(points,points[1:]):
        mid,half=(low+high)/2,(high-low)/2
        part=mp.matrix(4,4)
        for node,weight in nodes:
            part += weight*integrand(mid+half*node)
        total += half*part
    # Integrate the limiting endpoint integrand over the remaining tail.
    wa=drift(a)
    bp=B(a,delta)*(rightv-wa*rrow)
    total += mp.exp(-upper)/a*(leftv*(bp-rightv)+(leftv*wa)*(k*bp)/delta)
    return mp.j*e['mu']*total, {'order':order,'panels':len(points)-1,'upper_q':mp.nstr(upper,18)}


def schur(delta,e,order):
    M,info=response(delta,e,order)
    A=M+mp.diag([v-e['h'] for v in e['frequencies']])-delta*mp.eye(4)
    R=A[0:1,1:4]
    C=A[1:4,0:1]
    scalar=A[0,0]-(R*mp.lu_solve(A[1:4,1:4],C))[0]
    return scalar,M,info


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--mu',nargs='+',default=['1e-20'])
    p.add_argument('--dps',type=int,default=80)
    p.add_argument('--order',type=int,default=80)
    p.add_argument('--output',type=Path,default=Path(__file__).resolve().parents[1]/'results'/'high_precision_full_roots_refined.json')
    args=p.parse_args()
    mp.mp.dps=args.dps
    _,b,c,_=fp.finite_part(args.dps)
    output={'status':'finite_precision_diagnostic_not_interval_proof','geometry_reuse':'baseline code/finite_sound_verify.py make_geometry','quadrature':'separate mpmath panel Gauss-Legendre implementation; direct modal density/velocity response','precision':args.dps,'samples':[]}
    for mus in args.mu:
        started=time.monotonic()
        e=base.make_geometry(mus,args.dps).exact
        mu=e['mu'];L=-mp.log(mu);scale=mu*L
        approx,_,_,_=fp.solve_reduced(mu,b,c)
        delta=approx
        steps=[]
        # The reduced derivative is sufficiently accurate here; repeat until
        # changes are below the target precision, then compare two orders.
        for i in range(5):
            f,M,info=schur(delta,e,args.order)
            deriv=-1-mp.j*mu*b/delta
            step=-f/deriv
            delta+=step
            steps.append({'i':i,'scaled_residual':mp.nstr(abs(f)/scale,20),'scaled_step':mp.nstr(abs(step)/scale,20)})
            if abs(step)/scale<mp.mpf('1e-35'):break
        f1,M1,info1=schur(delta,e,args.order)
        f2,M2,info2=schur(delta,e,2*args.order)
        row={'mu':mus,'reduced_delta':fp.record(approx,45),'full_delta':fp.record(delta,45),'growth_relative_error':mp.nstr(abs(approx.imag-delta.imag)/delta.imag,25),'complex_error':mp.nstr(abs(approx-delta),25),'complex_error_over_mu2_L2':mp.nstr(abs(approx-delta)/(mu*mu*L*L),25),'scaled_residual_order_n':mp.nstr(abs(f1)/scale,25),'scaled_residual_order_2n':mp.nstr(abs(f2)/scale,25),'scaled_matrix_order_difference':mp.nstr(matrix_max(M2-M1)/scale,25),'quadrature_n':info1,'quadrature_2n':info2,'root_steps':steps,'seconds':time.monotonic()-started}
        output['samples'].append(row)
        print(json.dumps(row),flush=True)
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(json.dumps(output,indent=2)+'\n')


if __name__=='__main__':
    main()
