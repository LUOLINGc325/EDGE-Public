"""Exact comparable pole equations in a generic curvature fibre, with both complex signs."""
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import json
import os
import sys
import sympy as S
from flint import fmpq, fmpq_mpoly_ctx

import spatial_vertical_transport as source
product = Path(source.__file__).resolve().parent
sys.path.insert(0, str(product / 'spatial_fast_characteristic'))
from fast_universal_physical import cut, eliminate, pers, variables, profile
from spatial_vertical_transport import reduce as physical_reduce

R = fmpq_mpoly_ctx.get(('v', 'h', 'k', 'x', 't', 'Y', 'P', 'B'))
v, h, k, x, t, E, p, b = R.gens()
Z, O = R.constant(0), R.constant(1)
vs = V,H,K,X,T,EE,P,B = S.symbols('v h k x t E P b')
def sym(poly):
    coefficients = {tuple(m): S.Rational(str(c)) for m,c in poly.to_dict().items()}
    return S.Poly.from_dict(coefficients, vs).as_expr()

def original():
    rows = eliminate()
    field_P = -pers['A']*pers['k1'] + 2*pers['A']*pers['m'] + pers['h12']
    gamma = pers['m']**2 + 3*source.sigma*pers['h03']
    representatives = list(variables)
    for i, var in enumerate(profile,13):
        representatives[i] = {'m':source.one, 'h12':field_P}.get(str(var),source.zero)
    names = tuple(map(str,profile))
    im, ip = names.index('m'), names.index('h12')
    checked = 0
    def project(raw):
        nonlocal checked
        out = [Z,Z]
        _, full = cut(raw)
        for key,g in full.items():
            ek,eu,ev,eq,eg,ea,eb,ey,el = key
            if eq or eb or el:
                continue
            assert not physical_reduce(g-g.compose(*representatives)*gamma**ey)
            checked += 1
            for mon,co in g.to_dict().items():
                pr = tuple(map(int,mon[13:]))
                if any(d for j,d in enumerate(pr) if j not in (im,ip)):
                    continue
                assert not any(mon[10:13])
                power_i = (int(mon[9])+eg+ea)%4
                out[power_i%2] += (co*(-16)**eg*(-1)**(power_i//2)*k**ek*(h-k)**eu*
                                  v**ev*x**eg*t**ea*E**ey*p**pr[ip])
        return out
    answers = []
    for numerator,denominator in rows:
        nr,dr=project(numerator),project(denominator)
        norm=dr[0]**2+dr[1]**2
        assert norm.is_constant() and norm
        real=(nr[0]*dr[0]+nr[1]*dr[1])/norm.leading_coefficient()
        imaginary=(nr[1]*dr[0]-nr[0]*dr[1])/norm.leading_coefficient()
        assert not (real and imaginary)
        answers.append(real+imaginary)
    du,dv,terminal=answers
    assert checked==118 and len(terminal)==80
    field=[dv,du+v,v,x*(2-2*t-h),t*(t-k),2*E*(t-1),Z,Z]
    return field,terminal/terminal.leading_coefficient()

def exact():
    scratch=os.environ.get('QS_COMPARABLE_SCRATCH')
    if not scratch:
        return original()
    cache=Path(scratch)/'physical_rows.json'
    if cache.exists():
        raw=json.loads(cache.read_text())
        polys=[R.from_dict({tuple(m):fmpq(c) for m,c in items}) for items in raw]
        return polys[:-1],polys[-1]
    field,terminal=original()
    cache.write_text(json.dumps([[[list(map(int,m)),str(c)] for m,c in g.to_dict().items()]
                                  for g in [*field,terminal]]))
    return field,terminal

F0,C0=exact()
def mixed(poly):
    terms={}
    for powers,co in poly.to_dict().items():
        mm=list(map(int,powers))
        mm[3]-=mm[5]
        mm[4]-=mm[5]
        assert min(mm)>=0
        terms[tuple(mm)]=co
    return R.from_dict(terms)
F=[mixed(f) for f in F0[:5]]+[E*(t-k-h),Z,Z]
C=mixed(C0)

if __name__=='__main__':
    euler=h+t/2+t*x*(4*E+2-p)-x
    def flow(q):
        return sum((q.derivative(i)*d for i,d in enumerate(F0) if d),Z)
    assert flow(euler)*x*t-euler*(flow(x)*t+x*flow(t))==2*t*euler*x*t
    print('Verified 118 universal physical coefficients, 80 terminal monomials, and the Euler equation.')
