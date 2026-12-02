#!/usr/bin/env python3
"""Scalar and finite diagnostics for the new gain and block-size results.

Symbolic identities are exact. Floating-point comparisons exhaust all scalar
stationary roots for each listed input; they do not prove universal claims.
No quantum optimization or formal proof is asserted by this script.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np
import sympy as sp
from numpy.polynomial import Polynomial as P


def scalar_value(mu: float, a: float, b: float, d: float):
    """H=diag(a,b), mean on first axis; use x in [0,1/mu]."""
    alpha = mu * mu - 1.0
    den = P([mu, -alpha])
    # Derivative of 2*d*x + (a*a*x*x+b*b*q(x)**2)/2.
    poly = (P([2 * d, a * a]) * den**3 - b * b * P([1, -mu]))
    roots = poly.roots()
    cand = [0.0, 1.0 / mu]
    for r in roots:
        if abs(r.imag) <= 2e-8 and -1e-10 <= r.real <= 1 / mu + 1e-10:
            cand.append(float(np.clip(r.real, 0, 1 / mu)))
    def f(x):
        q = (1 - mu*x)/(mu-alpha*x)
        return 2*d*x + (a*a*x*x+b*b*q*q)/2
    vals = [f(x) for x in cand]
    j = int(np.argmax(vals))
    return vals[j], cand[j], len(cand)


def rank_one_formula(mu: float, d: float):
    if mu <= math.sqrt(2):
        return max(1/(2*mu*mu), 2*d/mu)
    alpha = mu*mu-1
    d0, d1 = 1/(2*mu**3), mu**3/(16*alpha)
    if d <= d0:
        return 1/(2*mu*mu)
    if d >= d1:
        return 2*d/mu
    roots = P([1, -mu, 0, 2*alpha*d]).roots()
    ts = [float(r.real) for r in roots if abs(r.imag)<1e-8 and 2/mu-1e-8 < r.real < mu+1e-8]
    if len(ts)!=1:
        raise AssertionError((mu,d,roots,ts))
    t = ts[0]
    x = (mu-t)/alpha
    q = (mu*t-1)/(alpha*t)
    return 2*d*x+q*q/2


def partitions(n: int, b: int, upper: int | None=None):
    if n==0:
        yield ()
        return
    upper = min(n,b, upper if upper is not None else b)
    for k in range(upper,0,-1):
        for rest in partitions(n-k,b,k):
            yield (k,)+rest


def run():
    mu,x,d,h=sp.symbols('mu x d h', real=True)
    alpha=mu**2-1
    q=(1-mu*x)/(mu-alpha*x)
    f=2*d*x+q**2/2
    certificate=x*(1-mu*x)*(mu*(2-mu**2)+alpha**2*x)/(2*mu**2*(mu-alpha*x)**2)
    identities={
        'paired_precision_purity':sp.factor(alpha*(x*q)-mu*(x+q)+1),
        'first_derivative':sp.factor(sp.diff(f,x)-(2*d-(1-mu*x)/(mu-alpha*x)**3)),
        'second_derivative':sp.factor(sp.diff(f,x,2)-(3-2*mu**2+2*mu*alpha*x)/(mu-alpha*x)**4),
        'sharp_two_certificate':sp.factor(1/(2*mu**2)-x/(2*mu)-q**2/2-certificate),
    }
    t=sp.symbols('t', positive=True)
    xs=(mu-t)/alpha
    ds=(mu*t-1)/(2*alpha*t**3)
    diff=(mu*t-1)/(alpha**2*t**3)*(mu/2)*(t-1/mu)*(t-2/mu)
    identities['finite_vs_homodyne']=sp.factor(f.subs({x:xs,d:ds})-2*ds/mu-diff)
    quotient=(1/(2*mu**2)-q**2/2)/(2*x)
    rational=(2*mu-(2*mu**2-1)*x)/(4*mu**2*(mu-alpha*x)**2)
    identities['activation_quotient']=sp.factor(quotient-rational)
    derivative_num=mu*(2*mu**2-3)-alpha*(2*mu**2-1)*x
    identities['activation_quotient_derivative']=sp.factor(sp.diff(rational,x)-derivative_num/(4*mu**2*(mu-alpha*x)**3))
    assert all(v==0 for v in identities.values()),identities

    mus=[1.001,1.05,1.1,1.25,math.sqrt(1.5),1.4,math.sqrt(2),1.42,1.5,2,3,5,10,30]
    grid=[]
    max_error=0.0
    for mval in mus:
        d0=1/(2*mval**3)
        d1=mval**3/(16*(mval*mval-1))
        dc=1/(4*mval)
        dvals=sorted(set([0.0]+[r*z for z in [d0,d1,dc] for r in [0.01,0.5,0.999,1,1.001,1.5,3]]))
        for dval in dvals:
            direct,xc,ncand=scalar_value(mval,0,1,dval)
            claimed=rank_one_formula(mval,dval)
            err=abs(direct-claimed)
            assert err < 5e-9*max(1,abs(direct)),(mval,dval,direct,claimed,xc)
            max_error=max(max_error,err)
            grid.append({'mu':mval,'d':dval,'maximizing_x':xc,'candidate_count':ncand,'error':err})

    block_count=0
    max_block_error=0.0
    for mval,a,beta,dval in [(1.25,0,1,.2),(3,0,1,.003),(3,1,1,.02),(2,1,-2,.01),(5,.4,1,.07)]:
        cstar=scalar_value(mval,a,beta,0)[0]
        values={0:0}
        for k in range(1,15):
            values[k]=(k-1)*cstar+scalar_value(mval,a,beta,k*dval)[0]
        for n in range(1,15):
            for block in range(1,min(7,n)+1):
                qb,r=divmod(n,block)
                target=qb*values[block]+values[r]
                actual=max(sum(values[k] for k in pt) for pt in partitions(n,block))
                er=abs(target-actual)
                assert er<1e-8,(mval,a,beta,dval,n,block,target,actual)
                block_count+=1
                max_block_error=max(max_block_error,er)

    exact_family=[]
    mm=sp.Rational(5,4)
    dd=1/(4*mm)
    cc=1/(2*mm**2)
    for copies in range(1,13):
        value=(2*copies-1)*cc
        exact_family.append({'copies':copies,'F':str(value),'multiplier':str(value/(copies*cc))})
    exact_depth=[]
    for n in range(1,13):
        for block in range(1,n+1):
            claimed=cc*(2*n-sp.ceiling(sp.Rational(n,block)))
            best=max(sum((2*k-1)*cc for k in pt) for pt in partitions(n,block))
            assert best==claimed
            exact_depth.append([n,block,str(claimed)])
    return {
        'scope':'symbolic scalar identities, complete stationary-root scalar comparisons, finite partition checks',
        'formal_verification':False,'universal_multimode_numerical_proof':False,
        'exact_symbolic_identities':{k:str(v) for k,v in identities.items()},
        'rank_one_grid_cases':len(grid),'rank_one_max_abs_error':max_error,
        'aligned_partition_cases':block_count,'aligned_partition_max_abs_error':max_block_error,
        'exact_family_parameters':{'mu':str(mm),'H':['0','1'],'D':str(dd),'Cstar':str(cc)},
        'exact_family':exact_family,'exact_depth_cases':len(exact_depth),'exact_depth':exact_depth,
        'rank_one_grid':grid,
        'limitations':['Finite numerical cases are diagnostic only.','Adaptive-protocol information bound is an analytic proof, not simulated here.','The general nonaligned exact optimum remains unresolved.']
    }


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=Path(__file__).resolve().parents[1]/'results'/'gain_depth_checks.json')
    args=parser.parse_args()
    result=run()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ['rank_one_grid','exact_depth','exact_family']},indent=2))
