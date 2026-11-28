#!/usr/bin/env python3
"""Exact rational certificates for the nonzero stationary branch.

This program only certifies stated polynomial bounds. The continuation
argument using them is supplied separately in the mathematical manuscript.
"""
import argparse
import json
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path

import sympy as sp

x, u, alpha = sp.symbols('x u alpha')
m = (97 - 4*alpha)/240
L = m-x/2+alpha*x**4/12+(4-3*alpha)*x**6/30+(8*alpha-9)*x**8/240
B = sp.cancel(L/(1-x))
a = 2*x*B
c = (1-x)*(m-B)
F1 = sp.expand(a*u**2-c)
F2 = sp.expand(sp.diff(a,x)*u-sp.diff(c,x))
J = sp.expand((u-1)*sp.diff(a,x)**2-2*a*(u*sp.diff(a,x,2)-sp.diff(c,x,2)))

def rational(v):
    return sp.Rational(v)

def taylor_bounds(poly, intervals):
    """Exact centered power-series bound, valid on the whole closed box."""
    variables = list(intervals)
    hs = sp.symbols('h0:'+str(len(variables)))
    mid = [(lo+hi)/2 for lo,hi in intervals.values()]
    rad = [(hi-lo)/2 for lo,hi in intervals.values()]
    shifted = sp.Poly(sp.expand(poly.subs(dict(zip(variables,
                         [q+h for q,h in zip(mid,hs)])))), *hs)
    const = shifted.coeff_monomial((0,)*len(hs))
    error = sp.Rational(0)
    for powers,coefficient in shifted.terms():
        if any(powers):
            error += abs(coefficient)*sp.prod(r**k for r,k in zip(rad,powers))
    return const-error,const+error

def bernstein_bounds(poly, variable, lo, hi):
    t=sp.Symbol('_t')
    p=sp.Poly(sp.expand(poly.subs(variable,lo+(hi-lo)*t)),t)
    n=p.degree()
    power=[p.nth(k) for k in range(n+1)]
    coeff=[sum(power[k]*sp.Rational(comb(i,k),comb(n,k)) for k in range(i+1))
           for i in range(n+1)]
    return min(coeff),max(coeff),coeff

def as_record(name,bounds):
    lo,hi=bounds[:2]
    return {'name':name,'lower_exact':str(lo),'upper_exact':str(hi),
            'lower_float_diagnostic':float(lo),'upper_float_diagnostic':float(hi)}

def main(output):
    box={x:(sp.Rational(17,25),sp.Rational(69,100)),
         u:(sp.Rational(1),sp.Rational(63,50)),
         alpha:(sp.Rational(823,100),sp.Rational(9017,1000))}
    records=[]
    for name,p,bb,sign in [
        ('a_positive',a,box,1),
        ('F1_alpha_negative',sp.diff(F1,alpha),box,-1),
        ('stationary_jacobian_over_u_negative',J,box,-1),
        ('upper_intensity_F1_positive',F1.subs(u,sp.Rational(63,50)),
            {k:v for k,v in box.items() if k != u},1),
    ]:
        bound=taylor_bounds(p,bb)
        assert bound[0]>0 if sign==1 else bound[1]<0
        records.append(as_record(name,bound))
        print(name,tuple(float(v) for v in bound))

    alpha_of=sp.solve(F1,alpha)[0]
    side_expr=sp.cancel(F2.subs(alpha,alpha_of))
    for name,point in [('left_boundary_F2',sp.Rational(17,25)),
                       ('right_boundary_F2',sp.Rational(69,100))]:
        num,den=sp.fraction(sp.cancel(side_expr.subs(x,point)))
        nb=bernstein_bounds(num,u,sp.Rational(1),sp.Rational(63,50))
        db=bernstein_bounds(den,u,sp.Rational(1),sp.Rational(63,50))
        assert db[0]>0
        assert nb[1]<0 if name.startswith('left') else nb[0]>0
        records.extend([as_record(name+'_numerator',nb),as_record(name+'_denominator',db)])
        print(name,'num',tuple(float(v) for v in nb[:2]),'den',tuple(float(v) for v in db[:2]))

    H=sp.cancel(240*((1+x)*L-m*(1-x)**2)/(x*(1-x)**2))
    N=H.subs(alpha,0);D=-sp.diff(H,alpha)
    db=bernstein_bounds(D,x,sp.Rational(0),sp.Rational(1))
    assert db[0]>0
    records.append(as_record('threshold_denominator_positive',db))
    print('D',float(db[0]),float(db[1]))
    W=sp.factor(sp.together(sp.diff(N/D,x)).as_numer_denom()[0])
    print('critical_derivative_numerator',W)
    wpoly=sp.Poly(W,x)
    signs=[sp.sign(v) for v in wpoly.all_coeffs() if v]
    changes=sum(a!=b for a,b in zip(signs,signs[1:]))
    assert changes==1 and W.subs(x,0)<0<W.subs(x,1)
    critical_x=(sp.Rational(68095543,10**8),sp.Rational(68095544,10**8))
    assert W.subs(x,critical_x[0])<0<W.subs(x,critical_x[1])
    critical_alpha=(sp.Rational(82312508747,10**10),sp.Rational(82312508749,10**10))
    for label,av,sgn in [('critical_alpha_lower',critical_alpha[0],1),
                         ('critical_alpha_upper',critical_alpha[1],-1)]:
        hb=taylor_bounds(H.subs(alpha,av),{x:critical_x})
        assert hb[0]>0 if sgn==1 else hb[1]<0
        records.append(as_record(label,hb))
    assert box[x][0]<critical_x[0]<critical_x[1]<box[x][1]
    assert box[alpha][0]<critical_alpha[0]<critical_alpha[1]<9
    cap=box[alpha][1]
    assert 23*cap-117>0 and (23*cap-117)**2>8169
    # The simplified determinant is used only on F1=F2=0.
    jac=sp.diff(F1,x)*sp.diff(F2,u)-sp.diff(F1,u)*sp.diff(F2,x)
    assert sp.expand(jac-u*J-sp.diff(a,x)*F2)==0
    out={'status':'PASS_EXACT_BRANCH_CERTIFICATES',
         'arithmetic':'exact rational centered Taylor and Bernstein bounds',
         'box':{str(k):list(map(str,v)) for k,v in box.items()},'records':records,
         'F1':str(F1),'F2':str(F2),'critical_derivative_numerator':str(W),
         'critical_position_interval':list(map(str,critical_x)),
         'critical_parameter_interval':list(map(str,critical_alpha)),
         'descartes_sign_changes':changes,
         'jacobian_identity':'det(d(F1,F2)/d(x,u)) = u*J + a_prime*F2',
         'notes':'The accompanying proof uses IFT and an open/closed continuation argument; no sampled sign is used.'}
    output=Path(output)
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'))
    main(parser.parse_args().output)
