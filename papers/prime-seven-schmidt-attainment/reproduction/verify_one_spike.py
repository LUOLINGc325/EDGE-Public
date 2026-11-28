#!/usr/bin/env python3
"""Finite exact checks of the written odd-dimensional theorem; not its proof."""
from fractions import Fraction
from pathlib import Path
from math import comb
import hashlib
import json
import numpy as np


def cube_numerator(matrix):
    """Integer autocorrelation formula for a real matrix, no Fourier arithmetic."""
    a = np.asarray(matrix, dtype=object)
    d = len(a)
    total = 0
    for h in range(d):
        for k in range(d):
            b = a * np.roll(a, (-h, -k), axis=(0, 1))
            for v in range(d):
                for w in range(d):
                    c = int(np.sum(b * np.roll(b, (-v, -w), axis=(0, 1))))
                    total += c * c
    return total


def local_cube_numerator(vector):
    a = list(vector)
    d = len(a)
    return sum(sum(a[j]*a[(j+h)%d]*a[(j+v)%d]*a[(j+h+v)%d]
                   for j in range(d))**2 for h in range(d) for v in range(d))


def interpolate(values):
    """Newton forward interpolation at 0,...,8, with exact rational arithmetic."""
    diff = list(map(Fraction, values))
    coeff = [Fraction(0) for _ in values]
    basis = [Fraction(1)]
    for k in range(len(values)):
        for i, val in enumerate(basis):
            coeff[i] += diff[0] * val
        diff = [diff[i+1]-diff[i] for i in range(len(diff)-1)]
        if k+1 < len(values):
            new = [Fraction(0)]*(len(basis)+1)
            for i, val in enumerate(basis):
                new[i] -= Fraction(k,k+1)*val
                new[i+1] += val/Fraction(k+1)
            basis = new
    if any(x.denominator != 1 for x in coeff):
        raise ArithmeticError("An integer polynomial produced a fractional coefficient")
    return [int(x) for x in coeff]


def target_coefficients(d):
    return [1,8,28,56,58+12*d,56*d,28*d*d,8*d**3,d**4]


def exact_checks():
    records = []
    for d in (3,5,7,9):
        vectors = [[1]+[0]*(d-1), [1]*d, list(range(1,d+1))]
        for w in vectors:
            s = sum(x*x for x in w)
            values=[]
            for b in range(9):
                n = [[w[i]*w[j]+(s*b if i==j else 0) for j in range(d)] for i in range(d)]
                values.append(cube_numerator(n))
            coeff=interpolate(values)
            upper=[s**8*c for c in target_coefficients(d)]
            if any(c>u for c,u in zip(coeff,upper)):
                raise ArithmeticError("Coefficientwise upper bound failed")
            local=Fraction(local_cube_numerator(w),s**4)
            S=d*local
            if Fraction(coeff[0],s**8)!=local**2:
                raise ArithmeticError("c0 identity failed")
            if Fraction(coeff[4],s**8)!=58+12*S:
                raise ArithmeticError("c4 identity failed")
            if coeff[5:]!=upper[5:]:
                raise ArithmeticError("Universal coefficients failed")
            equality=coeff==upper
            if w in vectors[:2] and not equality:
                raise ArithmeticError("Stabilizer attainment failed")
            records.append({"dimension":d,"integer_vector":w,"norm_squared":s,
                "coefficient_numerators":coeff,"denominator":s**8,
                "stabilizer_attainment":equality,"finite_checks_passed":True})
    return records


def direct_weyl(a):
    d=len(a)
    total=0.0
    for h in range(d):
        for v in range(d):
            b=a*np.conj(np.roll(a,(-h,-v),axis=(0,1)))
            total+=float(np.sum(np.abs(np.fft.fft2(b))**4))
    return total/(d*d)


def random_unitary(rng,d):
    q,r=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
    return q*(np.diag(r)/np.abs(np.diag(r))).conj()


def numerical_crosschecks():
    rng=np.random.default_rng(20261125)
    records=[]
    for d in (3,5,7,9):
        for delta,b in ((0.0,1.0),(1.0,0.0),(1.0,1.0),(d**0.5,1.0)):
            diag=np.diag([b+delta]+[b]*(d-1)).astype(complex)
            s=float(np.sum(np.abs(diag)**2));diag/=s**0.5
            bound=sum(c*b**k*delta**(8-k) for k,c in enumerate(target_coefficients(d)))/s**4
            diag_value=direct_weyl(diag)
            if abs(diag_value-bound)>2e-11:raise ArithmeticError("Direct diagonal identity failed")
            max_gap=-float('inf')
            for _ in range(4):
                u=random_unitary(rng,d);v=random_unitary(rng,d)
                mixed=direct_weyl(u@diag@v.conj().T)
                sameu=direct_weyl(u@diag@u.conj().T)
                samev=direct_weyl(v@diag@v.conj().T)
                if mixed*mixed>sameu*samev+2e-11:raise ArithmeticError("Complex Gram check failed")
                if max(mixed,sameu,samev)>bound+2e-11:raise ArithmeticError("Finite orbit check failed")
                max_gap=max(max_gap,mixed-bound)
            records.append({"dimension":d,"delta":delta,"b":b,"formula":bound,
                "direct_diagonal":diag_value,"largest_sampled_gap":max_gap})
    return records


def symbolic_checks():
    import sympy as sp
    x,d,r=sp.symbols('x d r',positive=True)
    coeff=target_coefficients(d)
    P=sum(coeff[k]*x**(8-k) for k in range(9))
    Q=x*x+2*x+d
    derivative=8*x*(x*x-d)*(d-1)*(d*d+d*x*x+7*d*x+x**4+7*x**3+15*x*x)
    if sp.expand(sp.diff(P,x)*Q-4*P*sp.diff(Q,x)-derivative)!=0:
        raise ArithmeticError("Derivative factorization failed")
    minimum=(r**3+7*r*r+27*r+29)/(8*(r+1)**3)
    if sp.simplify((P/Q**4).subs({d:r*r,x:r})-minimum)!=0:
        raise ArithmeticError("Minimum formula failed")
    t=x/Q
    simple=1-4*(d-1)*t*t-8*(d-1)*t**3+2*(d-1)*(d-5)*t**4
    if sp.simplify(P/Q**4-simple)!=0:raise ArithmeticError("Compact form failed")
    if sp.simplify((P/Q**4).subs(x,d/x)-P/Q**4)!=0:
        raise ArithmeticError("Reciprocal symmetry failed")
    return {"exact_identities_checked":4,"passed":True}


def main():
    exact=exact_checks()
    report={"schema":"one-spike-finite-verification-v1",
        "scope":"Finite integer coefficient checks, exact symbolic identities, and floating complex-Weyl crosschecks. Universal theorem rests on the written proof.",
        "exact_polynomial_cases":exact,"symbolic":symbolic_checks(),
        "numerical":numerical_crosschecks(),"general_proof_by_finite_tests":False,
        "lean_executed":False,"code_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    dest=Path(__file__).with_name('one_spike_certificate.json')
    dest.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({"exact_polynomial_cases":len(exact),"exact_integer_objective_evaluations":9*len(exact),
        "symbolic_identities":4,"complex_configurations":len(report['numerical']),"passed":True}))


if __name__=='__main__':main()
