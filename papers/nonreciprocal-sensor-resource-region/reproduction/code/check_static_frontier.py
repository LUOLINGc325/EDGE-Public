#!/usr/bin/env python3
"""Finite diagnostics for the static OU resource frontier; not a proof.

Run: python3 check_static_frontier.py
Writes static_frontier_results.json alongside this source.
"""
from pathlib import Path
import json
import platform
import numpy as np
import sympy as sp


def main():
    v, h, a, t = sp.symbols('v h a t', positive=True)
    b = v*h - 2*a
    D = -t*t + b*t - a*a
    f = t*t*(v+h)/D
    S = 4*a*a*(v+h)/(v*h*(v*h-4*a))
    deficit = sp.factor(f-S-(v+h)*(b*t-2*a*a)**2/(D*(b*b-4*a*a)))
    derivative = sp.factor(sp.diff(S,h)+4*a*a*(h*h+2*v*h-4*a)/(h*h*(v*h-4*a)**2))
    assert deficit == 0
    assert derivative == 0
    rng = np.random.default_rng(947331)
    counts = {}
    minimum_ratio = float('inf')
    minimum_floor_ratio = float('inf')
    for n in range(2, 9):
        accepted = 0
        for _ in range(4000):
            R = rng.normal(size=(n,n))
            C = R@R.T + 0.02*np.eye(n)
            Z = rng.normal(size=(n,n))
            Q = (Z-Z.T)*rng.uniform(0.03, 1.5)
            e = np.eye(n)[:,0]
            chi = e@C@np.linalg.solve(np.eye(n)+Q,e)
            if not (chi > C[0,0] > 0):
                continue
            C = C/chi
            vv = C[0,0]
            hh = np.trace(C)-vv
            sigma = np.trace(Q.T@Q@np.linalg.inv(C))
            aa = 1-vv
            assert vv*hh > 4*aa-1e-9
            bound = 4*aa*aa*(vv+hh)/(vv*hh*(vv*hh-4*aa))
            ratio = sigma/bound
            assert ratio >= 1-1e-7, (n, ratio)
            minimum_ratio = min(minimum_ratio, ratio)
            minimum_floor_ratio = min(minimum_floor_ratio, vv*hh/(4*aa))
            accepted += 1
        counts[n] = accepted
    equalities = []
    for vv in [0.01, 0.1, 0.3, 0.8, 0.99]:
        for ss in [0.001, 0.1, 1., 10., 1000.]:
            aa = 1-vv
            zz = np.sqrt((aa+ss*vv)**2+ss*vv**3)
            hh = 2*aa*(aa+ss*vv+zz)/(ss*vv**2)
            tt = ss*vv*aa/(aa+zz)
            cc = (aa+tt)/np.sqrt(tt)
            C = np.array([[vv,cc],[cc,hh]])
            Q = np.array([[0,np.sqrt(tt)],[-np.sqrt(tt),0]])
            A = (np.eye(2)+Q)@np.linalg.inv(C)
            c_eig_min = float(np.min(np.linalg.eigvalsh(C)))
            a_real_min = float(np.min(np.real(np.linalg.eigvals(A))))
            chi = float(np.linalg.inv(A)[0,0])
            sigma = float(np.trace(Q.T@Q@np.linalg.inv(C)))
            assert c_eig_min > 0
            assert a_real_min > 0
            assert abs(chi-1) < 1e-7, (vv,ss,chi)
            assert abs(sigma/ss-1) < 1e-7, (vv,ss,sigma)
            equalities.append(dict(v=vv,s=ss,h=hh,t=tt,c=cc,
                covariance_min_eigenvalue=c_eig_min,
                drift_min_real_eigenvalue=a_real_min,
                response=chi,entropy_rate=sigma,
                response_error=abs(chi-1),entropy_relative_error=abs(sigma/ss-1)))
    report = dict(
        purpose='Finite numerical/symbolic diagnostics only; not a continuum proof or novelty audit.',
        status='passed',
        environment=dict(python=platform.python_version(),numpy=np.__version__,sympy=sp.__version__),
        seed=947331,
        symbolic_identities=dict(scalar_deficit=str(deficit),frontier_derivative=str(derivative)),
        raw_draws_per_dimension=4000,
        accepted_counts=counts,
        total_accepted=sum(counts.values()),
        minimum_entropy_over_bound=minimum_ratio,
        minimum_geometric_floor_ratio=minimum_floor_ratio,
        equality_construction_count=len(equalities),
        equality_constructions=equalities,
    )
    target=Path(__file__).with_name('static_frontier_results.json')
    target.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print(json.dumps({k:report[k] for k in (
        'status','symbolic_identities','accepted_counts','total_accepted',
        'minimum_entropy_over_bound','minimum_geometric_floor_ratio',
        'equality_construction_count')},indent=2))


if __name__ == '__main__':
    main()
