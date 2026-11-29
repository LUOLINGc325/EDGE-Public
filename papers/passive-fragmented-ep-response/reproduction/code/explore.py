#!/usr/bin/env python3
"""Finite exploratory checks for fixed-loss-spectrum exceptional-point response.

These floating point computations are diagnostics, not universal proofs or
certified global optima. SymPy checks at the end are exact algebraic examples.
No Lean implementation or gate admission is implied.
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import numpy as np
import scipy
from scipy.linalg import expm
from scipy.optimize import brentq, minimize
import sympy as sp


BASE = Path(__file__).resolve().parents[1]
SEED = 20261129


def dual_value_gradient(z, a):
    """Smooth Jacobi spectral-support minimization, product weights = 1."""
    n = len(a)
    m = n - 1
    theta = np.r_[z[:m-1], -sum(z[:m-1])]
    weights = np.exp(theta)
    diagonal = np.r_[z[m-1:], -sum(z[m-1:])]
    B = np.diag(diagonal) + np.diag(weights, 1) + np.diag(weights, -1)
    eig, U = np.linalg.eigh(B)
    U = U[:, ::-1]
    eig = eig[::-1]
    A = (U * a) @ U.T
    f = float(a @ eig)
    edge_gradient = 2 * weights * np.diag(A, 1)
    grad = np.r_[edge_gradient[:-1] - edge_gradient[-1],
                 np.diag(A)[:-1] - A[-1, -1]]
    return f, grad, A, B, weights


def solve_dual(loss):
    loss = np.sort(np.asarray(loss, dtype=float))[::-1]
    n = len(loss)
    a = loss - loss.mean()
    z0 = np.zeros(2*n-3)
    res = minimize(lambda z: dual_value_gradient(z, a)[:2], z0,
                   method='BFGS', jac=True,
                   options={'gtol': 2e-11, 'maxiter': 2000})
    f, grad, A, B, w = dual_value_gradient(res.x, a)
    edge = np.diag(A, 1)
    predicted = (f/(2*(n-1))) ** (n-1)
    return {
        'success': bool(res.success), 'message': str(res.message),
        'iterations': int(res.nit), 'loss_spectrum': loss.tolist(),
        'support_value': f, 'response_candidate': (f/(n-1))**(n-1),
        'product_candidate': predicted,
        'attaining_product': float(np.prod(edge)),
        'gradient_max_abs': float(np.max(abs(grad))),
        'diagonal_max_abs': float(np.max(abs(np.diag(A)))),
        'spectrum_max_abs_error': float(np.max(abs(np.linalg.eigvalsh(A)[::-1]-a))),
        'reversal_max_abs_error': float(np.max(abs(A-A[::-1, ::-1]))),
        'weights_product_error': abs(float(np.prod(w))-1),
        'edge_equalization_error': float(np.ptp(w*edge)),
        'A': A.tolist(), 'B': B.tolist(), 'weights': w.tolist(),
    }


def symmetric_from_variables(v, n):
    M = np.zeros((n,n))
    pairs = list(zip(*np.triu_indices(n, 1)))
    for x,(i,j) in zip(v,pairs):
        M[i,j] = M[j,i] = x
    return M


def solve_orbitope(loss):
    """Independent primal Ky Fan constraints, using SLSQP numerical solver."""
    loss = np.sort(np.asarray(loss, dtype=float))[::-1]
    n = len(loss)
    a = loss - loss.mean()
    pairs = list(zip(*np.triu_indices(n, 1)))
    edge_positions = [pairs.index((i,i+1)) for i in range(n-1)]
    targets = np.cumsum(a)[:-1]
    scale = max(abs(a))
    x0 = np.zeros(len(pairs))
    x0[edge_positions] = min(targets)/(4*n)
    def fun(x):
        edges = x[edge_positions]
        grad = np.zeros_like(x)
        grad[edge_positions] = -1/edges
        return float(-sum(np.log(edges))), grad
    def constraints(x):
        return targets - np.cumsum(np.linalg.eigvalsh(symmetric_from_variables(x,n))[::-1])[:-1]
    bounds = [(1e-12*scale, None) if j in edge_positions else (None,None)
              for j in range(len(pairs))]
    res = minimize(fun, x0, jac=True, method='SLSQP', bounds=bounds,
                   constraints={'type':'ineq', 'fun':constraints},
                   options={'ftol': 2e-12, 'maxiter': 3000})
    A = symmetric_from_variables(res.x,n)
    return {
        'success': bool(res.success), 'message': str(res.message),
        'iterations': int(res.nit), 'product': float(np.prod(res.x[edge_positions])),
        'response': float(2**(n-1)*np.prod(res.x[edge_positions])),
        'min_kyfan_slack': float(min(constraints(res.x))),
        'spectrum_max_abs_error': float(max(abs(np.linalg.eigvalsh(A)[::-1]-a))),
        'reversal_max_abs_error': float(np.max(abs(A-A[::-1, ::-1]))),
        'A': A.tolist(),
    }


def constant_diagonal_seed(loss, rng, complex_case=False):
    n=len(loss)
    X=rng.normal(size=(n,n))
    if complex_case:
        X=X+1j*rng.normal(size=(n,n))
    Q,_=np.linalg.qr(X)
    M=(Q*np.asarray(loss))@Q.conj().T
    mean=float(np.mean(loss))
    for i in range(n-1):
        if abs(M[i,i].real-mean)<1e-12:
            continue
        candidates=[j for j in range(i+1,n)
                    if (M[i,i].real-mean)*(M[j,j].real-mean)<0]
        if not candidates:
            if abs(M[i,i].real-mean)<1e-9:
                continue
            raise ArithmeticError('No balancing coordinate')
        j=candidates[0]
        a,b,x=M[i,i].real,M[j,j].real,M[i,j].real
        def f(theta):
            c,s=np.cos(theta),np.sin(theta)
            return c*c*a+s*s*b+2*c*s*x-mean
        theta=brentq(f,0,np.pi/2,xtol=5e-15)
        c,s=np.cos(theta),np.sin(theta)
        R=np.eye(n)
        R[i,i]=R[j,j]=c
        R[i,j]=s
        R[j,i]=-s
        M=R@M@R.T
    return M


def orbit_matrix(z, seed, complex_case):
    n=len(seed)
    X=np.zeros((n,n),dtype=complex if complex_case else float)
    pairs=list(zip(*np.triu_indices(n,1)))
    for k,(i,j) in enumerate(pairs):
        value=z[k] if not complex_case else z[2*k]+1j*z[2*k+1]
        X[i,j]=value
        X[j,i]=-np.conjugate(value)
    U=expm(X)
    return U@seed@U.conj().T


def solve_orbit(loss, starts=3, complex_case=False):
    loss=np.sort(np.asarray(loss,dtype=float))[::-1]
    n=len(loss)
    rng=np.random.default_rng(SEED+n+(17 if complex_case else 0))
    outcomes=[]
    for trial in range(starts):
        seed=constant_diagonal_seed(loss,rng,complex_case)
        k=n*(n-1)//2*(2 if complex_case else 1)
        def fun(z):
            e=abs(np.diag(orbit_matrix(z,seed,complex_case),1))
            return -float(np.sum(np.log(np.maximum(e,1e-200))))
        def cons(z):
            return np.diag(orbit_matrix(z,seed,complex_case)).real[:-1]-loss.mean()
        res=minimize(fun,np.zeros(k),method='SLSQP',constraints={'type':'eq','fun':cons},
                     options={'ftol':2e-11,'maxiter':500})
        G=orbit_matrix(res.x,seed,complex_case)
        outcomes.append({
            'success':bool(res.success),'message':str(res.message),'iterations':int(res.nit),
            'product':float(np.prod(abs(np.diag(G,1)))),
            'diagonal_max_abs_error':float(np.max(abs(np.diag(G).real-loss.mean()))),
            'spectrum_max_abs_error':float(np.max(abs(np.linalg.eigvalsh(G)[::-1]-loss))),
        })
    return {'complex':complex_case,'starts':starts,'trials':outcomes,
            'best_feasible_product':max((v['product'] for v in outcomes
                                        if v['diagonal_max_abs_error']<1e-7),default=None)}


def exact_examples():
    r=sp.sqrt(sp.Rational(2,3)); s=sp.sqrt(sp.Rational(1,3))
    S=sp.Matrix([[0,r,0,-s],[r,0,s,0],[0,s,0,r],[-s,0,r,0]])
    assert S*S==sp.eye(4)
    assert S.trace()==0
    char=sp.factor(S.charpoly().as_expr())
    assert char==(sp.Symbol('lambda')-1)**2*(sp.Symbol('lambda')+1)**2
    T=sp.zeros(4)
    for i in range(4):
        for j in range(i+1,4):T[i,j]=-2*sp.I*S[i,j]
    assert T**4==sp.zeros(4)
    assert T**3!=sp.zeros(4)
    coefficient=sp.simplify(sp.Abs((T**3)[0,3]))
    assert coefficient==16*sp.sqrt(3)/9
    # Endpoint-only data fail: these two spectra have gamma=1, min=0,max=2.
    # Exact balanced spectrum above gives value 16/(3sqrt3).
    checks=[]
    for n in range(2,10):
        m=n-1
        p=[sp.Rational(1,2*m)]+[sp.Rational(1,m)]*(n-2)+[sp.Rational(1,2*m)]
        u=sp.Matrix([sp.sqrt(x) for x in p])
        v=sp.Matrix([(-1)**i*sp.sqrt(x) for i,x in enumerate(p)])
        assert (u.T*u)[0]==1 and (v.T*v)[0]==1
        assert sp.simplify((u.T*v)[0])==0
        A=sp.simplify(u*u.T-v*v.T)
        assert all(A[i,i]==0 for i in range(n))
        assert sp.simplify(A**3-A)==sp.zeros(n)
        assert A.rank()==2
        product=sp.prod(A[i,i+1] for i in range(m))
        response=sp.simplify(2**m*product)
        expected=sp.Rational(2**(2*m-1),m**m)
        assert response==expected
        checks.append({'n':n,'response':str(response),'weights':[str(x) for x in p],
                       'rank_two':True,'spectrum_plus_one_minus_one_other_zero':True})
    return {'centered_rank_two_all_order_examples':checks,'balanced_ep4':{
        'loss_spectrum':[2,2,0,0], 'S':[[str(x) for x in row] for row in S.tolist()],
        'S_squared_identity':True,'characteristic_polynomial':str(char),
        'nilpotent_index':4,'response':str(coefficient),
        'response_float':float(coefficient),
        'upper_bound_argument':'|S12|^2+|S23|^2<=1 and |S23|^2+|S34|^2<=1; abc<=b(1-b^2)<=2/(3sqrt3)',
    }}


def run(mode):
    spectra=[
        [3,0,0], [2,1,0], [2.5,.5,0],
        [4,0,0,0], [2,2,0,0], [2,1,1,0],
        [3,1,0,0], [2.5,1,.5,0], [1.6,1.2,.8,.4],
        [5,0,0,0,0], [2.5,2.5,0,0,0], [2,2,1,0,0],
        [3,1.5,.5,0,0], [2.4,1.3,.8,.4,.1],
    ]
    if mode=='quick':spectra=spectra[:9]
    report={'schema':'fixed-loss-exploratory-diagnostics-v1','mode':mode,
            'seed':SEED,'numpy':np.__version__,'scipy':scipy.__version__,'sympy':sp.__version__,
            'scope':'finite floating-point diagnostics; not global numerical certification or a universal theorem',
            'exact':exact_examples(),'cases':[]}
    destination=BASE/'results'/'exploration.json'
    destination.parent.mkdir(parents=True,exist_ok=True)
    if destination.exists():
        old=json.loads(destination.read_text())
        if 'runs' in old:
            history=old
        else:
            history={'schema':'fixed-loss-exploratory-diagnostics-history-v1','runs':[old]}
    else:
        history={'schema':'fixed-loss-exploratory-diagnostics-history-v1','runs':[]}
    history['runs'].append(report)
    for spectrum in spectra:
        tic=time.monotonic()
        case={'loss_spectrum':spectrum,'dual':solve_dual(spectrum)}
        if mode!='dual':
            case['orbitope']=solve_orbitope(spectrum)
        if mode=='full' and len(spectrum)>=4:
            case['real_orbit']=solve_orbit(spectrum,starts=2,complex_case=False)
            case['complex_orbit']=solve_orbit(spectrum,starts=2,complex_case=True)
        case['elapsed_seconds']=time.monotonic()-tic
        report['cases'].append(case)
        destination.write_text(json.dumps(history,indent=2)+'\n')
        print(json.dumps({'spectrum':spectrum,'response':case['dual']['response_candidate'],
                         'gradient':case['dual']['gradient_max_abs'],
                         'primal_response':case.get('orbitope',{}).get('response'),
                         'primal_status':case.get('orbitope',{}).get('success'),
                         'seconds':case['elapsed_seconds']}),flush=True)
    return report


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--mode',choices=['quick','dual','full'],default='quick')
    run(parser.parse_args().mode)
