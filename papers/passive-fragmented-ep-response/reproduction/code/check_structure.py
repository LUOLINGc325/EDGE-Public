#!/usr/bin/env python3
"""Independent finite structure and support-gap diagnostics.

Exact rational/algebraic checks are separated from 75-digit floating point
checks. Neither numerical optimization nor finite checks certify a universal
theorem or a proof of the general results.
This script does not modify explore.py or its stored execution records.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import platform
import time

import mpmath as mp
import sympy as sp

BASE = Path(__file__).resolve().parents[1]
mp.mp.dps = 75
TOL = mp.mpf('1e-45')


def textnum(value):
    return mp.nstr(value, 55)


def maxabs(M):
    return max((abs(x) for x in M), default=mp.mpf(0))


def frob2(M):
    return sum(abs(x)**2 for x in M)


def diagmat(xs):
    return mp.diag(list(xs))


def exact_path_case(n):
    t = sp.Rational(3, 7)
    gamma = 3*t
    S = sp.zeros(n)
    for i in range(n-1):
        S[i, i+1] = 1
    A = t*(S+S.T)
    G = gamma*sp.eye(n)+A
    K = -sp.I*t*(S-S.T)
    H = K-sp.I*G
    N = H+sp.I*gamma*sp.eye(n)
    E = sp.zeros(n)
    E[0, n-1] = (-2*sp.I*t)**(n-1)
    x = sp.Symbol('x')
    expected_charpoly = sp.expand(t**n * sp.chebyshevu(n, (x-gamma)/(2*t)))
    conditions = {
        'loss_characteristic_polynomial_chebyshev':
            sp.expand(G.charpoly(x).as_expr()-expected_charpoly) == 0,
        'loss_diagonal_is_gamma': all(G[i, i] == gamma for i in range(n)),
        'strict_loss_diagonal_dominance': all(
            G[i, i] > sum(abs(G[i, j]) for j in range(n) if j != i)
            for i in range(n)),
        'passive_decomposition': sp.I*(H-H.conjugate().T)/2 == G,
        'coherent_part_hermitian': K.conjugate().T == K,
        'nilpotent_index_n': N**n == sp.zeros(n) and N**(n-1) != sp.zeros(n),
        'highest_power_exact': N**(n-1) == E,
        'response_exact': sp.Abs(E[0,n-1]) == (2*t)**(n-1),
        'frobenius_budget_exact': sp.trace(A*A) == 2*(n-1)*t*t,
    }
    assert all(conditions.values())
    return {
        'n': n, 't': str(t), 'gamma': str(gamma),
        'exact_response': str((2*t)**(n-1)), 'checks': conditions,
        'number_of_boolean_checks': len(conditions),
    }


def sine_basis_case(n):
    t = mp.mpf(3)/7
    gamma = 3*t
    theta = mp.pi/(n+1)
    S = mp.zeros(n)
    for i in range(n-1):
        S[i, i+1] = 1
    A = t*(S+S.T)
    G = gamma*mp.eye(n)+A
    K = -1j*t*(S-S.T)
    H = K-1j*G
    U = mp.matrix([[mp.sqrt(mp.mpf(2)/(n+1))*mp.sin((r+1)*(j+1)*theta)
                    for j in range(n)] for r in range(n)])
    mu = [gamma+2*t*mp.cos((j+1)*theta) for j in range(n)]
    transformed_K = U.T*K*U
    formula = mp.zeros(n)
    same_parity_pairs = 0
    opposite_parity_pairs = 0
    for j in range(n):
        for k in range(n):
            if (j-k) % 2 == 0:
                same_parity_pairs += 1
            else:
                opposite_parity_pairs += 1
                # Signed version fixed by the displayed sine basis convention.
                formula[j,k] = 1j*4*t/(n+1)*mp.sin((j+1)*theta)*mp.sin((k+1)*theta)/(
                    mp.cos((j+1)*theta)-mp.cos((k+1)*theta))
    phase = diagmat([1j if (j+1)%2 else 1 for j in range(n)])
    reciprocal_K = phase.H*transformed_K*phase
    physical_H = reciprocal_K-1j*diagmat(mu)
    shift = physical_H+1j*gamma*mp.eye(n)
    residuals = {
        'sine_basis_orthogonality': maxabs(U.T*U-mp.eye(n)),
        'loss_diagonalization': maxabs(U.T*G*U-diagmat(mu)),
        'signed_coherent_entry_formula': maxabs(transformed_K-formula),
        'real_reciprocal_couplings': max(abs(mp.im(x)) for x in reciprocal_K),
        'symmetric_reciprocal_couplings': maxabs(reciprocal_K-reciprocal_K.T),
        'unitary_similarity_of_full_H': maxabs(physical_H-phase.H*U.T*H*U*phase),
        'nilpotency_in_independent_loss_basis': maxabs(shift**n),
        'highest_power_frobenius_norm':
            abs(mp.sqrt(frob2(shift**(n-1)))-(2*t)**(n-1)),
    }
    # The highest power is rank one by the exact triangular identity and
    # similarity. Therefore its Frobenius and operator norms coincide.
    edge_min = min(abs(reciprocal_K[j,k]) for j in range(n) for k in range(n)
                   if (j-k)%2)
    assert all(x < TOL for x in residuals.values())
    assert min(mu) > 0 and edge_min > 0
    return {
        'n': n, 'precision_decimal_digits': mp.mp.dps,
        'loss_eigenvalues': [textnum(x) for x in mu],
        'same_parity_entries_checked': same_parity_pairs,
        'opposite_parity_entries_checked': opposite_parity_pairs,
        'smallest_cross_parity_coupling_modulus': textnum(edge_min),
        'residuals': {k:textnum(v) for k,v in residuals.items()},
        'tolerance': str(TOL), 'all_tolerance_checks_pass': True,
        'scope': '75-digit floating point sine-basis identities, not interval certification',
    }


def spectral_data(z, a):
    n = len(a)
    m = n-1
    logs = list(z[:m-1])+[-sum(z[:m-1])]
    weights = [mp.exp(x) for x in logs]
    diagonal = list(z[m-1:])+[-sum(z[m-1:])]
    B = diagmat(diagonal)
    for i in range(m):
        B[i,i+1] = B[i+1,i] = weights[i]
    eig, U = mp.eigsy(B)
    beta = [eig[n-1-j] for j in range(n)]
    Q = mp.matrix([[U[i,n-1-j] for j in range(n)] for i in range(n)])
    A = Q*diagmat(a)*Q.T
    f = sum(a[j]*beta[j] for j in range(n))
    edge_scores = [2*weights[i]*A[i,i+1] for i in range(m)]
    grad = [edge_scores[i]-edge_scores[-1] for i in range(m-1)]+[
        A[i,i]-A[n-1,n-1] for i in range(n-1)]
    return A, B, beta, f, grad, weights


def refined_generic_case(loss, initial_B):
    n=len(loss)
    m=n-1
    mean=sum(loss)/n
    a=[x-mean for x in loss]
    z0=[mp.log(mp.mpf(str(initial_B[i][i+1]))) for i in range(m-1)]+[
        mp.mpf(str(initial_B[i][i])) for i in range(n-1)]
    root = mp.findroot(lambda *z: tuple(spectral_data(list(z),a)[4]), tuple(z0),
                       tol=mp.mpf('1e-58'), maxsteps=30)
    A,B,beta,f,grad,weights=spectral_data(list(root),a)
    assert max(abs(x) for x in grad)<mp.mpf('1e-50')
    c=min((beta[i]-beta[i+1])/(a[i]-a[i+1])
          for i in range(n-1) if a[i]>a[i+1])
    return A,B,a,beta,f,c,{
        'type':'generic_full_loss_spectrum',
        'loss_spectrum':[str(x) for x in loss],
        'root_method':'75-digit mpmath multidimensional KKT root refinement',
        'root_residual_max_abs':textnum(max(abs(x) for x in grad)),
        'reference_diagonal_residual':textnum(max(abs(A[i,i]) for i in range(n))),
        'c':textnum(c),'support_value':textnum(f),
        'A_star':[[textnum(A[i,j]) for j in range(n)] for i in range(n)],
        'B':[[textnum(B[i,j]) for j in range(n)] for i in range(n)],
    }


def cosine_stability_case(n):
    t=mp.mpf(3)/7
    theta=mp.pi/(n+1)
    B=mp.zeros(n)
    for i in range(n-1):B[i,i+1]=B[i+1,i]=1
    A=t*B
    beta=[2*mp.cos((i+1)*theta) for i in range(n)]
    a=[t*x for x in beta]
    f=2*(n-1)*t
    c=1/t
    return A,B,a,beta,f,c,{
        'type':'analytic_cosine_spectrum','n':n,'t':'3/7','c':'7/3',
        'support_value':textnum(f),'reference_diagonal_residual':'0',
        'root_method':'none; explicit analytic reference',
    }


def zero_diagonal_orbit_rotation(A, i, j, angle):
    """Preserve zero diagonal by making the rotated off-diagonal imaginary.

    Diagonal phasing is unitary. A real plane rotation then preserves the two
    zero diagonal entries because the corresponding cross term is imaginary.
    This gives actual original-spectrum orbit perturbations, not an orbitope
    interpolation. Small numerical diagonal residuals are measured below.
    """
    n=A.rows
    phase=mp.eye(n)
    if abs(A[i,j])>mp.mpf('1e-65'):
        phase[j,j]=1j*mp.conj(A[i,j])/abs(A[i,j])
    M=phase.H*A*phase
    R=mp.eye(n)
    cosine,sine=mp.cos(angle),mp.sin(angle)
    R[i,i]=R[j,j]=cosine
    R[i,j]=sine
    R[j,i]=-sine
    return R*M*R.T


def positive_path_gauge(A):
    n=A.rows
    phases=[mp.mpc(1)]
    for i in range(n-1):
        value=A[i,i+1]
        assert abs(value)>mp.mpf('1e-60')
        phases.append(phases[-1]*mp.conj(value)/abs(value))
    D=diagmat(phases)
    return D.H*A*D


def stability_trials(data):
    Astar,B,a,beta,f,c,metadata=data
    n=len(a)
    m=n-1
    trials=[]
    for angle_text in ['0.01','0.07','0.3']:
        angle=mp.mpf(angle_text)
        pairs=[(0,min(2,n-1)),(1,n-1)] if n>=4 else [(0,n-1)]
        candidate=Astar.copy()
        for step,(i,j) in enumerate(pairs):
            if i==j:continue
            candidate=zero_diagonal_orbit_rotation(candidate,i,j,
                                                   angle if step==0 else -angle*mp.mpf('.37'))
        A=positive_path_gauge(candidate)
        edge=[mp.re(A[i,i+1]) for i in range(m)]
        assert min(edge)>0
        response_root=2*mp.exp(sum(mp.log(x) for x in edge)/m)
        optimum_root=f/m
        distance=frob2(A-Astar)
        rhs=2*m/c*(optimum_root-response_root)
        support_gap=f-mp.re(sum(B[i,j]*A[j,i] for i in range(n) for j in range(n)))
        quadratic_gap_lower=c*distance/2
        response_gap_upper=m*(optimum_root-response_root)
        eig,_=mp.eighe(A)
        spectrum_residual=max(abs(eig[n-1-j]-a[j]) for j in range(n))
        diagonal_residual=max(abs(A[i,i]) for i in range(n))
        imaginary_edges=max(abs(mp.im(A[i,i+1])) for i in range(m))
        inequalities={
            'support_gap_dominates_quadratic':support_gap+TOL>=quadratic_gap_lower,
            'response_deficit_dominates_support_gap':response_gap_upper+TOL>=support_gap,
            'stability_bound':rhs+TOL>=distance,
        }
        assert all(inequalities.values())
        assert spectrum_residual<TOL and diagonal_residual<TOL and imaginary_edges<TOL
        trials.append({
            'angle_radians':angle_text,'rotation_pairs_zero_based':pairs,
            'second_rotation_multiplier':'-0.37' if len(pairs)>1 else None,
            'response_root':textnum(response_root),'optimum_response_root':textnum(optimum_root),
            'squared_frobenius_distance':textnum(distance),'stability_right_hand_side':textnum(rhs),
            'bound_ratio_distance_over_rhs':textnum(distance/rhs) if abs(rhs)>TOL else None,
            'support_gap':textnum(support_gap),'quadratic_lower':textnum(quadratic_gap_lower),
            'response_gap_upper':textnum(response_gap_upper),
            'loss_spectrum_residual':textnum(spectrum_residual),
            'zero_diagonal_residual':textnum(diagonal_residual),
            'positive_edge_gauge_imaginary_residual':textnum(imaginary_edges),
            'inequalities':inequalities,'all_checks_pass':True,
        })
    metadata['trials']=trials
    return metadata


def main():
    started=time.monotonic()
    source_path=BASE/'results'/'exploration.json'
    source_bytes=source_path.read_bytes()
    source=json.loads(source_bytes)
    runs=source.get('runs',[source])
    full=next(r for r in reversed(runs) if r.get('mode')=='full')
    report={
        'schema':'fixed-loss-structure-and-stability-checks-v1',
        'python':platform.python_version(),'sympy':sp.__version__,'mpmath':mp.__version__,
        'precision_decimal_digits':mp.mp.dps,'floating_tolerance':str(TOL),
        'source_exploration_sha256':hashlib.sha256(source_bytes).hexdigest(),
        'scope':'finite exact algebraic examples plus 75-digit unrounded diagnostics; no interval or universal formal certification',
        'development_corrections':['Initial sine check caught an unsupported mpmath matrix(n,n,callable) constructor, which produced zero matrices. Both eigenvector constructors were replaced by explicit list matrices before the successful run. This was an implementation correction, not a mathematical counterexample.'],
        'exact_path_cases':[],'sine_basis_cases':[],'stability_cases':[],
    }
    destination=BASE/'results'/'structure_checks.json'
    def save():destination.write_text(json.dumps(report,indent=2)+'\n')
    for n in range(2,11):
        report['exact_path_cases'].append(exact_path_case(n))
        report['sine_basis_cases'].append(sine_basis_case(n))
        save()
        print(json.dumps({'stage':'exact_path_and_sine_basis','n':n,'pass':True}),flush=True)
    for n in [2,3,4,5,6,8,10]:
        report['stability_cases'].append(stability_trials(cosine_stability_case(n)))
        save()
        print(json.dumps({'stage':'cosine_stability','n':n,'trials':3,'pass':True}),flush=True)
    for loss_strings in [['3','1','0','0'],['2.5','1','.5','0'],['2.4','1.3','.8','.4','.1']]:
        loss=[mp.mpf(x) for x in loss_strings]
        record=next(c for c in full['cases'] if c['loss_spectrum']==[float(x) for x in loss])
        data=refined_generic_case(loss,record['dual']['B'])
        report['stability_cases'].append(stability_trials(data))
        save()
        print(json.dumps({'stage':'generic_stability','loss':loss_strings,'trials':3,'pass':True}),flush=True)
    report['summary']={
        'exact_dimensions':list(range(2,11)),
        'exact_boolean_checks':sum(c['number_of_boolean_checks'] for c in report['exact_path_cases']),
        'sine_basis_dimensions':list(range(2,11)),
        'stability_reference_cases':len(report['stability_cases']),
        'stability_trials':sum(len(c['trials']) for c in report['stability_cases']),
        'all_checks_passed':True,'elapsed_seconds':time.monotonic()-started,
        'method_limits':'finite checks only; generic references are numerical KKT roots; the positive-edge-gauge stability theorem requires a separate proof',
    }
    save()
    print(json.dumps(report['summary']),flush=True)


if __name__=='__main__':main()
