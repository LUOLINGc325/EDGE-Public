#!/usr/bin/env python3
"""Reproducible diagnostics and exact scope counterexamples for the OU ring theorem.
All covariances solve A C + C A^T + 2 diag(d) = 0 unless stated otherwise.
Numerical checks support the written proof; they do not prove nonlinear CRN claims.
"""
import argparse
import json
from itertools import combinations
from pathlib import Path
import numpy as np
import scipy
from scipy.linalg import solve_continuous_lyapunov
from scipy.optimize import brentq
import sympy as sp
import mpmath as mp

SEED = 20261129


def canonical_sym(a, K):
    n = len(a)
    A = -sp.diag(*a)
    for i in range(1, n):
        A[i, i-1] = 1
    A[0, n-1] = -K
    return A


def compound_sym(A):
    n = A.rows
    pairs = list(combinations(range(n), 2))
    lookup = {p: k for k, p in enumerate(pairs)}
    E = sp.zeros(len(pairs))
    for col, (i, j) in enumerate(pairs):
        for k in range(n):
            if k != j:
                pair = tuple(sorted((k, j)))
                E[lookup[pair], col] += A[k, i] * (1 if k < j else -1)
            if k != i:
                pair = tuple(sorted((i, k)))
                E[lookup[pair], col] += A[k, j] * (1 if i < k else -1)
    return E, pairs


def exact_lyap(A, Q):
    n = A.rows
    syms = sp.symbols('v:' + str(n*(n+1)//2))
    C = sp.zeros(n)
    count = 0
    for i in range(n):
        for j in range(i, n):
            C[i,j] = C[j,i] = syms[count]
            count += 1
    residual = A*C + C*A.T + Q
    solution = sp.solve([residual[i,j] for i in range(n) for j in range(i,n)], syms)
    if len(solution) != len(syms):
        raise RuntimeError('Lyapunov equation did not have a unique exact solution')
    return C.subs(solution)


def exact_compound_check(a, K, pair):
    i,j = pair
    a2 = [a[i], a[j]] + [a[k] for k in range(len(a)) if k not in pair]
    A = canonical_sym(a2, K)
    E, pairs = compound_sym(A)
    source = pairs.index((0,1))
    dest = pairs.index((1,len(a)-1))
    u_compound = sp.cancel(K * (-E).inv()[dest,source])
    Q = sp.zeros(len(a)); Q[0,0] = 1
    P = exact_lyap(A, Q)  # integral exp(A t)e1e1' exp(A' t)dt
    w = sp.zeros(len(a),1); w[0]=1; w[1]=-a2[1]
    u_energy = sp.cancel(2*(a2[0]+a2[1])*(w.T*P*w)[0] - 1)
    assert sp.cancel(u_compound-u_energy) == 0
    assert u_compound > 0
    assert all(E[r,c] >= 0 for r in range(E.rows) for c in range(E.cols) if r != c)
    return str(u_compound)


def exact_examples():
    R = sp.Rational
    cases = [
        ('equal_three', [R(1)]*3, R(1), [R(1),R(2),R(3)], (0,1)),
        ('heterogeneous_nonadjacent_four', [R(1),R(2),R(3),R(4)], R(6), [R(1),R(3),R(2),R(4)], (0,2)),
        ('heterogeneous_five', [R(1),R(2),R(1),R(3),R(2)], R(1,10), [R(1),R(1,2),R(2),R(3),R(4)], (1,4)),
        ('near_hopf_three', [R(1)]*3, R(7999,1000), [R(1)]*3, (0,2)),
    ]
    out=[]
    for name,a,K,d,pair in cases:
        A=canonical_sym(a,K)
        C=exact_lyap(A,2*sp.diag(*d))
        assert A*C+C*A.T+2*sp.diag(*d) == sp.zeros(len(a))
        leading_minors=[sp.factor(C[:k,:k].det()) for k in range(1,len(a)+1)]
        assert all(v>0 for v in leading_minors)
        i,j=pair
        score=sp.cancel(d[i]/C[i,i]+d[j]/C[j,j])
        bound=a[i]+a[j]
        u=sp.sympify(exact_compound_check(a,K,pair))
        assert score <= bound/(1+u)
        out.append({'name':name,'a':list(map(str,a)),'K':str(K),'d':list(map(str,d)),
            'pair_zero_based':pair,'covariance':[[str(x) for x in row] for row in C.tolist()],
            'score':str(score),'ordinary_bound':str(bound),'compound_u':str(u),
            'strengthened_bound':str(sp.cancel(bound/(1+u))),
            'exact_residual_zero':True,'compound_energy_identity':True,
            'covariance_positive_definite_by_sylvester':True,
            'covariance_leading_principal_minors':list(map(str,leading_minors)),
            'hurwitz_certificate':'positive definite exact covariance and positive Q imply Hurwitz',
            'ordinary_margin':str(sp.cancel(bound-score)),
            'strengthened_margin':str(sp.cancel(bound/(1+u)-score))})
    return out


def mp_lyap(A,Q):
    n=A.rows
    # Independent full vec construction, column-major vectorization.
    L=mp.matrix(n*n); rhs=mp.matrix(n*n,1)
    def ix(i,j): return i+n*j
    for i in range(n):
        for j in range(n):
            row=ix(i,j); rhs[row]=-Q[i,j]
            for k in range(n):
                L[row,ix(k,j)] += A[i,k]
                L[row,ix(i,k)] += A[j,k]
    vec=mp.lu_solve(L,rhs)
    return mp.matrix([[vec[ix(i,j)] for j in range(n)] for i in range(n)])


def high_precision():
    mp.mp.dps=90
    definitions=[
      ('weak_gain_nonadjacent_seven',['1','2','3','1','2','4','1'],'0.000001',['2','3','1','4','2','1','3'],(0,4)),
      ('near_hopf_three',['1','1','1'],'7.999',['1','2','3'],(0,2)),
      ('heterogeneous_nonadjacent_six',['0.5','1','2','3','1.5','4'],'2',['1','3','2','4','1','2'],(1,4)),
    ]
    out=[]
    for name, aa,kk,dd,pair in definitions:
        a=list(map(mp.mpf,aa));K=mp.mpf(kk);d=list(map(mp.mpf,dd));n=len(a)
        A=mp.matrix(n);Q=mp.matrix(n)
        for i in range(n): A[i,i]=-a[i];Q[i,i]=2*d[i]
        for i in range(1,n):A[i,i-1]=1
        A[0,n-1]=-K
        C=mp_lyap(A,Q)
        residual=A*C+C*A.T+Q
        i,j=pair;score=d[i]/C[i,i]+d[j]/C[j,j]
        order=[i,j]+[k for k in range(n) if k not in pair]
        a2=[a[k] for k in order]
        As=canonical_sym(list(map(sp.Rational,map(str,a2))),sp.Rational(kk))
        Es,pairs=compound_sym(As)
        E=mp.matrix([[mp.mpf(str(x)) for x in row] for row in Es.tolist()])
        rhs=mp.matrix(E.rows,1);rhs[pairs.index((0,1))]=1
        col=mp.lu_solve(-E,rhs)
        u_comp=K*col[pairs.index((1,n-1))]
        A2=mp.matrix([[mp.mpf(str(x)) for x in row] for row in As.tolist()])
        Q2=mp.matrix(n);Q2[0,0]=1
        P=mp_lyap(A2,Q2)
        w=mp.matrix(n,1);w[0]=1;w[1]=-a2[1]
        u_energy=2*(a2[0]+a2[1])*(w.T*P*w)[0]-1
        err=abs(u_comp-u_energy)
        assert err < mp.mpf('1e-75')
        assert score <= (a[i]+a[j])/(1+u_comp)
        out.append({'name':name,'working_decimal_digits':90,'a':aa,'K':kk,'d':dd,'pair_zero_based':pair,
          'score':mp.nstr(score,82),'compound_u':mp.nstr(u_comp,82),'energy_u':mp.nstr(u_energy,82),
          'identity_abs_error':mp.nstr(err,8),'lyapunov_max_abs_residual':mp.nstr(max(abs(x) for x in residual),8),
          'ordinary_margin':mp.nstr(a[i]+a[j]-score,82),
          'strengthened_margin':mp.nstr((a[i]+a[j])/(1+u_comp)-score,82)})
    return out


def random_diagnostics(count):
    rng=np.random.default_rng(SEED)
    rows=[];pair_count=0
    for t in range(count):
        n=3+t%10
        a=np.exp(rng.uniform(-2,2,size=n))
        d=np.exp(rng.uniform(-2,2,size=n))
        scale=np.exp(rng.uniform(-1,1,size=n))
        wc=brentq(lambda w:np.arctan(w/a).sum()-np.pi,0,100*float(max(a)),xtol=1e-13)
        gain_crit=float(np.exp(.5*np.log1p((wc/a)**2).sum()))
        fraction=.9999 if t%101==0 else float(np.exp(rng.uniform(np.log(.001),np.log(.97))))
        gain=gain_crit*fraction
        A=-np.diag(a)
        for k in range(n):
            A[k,(k-1)%n]=a[k]*gain**(1/n)*scale[k]/scale[(k-1)%n]*(-1 if k==0 else 1)
        C=solve_continuous_lyapunov(A,-2*np.diag(d))
        residual=np.max(np.abs(A@C+C@A.T+2*np.diag(d)))
        relative_residual=residual/(2*np.linalg.norm(A,np.inf)*np.linalg.norm(C,np.inf)+2*max(d))
        assert relative_residual<1e-10
        ev=np.linalg.eigvals(A)
        assert max(ev.real)<0
        assert min(np.linalg.eigvalsh(C))>0
        scores=[]
        for i,j in combinations(range(n),2):
            score=(d[i]/C[i,i]+d[j]/C[j,j])/(a[i]+a[j])
            scores.append((score,i,j));pair_count+=1
            assert score<=1+1e-9
        best=max(scores)
        rows.append({'case':t,'n':n,'a':a.tolist(),'d':d.tolist(),
            'similarity_scale':scale.tolist(),'normalized_negative_loop_gain':gain,
            'fraction_of_first_hopf_gain':fraction,'max_real_eigenvalue':float(max(ev.real)),
            'max_normalized_pair_score':float(best[0]),'max_pair':[best[1],best[2]],
            'max_abs_lyapunov_residual':float(residual),
            'scaled_lyapunov_residual':float(relative_residual)})
    return {'seed':SEED,'cases':count,'pairs_checked':pair_count,
        'max_normalized_pair_score':max(r['max_normalized_pair_score'] for r in rows),
        'max_abs_lyapunov_residual':max(r['max_abs_lyapunov_residual'] for r in rows),
        'max_scaled_lyapunov_residual':max(r['scaled_lyapunov_residual'] for r in rows),
        'cases_by_n':{str(n):sum(r['n']==n for r in rows) for n in range(3,13)},'rows':rows}


def scope_attacks():
    R=sp.Rational
    # Same valid stable ring, but correlated driving instead of independent driving.
    A=-sp.eye(3)
    for i in range(3):A[i,(i-1)%3]=-R(3,2)
    C=sp.Matrix([[R(1,2) if i==j else R(1,3) for j in range(3)] for i in range(3)])
    D=-(A*C+C*A.T)/2
    assert all(D[i,i]==1 for i in range(3))
    assert all(v>0 for v in D.eigenvals())
    score=1/C[0,0]+1/C[1,1]
    assert score>2
    # Independent Q=2I retained; two feedback cycles replace a single ring.
    An=sp.Matrix([[-1,0,-1],[0,-1,-1],[4,4,-1]])
    Cn=exact_lyap(An,2*sp.eye(3))
    sn=sp.cancel(1/Cn[0,0]+1/Cn[1,1])
    assert sn>2
    return [
      {'name':'correlated_noise_invalidates_bound','changed_hypothesis':'Q has nonzero off-diagonal entries; the ring and stability remain valid',
       'A':[[str(x) for x in row] for row in A.tolist()],
       'Q':[[str(x) for x in row] for row in (2*D).tolist()],
       'C':[[str(x) for x in row] for row in C.tolist()],
       'D_eigenvalues':{str(k):v for k,v in D.eigenvals().items()},
       'A_eigenvalues':{str(k):v for k,v in A.eigenvals().items()},
       'pair_score':str(score),'claimed_ring_independent_bound':'2','exact_stationarity':True},
      {'name':'nonring_topology_invalidates_pair_bound','changed_hypothesis':'two feedback loops share one controller; Q=2I remains independent',
       'A':[[str(x) for x in row] for row in An.tolist()],
       'C':[[str(x) for x in row] for row in Cn.tolist()],
       'A_eigenvalues':{str(k):v for k,v in An.eigenvals().items()},
       'pair_score':str(sn),'claimed_ring_bound':'2','exact_stationarity':True}
    ]


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=Path(__file__).resolve().parent/'verification_results')
    parser.add_argument('--cases',type=int,default=500)
    args=parser.parse_args();args.output.mkdir(parents=True,exist_ok=True)
    outputs={'random_diagnostics':random_diagnostics(args.cases),'exact_examples':exact_examples(),
      'high_precision':high_precision(),'scope_attacks':scope_attacks()}
    for key,value in outputs.items():
        (args.output/(key+'.json')).write_text(json.dumps(value,indent=2,ensure_ascii=False)+'\n')
    summary={'seed':SEED,'random_cases':args.cases,'random_pairs':outputs['random_diagnostics']['pairs_checked'],
      'maximum_random_normalized_pair_score':outputs['random_diagnostics']['max_normalized_pair_score'],
      'maximum_random_lyapunov_residual':outputs['random_diagnostics']['max_abs_lyapunov_residual'],
      'maximum_random_scaled_lyapunov_residual':outputs['random_diagnostics']['max_scaled_lyapunov_residual'],
      'exact_case_count':len(outputs['exact_examples']),'high_precision_case_count':len(outputs['high_precision']),
      'scope_counterexample_count':len(outputs['scope_attacks']),
      'versions':{'numpy':np.__version__,'scipy':scipy.__version__,'sympy':sp.__version__,'mpmath':mp.__version__},
      'interpretation':'All implemented diagnostics and exact identities passed. This is not Lean verification or a proof of the nonlinear countable-state CRN conjecture.'}
    (args.output/'SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))

if __name__=='__main__':main()
