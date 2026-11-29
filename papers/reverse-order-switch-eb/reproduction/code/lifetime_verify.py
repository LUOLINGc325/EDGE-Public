#!/usr/bin/env python3
"""Independent finite checks for lifetime-control-boundary.md.

Finite enumeration and diagnostics only: no universal proof or Lean claim.
No network, repository mutation, or credentials are used.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import math
from fractions import Fraction as F
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results" / "lifetime_verification.json"
PAPER = ROOT.parent / "paper.md"

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1, -1]).astype(complex)
PAULIS = [I, X, Y, Z]


def convolution(p, n):
    q = [F(1), F(0), F(0), F(0)]
    for _ in range(n):
        q = [sum(q[j] * p[j ^ k] for j in range(4)) for k in range(4)]
    return q


def q_spectral(p, n):
    a, b, c, d = p
    l1, l2, l3 = a+b-c-d, a-b+c-d, a-b-c+d
    return [(1+l1**n+l2**n+l3**n)/4,
            (1+l1**n-l2**n-l3**n)/4,
            (1-l1**n+l2**n-l3**n)/4,
            (1-l1**n-l2**n+l3**n)/4]


def control_spectrum_formula(p, n, u, v, c):
    q = q_spectral(p, n)
    z = float(u-v)
    out = []
    for k in range(4):
        a = float(F(1, 2)-q[k])
        b = abs(float(1-2*p[k]))**n
        s = math.sqrt(z*z*a*a + abs(c)**2*b*b)
        out.extend([(a-s)/2, (a+s)/2])
    return np.array(sorted(out))


def direct_word_choi(p, n, omega):
    """Direct Kraus words; no spectral or transfer formulas."""
    K = [math.sqrt(float(pk))*s for pk, s in zip(p, PAULIS)]
    Jf = np.zeros((4, 4), complex)
    Jb = np.zeros((4, 4), complex)
    Jr = np.zeros((4, 4), complex)
    for word in itertools.product(range(4), repeat=n):
        fw = I.copy()
        bw = I.copy()
        for s in word:
            fw = fw @ K[s]
        for s in reversed(word):
            bw = bw @ K[s]
        vf = fw.reshape(4)/math.sqrt(2)
        vb = bw.reshape(4)/math.sqrt(2)
        Jf += np.outer(vf, vf.conj())
        Jb += np.outer(vb, vb.conj())
        Jr += np.outer(vf, vb.conj())
    e00 = np.array([[1, 0], [0, 0]], complex)
    e11 = np.array([[0, 0], [0, 1]], complex)
    e01 = np.array([[0, 1], [0, 0]], complex)
    e10 = e01.T
    return (omega[0, 0]*np.kron(Jf, e00)
            + omega[1, 1]*np.kron(Jb, e11)
            + omega[0, 1]*np.kron(Jr, e01)
            + omega[1, 0]*np.kron(Jr.conj().T, e10))


def partial_transpose_reference(J):
    return J.reshape(2, 2, 2, 2, 2, 2).transpose(0, 4, 2, 3, 1, 5).reshape(8, 8)


def exact_control_ppt(p, n, u, v, c_squared):
    q = convolution(p, n)
    if u*v == 0:
        return all(2*x <= 1 for x in q)
    # The 2x2 block PSD criterion clears the normalized-coherence square root.
    return all((1-2*q[k] >= 0 and
                u*v*(1-2*q[k])**2 >= c_squared*(1-2*p[k])**(2*n))
               for k in range(4))


def real_root(func, lo=mp.mpf(0), hi=mp.mpf(2)):
    while func(hi) > 0:
        hi *= 2
    for _ in range(250):
        mid = (lo+hi)/2
        if func(mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def txt(x, digits=30):
    return mp.nstr(x, digits)


def main():
    mp.mp.dps = 80
    records = {"record_kind": "finite_scientific_checks_and_asymptotic_diagnostics",
               "author_role": "noise_lifetime",
               "universal_theorem_machine_proof": False,
               "lean_run": False,
               "source_sha256": hashlib.sha256(PAPER.read_bytes()).hexdigest(),
               "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}

    exact_q_checks = 0
    all_p = []
    for a in range(9):
        for b in range(9-a):
            for c in range(9-a-b):
                d = 8-a-b-c
                p = tuple(F(x, 8) for x in (a, b, c, d))
                all_p.append(p)
                for n in range(2, 13):
                    assert convolution(p, n) == q_spectral(p, n)
                    exact_q_checks += 1
    records["exact_klein_spectral_vs_repeated_convolution"] = {
        "probability_vectors": len(all_p), "lengths": [2, 12],
        "checks": exact_q_checks, "passed": exact_q_checks}

    controls = [
        (F(1,2), F(1,2), F(1,2), F(0)),
        (F(1,2), F(1,2), F(1,4), F(0)),
        (F(1,2), F(1,2), F(1,5), F(0)),
        (F(3,5), F(2,5), F(1,5), F(0)),
        (F(9,25), F(16,25), F(12,25), F(0)),
        (F(2,5), F(3,5), F(0), F(3,10)),
        (F(1,2), F(1,2), F(0), F(0)),
        (F(1), F(0), F(0), F(0)),
    ]
    selected = [all_p[k] for k in [0, 1, 6, 10, 20, 35, 48, 63, 80, 100, 120, 140, 164]]
    selected.extend([(F(0),F(1,3),F(1,3),F(1,3)),
                     (F(1,100),F(33,100),F(33,100),F(33,100)),
                     (F(1,100),F(59,100),F(39,100),F(1,100))])
    max_err = 0.0
    max_trace_err = 0.0
    matrix_checks = 0
    positivity_checks = 0
    for p in selected:
        for n in [2, 3, 4]:
            for u, v, cr, ci in controls:
                c = complex(float(cr), float(ci))
                omega = np.array([[float(u), c], [c.conjugate(), float(v)]], complex)
                J = direct_word_choi(p, n, omega)
                eig = np.linalg.eigvalsh(partial_transpose_reference(J))
                predicted = control_spectrum_formula(p, n, u, v, c)
                err = float(np.max(np.abs(eig-predicted)))
                max_err = max(max_err, err)
                max_trace_err = max(max_trace_err, abs(float(J.trace().real)-1))
                assert err < 1e-11, (p,n,omega,err)
                exact_ppt = exact_control_ppt(p, n, u, v, cr*cr+ci*ci)
                # Floating values at the exact boundary are accepted only in the
                # one-sided, tolerance-consistent direction; the exact verdict is retained.
                if exact_ppt:
                    assert eig.min() >= -1e-11
                elif eig.min() < -1e-11:
                    pass
                else:
                    assert eig.min() <= 1e-11
                negativity = float(np.maximum(-eig, 0).sum())
                from_formula = float(np.maximum(-predicted, 0).sum())
                assert abs(negativity-from_formula) < 1e-11
                matrix_checks += 1
                positivity_checks += 1
    records["direct_kraus_word_matrix_check"] = {
        "probability_vectors": len(selected), "controls": len(controls),
        "lengths": [2,3,4], "eight_eigenvalue_and_negativity_comparisons": matrix_checks,
        "exact_PSD_vs_numerical_PPT_checks": positivity_checks,
        "maximum_eigenvalue_absolute_error": max_err,
        "maximum_trace_error": max_trace_err,
        "tolerance": 1e-11,
        "PPT_sufficiency_for_generic_2_by_4_claimed": False}

    exact_edge_checks = 0
    for d in [F(1,5),F(1,3),F(1,2),F(3,4),F(9,10)]:
        for eps in [F(1,1000),F(1,100),F(1,50)]:
            A,B,D = 1-2*eps,1-eps,d*(1-eps)
            if not (D>eps and D+eps<=A):
                continue
            p=(eps/2,(1-eps)*(1+d)/2,(1-eps)*(1-d)/2,eps/2)
            for n in range(2,81):
                predicted = (A**n+2*D**n+2*(D-eps)**n<=1) if n%2 else (A**n+2*D**n+2*B**n<=1)
                actual=exact_control_ppt(p,n,F(1,2),F(1,2),F(1,4))
                assert predicted==actual,(d,eps,n)
                exact_edge_checks+=1
    records["balanced_edge_exact_finite_criterion"]={"checks":exact_edge_checks,
        "passed":exact_edge_checks,"arithmetic":"fractions.Fraction"}

    face_logs=[]
    for r in [(mp.mpf(1)/3,)*3,(mp.mpf('0.1'),mp.mpf('0.3'),mp.mpf('0.6')),
              (mp.mpf('0.2'),mp.mpf('0.4'),mp.mpf('0.4'))]:
        rho=max(abs(2*x-1) for x in r)
        c0=-mp.log(rho)
        m=sum(abs(abs(2*x-1)-rho)<mp.mpf('1e-60') for x in r)
        for exponent in [3,6,12,24]:
            eps=mp.mpf(10)**(-exponent)
            lambdas=[2*eps+2*(1-eps)*x-1 for x in r]
            root=real_root(lambda x:sum(abs(a)**x for a in lambdas)+(1-2*eps)**x-1)
            approx=mp.lambertw(m*c0/(2*eps))/c0
            face_logs.append({"r":[txt(x) for x in r],"epsilon":txt(eps),
                              "rho":txt(rho),"multiplicity":m,"real_even_root":txt(root),
                              "Lambert_approximation":txt(approx),"root_minus_approximation":txt(root-approx)})
    records["critical_face_log_diagnostics"]=face_logs

    crossover=[]
    r=[mp.mpf(1)/3]*3
    c0=mp.log(3);m=3
    for exponent in [4,8,16]:
        eps=mp.mpf(10)**(-exponent)
        L=mp.log(1/eps)
        for delta in [-mp.sqrt(eps),-eps*L,mp.mpf(0),eps*L,mp.sqrt(eps)]:
            ell=-mp.log(1-2*eps)
            n0=mp.log(1+2*delta)/ell
            lambdas=[2*eps+2*(1-eps)*x-1 for x in r]
            root=real_root(lambda x:sum(abs(a)**x for a in lambdas)+(1+2*delta)*(1-2*eps)**x-1)
            approx=n0+mp.lambertw(m*c0/ell*mp.exp(-c0*n0))/c0
            crossover.append({"epsilon":txt(eps),"coherence_excess":txt(delta),
                              "root":txt(root),"crossover_approximation":txt(approx),
                              "root_minus_approximation":txt(root-approx)})
    records["two_noise_crossover_diagnostics"]=crossover

    edge_logs=[]
    for d in [mp.mpf('0.3'),mp.mpf('0.6'),mp.mpf('0.9')]:
        cd=-mp.log(d)
        for exponent in [3,6,12,24]:
            eps=mp.mpf(10)**(-exponent)
            A,D=1-2*eps,d*(1-eps)
            root=real_root(lambda x:A**x+2*D**x+2*(D-eps)**x-1)
            approx=mp.lambertw(2*cd/eps)/cd
            edge_logs.append({"d":txt(d),"epsilon":txt(eps),"odd_real_root":txt(root),
                              "Lambert_approximation":txt(approx),"root_minus_approximation":txt(root-approx)})
    records["balanced_edge_odd_log_diagnostics"]=edge_logs

    records["status"]="all_finite_assertions_passed"
    OUT.write_text(json.dumps(records,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps({"status":records["status"],"exact_convolution_checks":exact_q_checks,
                      "direct_matrix_checks":matrix_checks,"exact_edge_checks":exact_edge_checks,
                      "max_eigenvalue_error":max_err,"output":str(OUT)},ensure_ascii=False))


if __name__=="__main__":
    main()
