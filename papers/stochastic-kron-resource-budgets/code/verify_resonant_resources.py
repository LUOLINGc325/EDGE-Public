"""Finite scientific checks for the candidate resonant-resource theorems.

Exact identities are checked with SymPy; random cases use NumPy/SciPy and
are explicitly diagnostic, not universal proofs or Lean certification.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import solve_continuous_lyapunov
import sympy as sp


def sqroot(a):
    d, u = np.linalg.eigh(a)
    assert np.min(d) > 0
    return (u * np.sqrt(d)) @ u.T


def covariance(b, h, q):
    z = b - 1j * h
    assert np.min(np.real(np.linalg.eigvals(z))) > 1e-10
    x = solve_continuous_lyapunov(z, q)
    assert np.linalg.norm(x-x.conj().T) < 1e-9 * max(1., np.linalg.norm(x))
    return x


def symbolic_checks():
    x, a = sp.symbols('x a', real=True)
    f = (1-x*x+a)/((1+x)*(1+2*x-3*x*x+a))
    p = -3*x**4+(8*a+6)*x*x-(a+1)*(a+3)
    den = (1+x)**2*(1+2*x-3*x*x+a)**2
    assert sp.cancel(sp.diff(f, x)-p/den) == 0
    assert sp.expand(p.subs(x, 1)-a*(4-a)) == 0
    assert sp.expand(sp.diff(p, x)-4*x*(4*a+3-3*x*x)) == 0
    w, k, u, v, wx, wz, dd = sp.symbols('w k u v wx wz dd', real=True)
    # Exact square completion with dd^2 = w^2 - k*wx^2 - wz^2.
    D = w+dd
    num = (w-k*wx*u-wz*v)-D/2*(1-k*u*u-v*v)
    rhs = D/2*(k*(u-wx/D)**2+(v-wz/D)**2)
    rem = sp.factor(num-rhs)
    assert sp.cancel(rem-(-dd**2+w**2-k*wx**2-wz**2)/(2*(w+dd))) == 0
    # Exact rational matrices directly substituted into the Lyapunov equation.
    rational_cases = 0
    for gn in [1, 2, 3]:
        g = sp.Rational(gn)
        for en in [0, 1, 2, 3, 4]:
            e = g*sp.Rational(en, 4)
            for on in [1, 2, 3, 7]:
                om = sp.Rational(on, 3)
                b = g+e
                r = -2*e/b
                kap = b*b/(b*b+om*om)
                xx = 1/(b*(1-kap*r*r))
                uu = -kap*r*xx
                vv = om/b*kap*r*xx
                X = sp.Matrix([[xx, uu-sp.I*vv],[uu+sp.I*vv, xx]])
                B = sp.Matrix([[(g+e)/2, -e],[-e, (g+e)/2]])
                H = sp.diag(om/2,-om/2)
                Z = B-sp.I*H
                residual = Z*X+X*Z.conjugate().T-sp.eye(2)
                assert all(sp.simplify(t)==0 for t in residual)
                W = sp.Matrix([[1,-1],[-1,1]])
                target = 2*((g+e)*(g-e)+om*om)/((g+e)*((g-e)*(g+3*e)+om*om))
                assert sp.simplify(sp.trace(W*X)-target)==0
                rational_cases += 1
    return {'scalar_symbolic_identities': 4, 'rational_lyapunov_and_objective_cases': rational_cases}


def random_general_checks(rng):
    max_identity_rel = 0.
    max_penalty_slack_violation = 0.
    cases = 0
    boundary_cases = 0
    for d in range(2, 8):
        for it in range(40):
            g = rng.uniform(.3, 4.)
            z = rng.normal(size=(d,d))
            h = (z+z.T)/2
            qb = rng.normal(size=(d,d)); q = qb@qb.T+.4*np.eye(d)
            wb = rng.normal(size=(d,d)); w = wb@wb.T+.4*np.eye(d)
            # Include rank-deficient real damping without using any positive
            # lower eigenvalue assumption. Random H generically supplies stability.
            rank = 1 if it % 4 == 0 else d
            bb = rng.normal(size=(d,rank)); b = bb@bb.T
            b *= g/np.trace(b)
            x = covariance(b,h,q)
            sw = sqroot(w)
            a = sqroot(sw@q@sw)
            si = np.linalg.inv(sw)
            ss = np.trace(a)
            xs = ss/(2*g)*si@a@si
            js = ss*ss/(2*g)
            j = np.trace(w@x).real
            e = x-xs
            rhs = np.trace(w@e@np.linalg.solve(x,e)).real
            max_identity_rel = max(max_identity_rel, abs(j-js-rhs)/max(1.,j))
            assert abs(j-js-rhs) <= 2e-8 * max(1.,j)
            comm = h@xs-xs@h
            eig_h = np.linalg.eigvalsh(h)
            hh = eig_h[-1]-eig_h[0]
            ww = np.min(np.linalg.eigvalsh(w))
            D = ww*ww*np.linalg.norm(comm, 'fro')**2/(hh*hh+g*g)
            viol = D-j*(j-js)
            max_penalty_slack_violation = max(max_penalty_slack_violation, viol)
            assert viol <= 2e-8 * max(1.,j*j)
            V = x.imag
            assert np.linalg.norm(b@V+V@b,'fro') <= g*np.linalg.norm(V,'fro')+1e-8*max(1.,np.linalg.norm(x))
            cases += 1
            boundary_cases += (rank < d)
    return {'cases': cases, 'rank_deficient_damping_cases': boundary_cases,
            'max_loss_identity_relative_residual': max_identity_rel,
            'max_general_gap_violation': max_penalty_slack_violation}


def two_mode_checks(rng):
    cases=0
    competitors=0
    max_formula_relative_error=0.
    for _ in range(160):
        b = rng.uniform(.2, 4.)
        om = rng.uniform(-8., 8.)
        wb = rng.normal(size=(2,2)); w = wb@wb.T+.2*np.eye(2)
        w0=np.trace(w)/2; wz=(w[0,0]-w[1,1])/2; wx=w[0,1]
        kap=b*b/(b*b+om*om)
        D=w0+np.sqrt(w0*w0-wz*wz-kap*wx*wx)
        r=wx/D; s=wz/D
        B=b/2*np.array([[1+s,r],[r,1-s]])
        H=np.diag([om/2,-om/2])
        j=np.trace(w@covariance(B,H,np.eye(2))).real
        err=abs(j-D/b)/max(1.,j)
        max_formula_relative_error=max(max_formula_relative_error,err)
        assert err<1e-9
        for _ in range(30):
            radius=.999*np.sqrt(rng.random()); angle=rng.uniform(-np.pi,np.pi)
            rr=radius*np.cos(angle); ss=radius*np.sin(angle)
            BB=b/2*np.array([[1+ss,rr],[rr,1-ss]])
            jj=np.trace(w@covariance(BB,H,np.eye(2))).real
            assert jj>=j-1e-8*max(1.,j)
            competitors+=1
        cases+=1
    return {'optimizer_cases':cases,'finite_competitor_cases':competitors,
            'max_formula_relative_error':max_formula_relative_error}


def physical_graph_checks(rng):
    W=np.array([[1.,-1.],[-1.,1.]])
    max_formula_error=0.
    phase_cases=0
    split_competitors=0
    graph_competitors=0
    for g in [.3,1.,2.5]:
        for r in [.001,.01,.05,.2,.5,1.,1.9,2.,2.1,3.,10.]:
            om=g*r
            a=r*r
            if a<4:
                xe=np.sqrt(1+4*a/3-np.sqrt(a*(13*a+12))/3)
            else:
                xe=1.
            e=g*xe
            H=np.diag([om/2,-om/2])
            B=np.array([[(g+e)/2,-e],[-e,(g+e)/2]])
            j=np.trace(W@covariance(B,H,np.eye(2))).real
            expected=2*((g+e)*(g-e)+om*om)/((g+e)*((g-e)*(g+3*e)+om*om))
            max_formula_error=max(max_formula_error,abs(j-expected)/max(1.,j))
            assert abs(j-expected)<2e-8*max(1.,j)
            for ee in np.linspace(0,g,101):
                B0=np.array([[(g+ee)/2,-ee],[-ee,(g+ee)/2]])
                jj=np.trace(W@covariance(B0,H,np.eye(2))).real
                assert jj>=j-2e-7*max(1.,j)
                graph_competitors+=1
                if ee<g:
                    frac=rng.uniform(.03,.97)
                    s1=(g-ee)*frac; s2=g-ee-s1
                    Ba=np.array([[s1+ee,-ee],[-ee,s2+ee]])
                    ja=np.trace(W@covariance(Ba,H,np.eye(2))).real
                    assert ja>=jj-1e-7*max(1.,ja)
                    split_competitors+=1
            phase_cases+=1
    return {'phase_cases':phase_cases,'edge_competitor_cases':graph_competitors,
            'asymmetric_shunt_competitor_cases':split_competitors,
            'max_graph_formula_relative_error':max_formula_error}


def main():
    rng=np.random.default_rng(202611293)
    result={'status':'passed','scope':'finite exact algebra and floating-point diagnostics; not universal proof or Lean',
            'symbolic':symbolic_checks(),
            'general_gap':random_general_checks(rng),
            'two_mode':two_mode_checks(rng),
            'physical_graph':physical_graph_checks(rng)}
    p=Path(__file__).resolve().parent
    result['script_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    out=p/'RESONANT_CHECKS.json'
    out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
