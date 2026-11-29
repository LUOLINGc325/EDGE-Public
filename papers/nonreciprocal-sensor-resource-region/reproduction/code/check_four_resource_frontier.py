#!/usr/bin/env python3
"""Finite checks of the four-resource OU frontier and time-average identity."""
from pathlib import Path
import json
import platform
import numpy as np
import sympy as sp
from scipy.linalg import expm


def frontier(v,h,k):
    a=1-v
    return a*a*(v+h)/(v*h*k-(a+k)**2)


def plane(v,h,k):
    a=1-v;q=a/np.sqrt(k);c=(a+k)/np.sqrt(k)
    C=np.array([[v,c],[c,h]])
    Q=np.array([[0.,q],[-q,0.]])
    return C,Q


def main():
    v,h,k,s,a=sp.symbols('v h k s a',positive=True)
    D=v*h*k-(a+k)**2
    F=a*a*(v+h)/D
    dcheck=sp.factor(sp.diff(F,h)+a*a*((a+k)**2+v*v*k)/D**2)
    g=(s*(a+k)**2+a*a*v)/(s*v*k-a*a)
    inversion=sp.factor(F.subs(h,g)-s)
    assert dcheck==0 and inversion==0
    rng=np.random.default_rng(85109)
    counts={};ratios={};minimum_slack=float('inf')
    for n in range(2,9):
        count=0;minimum_ratio=float('inf');maximum_2d_error=0.
        for _ in range(1500):
            R=rng.normal(size=(n,n));C=R@R.T+0.05*np.eye(n)
            Z=rng.normal(size=(n,n));Q=(Z-Z.T)*rng.uniform(0.03,1.5)
            e=np.eye(n)[:,0]
            chi=e@C@np.linalg.solve(np.eye(n)+Q,e)
            if not(chi>C[0,0]>0):continue
            C/=chi;A=(np.eye(n)+Q)@np.linalg.inv(C)
            z=np.linalg.solve(A.T,e)
            vv=C[0,0];hh=np.trace(C)-vv;kk=np.dot(z,z)-1
            ss=np.trace(Q@np.linalg.solve(C,Q.T))
            dd=vv*hh*kk-(1-vv+kk)**2
            assert kk>0 and dd>0
            bound=frontier(vv,hh,kk);ratio=ss/bound
            assert ratio>=1-1e-7
            if n==2:assert abs(ratio-1)<1e-7
            minimum_ratio=min(minimum_ratio,float(ratio))
            maximum_2d_error=max(maximum_2d_error,abs(float(ratio)-1))
            minimum_slack=min(minimum_slack,float(ss*vv*kk-(1-vv)**2))
            count+=1
        counts[n]=count
        ratios[n]={'minimum_entropy_over_frontier':minimum_ratio}
        if n==2:ratios[n]['maximum_relative_equality_error']=maximum_2d_error
    examples=[]
    for vv in [0.05,0.3,0.8]:
        for kk in [0.1,1.,10.]:
            aa=1-vv
            hh=1.5*(aa+kk)**2/(vv*kk)
            minimum=frontier(vv,hh,kk)
            for factor in [1.,1.5,4.]:
                ss=factor*minimum
                gg=(ss*(aa+kk)**2+aa*aa*vv)/(ss*vv*kk-aa*aa)
                if factor==1:
                    C,Q=plane(vv,hh,kk)
                else:
                    C2,Q2=plane(vv,gg,kk)
                    C=np.zeros((3,3));C[:2,:2]=C2;C[2,2]=hh-gg
                    Q=np.zeros((3,3));Q[:2,:2]=Q2
                n=len(C);e=np.eye(n)[:,0];A=(np.eye(n)+Q)@np.linalg.inv(C)
                z=np.linalg.solve(A.T,e)
                sigma=np.trace(Q@np.linalg.solve(C,Q.T))
                assert np.linalg.eigvalsh(C).min()>0
                assert np.linalg.eigvals(A).real.min()>0
                assert abs(e@z-1)<1e-8
                assert abs(np.dot(z,z)-1-kk)<1e-7
                assert abs(np.trace(C)-vv-hh)<1e-7
                assert abs(sigma/ss-1)<1e-7
                examples.append(dict(v=vv,h=hh,k=kk,sigma=ss,n=n,
                    entropy_error=abs(float(sigma/ss)-1)))
    vv=.3;ss=.7;aa=1-vv
    hh=2*aa*(aa+ss*vv+np.sqrt((aa+ss*vv)**2+ss*vv**3))/(ss*vv*vv)
    kk=(vv*hh-2*aa)/2
    C,Q=plane(vv,hh,kk);A=(np.eye(2)+Q)@np.linalg.inv(C)
    e=np.array([1.,0.]);Ai=np.linalg.inv(A);z=np.linalg.solve(A.T,e)
    p0=2*np.dot(z,z)
    assert abs(p0-vv*(hh+2))<1e-8
    assert abs(p0-2*e@Ai@C@e)<1e-8
    scale=1/np.linalg.eigvals(A).real.min()
    average=[]
    for multiplier in [10,100,1000,10000]:
        T=multiplier*scale
        tv=p0-2/T*(e@Ai@Ai@(np.eye(2)-expm(-A*T))@C@e)
        average.append(dict(T=float(T),T_variance=float(tv),limit=float(p0),relative_error=float(abs(tv/p0-1))))
    assert average[-1]['relative_error']<1e-3
    report=dict(status='passed',seed=85109,
        environment=dict(python=platform.python_version(),numpy=np.__version__,sympy=sp.__version__),
        meaning='Finite symbolic/numerical diagnostics, not proof or novelty certification.',
        symbolic_identities=dict(derivative=str(dcheck),entropy_inverse=str(inversion)),
        accepted_counts=counts,total_accepted=sum(counts.values()),entropy_ratios=ratios,
        minimum_sigma_v_k_minus_a_squared=minimum_slack,
        exact_epigraph_constructions=examples,
        mean_estimation_example=dict(v=vv,h=float(hh),k=float(kk),sigma=ss,P0=float(p0),finite_T=average))
    Path(__file__).with_name('four_resource_results.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print(json.dumps({k:report[k] for k in ('status','symbolic_identities','accepted_counts','total_accepted','entropy_ratios','minimum_sigma_v_k_minus_a_squared')},indent=2))


if __name__=='__main__':
    main()
