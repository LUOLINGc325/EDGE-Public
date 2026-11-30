"""Exact elimination and endpoint tests for closed axes with L=bz, for arbitrary real b."""

from collections import defaultdict
from fractions import Fraction
from math import factorial, lcm

import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx, fmpq_poly, fmpz_mat

import spatial_closed_strain_graph as graph
from spatial_contact_certificate import physical_strain_rows, torsion_index

cart = fmpq_mpoly_ctx.get(("z","iz","q","iq","p","s1","b",*graph.profile_names))
Z,iZ,Q,iQ,H,S,B,*profiles = cart.gens()
parameters = dict(zip(graph.profile_names,profiles))
zero = cart.constant(0)


def reduce_units(poly):
    """Cancel both Laurent-unit pairs."""
    terms = defaultdict(int)
    for powers,value in poly.to_dict().items():
        exponents = list(powers)
        for j in (0,2):
            common = min(exponents[j:j+2])
            exponents[j] -= common
            exponents[j+1] -= common
        terms[tuple(exponents)] += value
    return cart.from_dict(terms)


def highest(poly, weight):
    band = {}
    for a,c in poly.to_dict().items():
        degree = a[0]-a[1]+a[2]-a[3]+a[4]+2*a[5]
        assert degree <= weight
        if degree == weight:
            assert not any(a[7:])
            band[a] = c
    return cart.from_dict(band)


def directional_derivative(poly, field):
    return reduce_units(sum((poly.derivative(j)*v for j,v in enumerate(field)),zero))


def physical_rows():
    g = parameters["A"]+(B*B-1)*Z*Z+2*Z*Q
    field = [2*Z*H,-2*iZ*H,2*S,-2*iQ*iQ*S,H*H+g,zero]
    raw_d,raw_f,raw_t = physical_strain_rows()
    ring_gens = raw_f.context().gens()
    assert raw_f.derivative(torsion_index+3) == 16*ring_gens[3]
    assert raw_d.derivative(torsion_index+2) == -16*ring_gens[torsion_index]
    for a in raw_f.to_dict():
        assert sum(j*(a[3+j]+a[torsion_index+j]) for j in range(4)) <= 3

    def resolve(row):
        left,right = [B*Z],[Q]
        for _ in range(3):
            left.append(directional_derivative(left[-1],field))
            right.append(directional_derivative(right[-1],field))
        return reduce_units(graph.physical_frame_row(
            row,[Z,iZ,H+B*Z,*left,zero,zero,*profiles,*right],zero))

    field[5] = reduce_units(iQ*resolve(raw_d)/32)
    assert not resolve(raw_d)
    f,t = resolve(raw_f),resolve(raw_t)
    assert max(a[4]+a[5] for a in field[5].to_dict()) <= 2
    assert max(a[4]+a[5] for a in f.to_dict()) <= 3
    assert max(a[4]+a[5] for a in t.to_dict()) <= 4
    lead_field = [highest(v,w) for v,w in zip(field,(2,0,2,0,2,3))]
    f,t = highest(f,5),highest(t,7)
    df = directional_derivative(f,lead_field)
    return [f,t,df,directional_derivative(df,lead_field)]


def sampled_matrix(polys, q_value):
    """Homogenize in p,s1,h, then take degree seven at z=1, q=q_value."""
    monomials = [(i,j) for i in range(8) for j in range(8-i)]
    column = {mon:i for i,mon in enumerate(monomials)}
    rows = []
    for degree,poly in zip((3,4,4,5),polys):
        values = defaultdict(Fraction)
        for a,v in poly.to_dict().items():
            assert a[4]+a[5] <= degree and not any(a[7:])
            key = int(a[4]),int(a[5]),int(a[6])
            values[key] += Fraction(int(v.p),int(v.q))*Fraction(q_value)**int(a[2]-a[3])
        denominator = lcm(*(v.denominator for v in values.values()))
        for i in range(8-degree):
            for j in range(8-degree-i):
                row = [{} for _ in monomials]
                for (u,v,k),coef in values.items():
                    if coef:
                        row[column[i+u,j+v]][k] = int(denominator*coef)
                rows.append(row)
    assert len(rows)==41 and len(monomials)==36
    return [rows[j] for j in range(38) if j not in (24,34)]


def determinant(rows):
    """Exact finite-difference interpolation through the sum of the row degree bounds."""
    bound = sum(max(k for entry in row for k in entry) for row in rows)
    values = []
    for b in range(bound+1):
        matrix = [[sum(c*b**k for k,c in entry.items()) for entry in row] for row in rows]
        values.append(fmpz_mat(matrix).det())
    poly,basis,variable = fmpq_poly([]),fmpq_poly([1]),fmpq_poly([0,1])
    for j in range(bound+1):
        if values[0]:
            poly += fmpq(values[0],factorial(j))*basis
        basis *= variable-j
        values = [b-a for a,b in zip(values,values[1:])]
    assert poly.degree()==120
    return poly/poly.leading_coefficient()


def infinity_jacobians(polys):
    d = sp.Symbol("d")

    def at(poly, sign):
        terms = defaultdict(int)
        for a,v in poly.to_dict().items():
            k = int(a[4]+a[5])
            j = int(a[2]-a[3]+a[5]+a[6])
            terms[k,j] += sp.Rational(int(v.p),int(v.q))*(sign*sp.I)**k*(-sp.I)**int(a[6])
        return sp.factor(sum(c*(1-d)**k*d**j for (k,j),c in terms.items()))

    for sign in (1,-1):
        matrix = []
        h = sign*sp.I*(1-d)
        for f in polys[:2]:
            assert at(f,sign)==0
            dy = at(f.derivative(2)-iQ*iQ*f.derivative(3),sign)
            ds = at(f.derivative(5),sign)
            assert sp.factor(at(f.derivative(4),sign)+d*ds)==0
            matrix.append((sp.factor(dy+h*ds),sp.factor(h*ds)))
        if sign==1:
            expect = -32768*d*d*(d-1)**4*(824*d**3-1429*d*d+372*d-388)
            assert sp.factor(sp.Matrix(matrix).det()-expect)==0
        else:
            fy,fv = matrix[0]
            assert sp.factor(fv+576*d*(d-1)*(2*d+1))==0 and sp.factor(fy-2*fv)==0


def curvature_variable_zeros():
    """Retain all Euler-jet coefficients before specializing their Puiseux limits."""
    ring = fmpq_mpoly_ctx.get(("z","iz","q","u","v","j","k","b","p0","corr",*graph.profile_names))
    z,iz,q,u,v,j,k,b,p0,corr,*profiles = ring.gens()
    speed = p0+z*q*corr
    images = (z,iz,speed,speed**2,b,q,q*u,q*v,q*j,q*k,-p0**2,*profiles[1:])
    coeffring = fmpq_mpoly_ctx.get(ring.names()[3:])
    symbols = dict(zip(coeffring.names(),sp.symbols(" ".join(coeffring.names()))))
    rho = sp.Symbol("rho")
    U,V = symbols["u"],symbols["v"]
    h = symbols["p0"]
    specialize = {symbols["corr"]:-1/(rho*h),
                  **{symbols[name]:(-rho)**power for power,name in enumerate(("u","v","j","k"),1)}}
    s0 = 4*symbols["h03"]*h**3-2*symbols["h12"]*h*h+2*symbols["h30"]+3*h*h

    def support(poly):
        grouped = defaultdict(lambda: defaultdict(int))
        for a,val in poly.compose(*images).to_dict().items():
            grouped[int(a[0]-a[1]),int(a[2])][a[3:]] += val
        return {k:coeffring.from_dict(v) for k,v in grouped.items() if coeffring.from_dict(v)}

    def leading(terms, target, lo, hi):
        i,j = target
        for a,b in terms:
            if (a,b)!=target:
                delta = [a-i-r*(b-j) for r in (lo,hi)]
                assert min(delta)>=0 and max(delta)>0
        return sp.sympify(str(terms[target]).replace("^","**"),locals=symbols)

    d,f = (support(e+graph.p*o) for e,o in graph.graph_rows())
    half = Fraction(1,2)
    dsmall = leading(d,(-1,0),0,half)
    fsmall = leading(f,(-1,1),0,half)
    dlarge = leading(d,(0,2),half,1)
    assert sp.factor(dsmall+3*s0)==0
    assert sp.factor(fsmall.subs(specialize)
                     +2*((9*rho+5)*s0+rho**2*(1-2*rho)*h*h)/rho)==0
    assert sp.factor(dlarge-h*h*(4+16*U-64*V-64*U*U))==0
    assert sp.factor(dlarge.subs(specialize)+4*h*h*(4*rho+1)*(8*rho-1))==0
    assert all(a-b*half>=-half for a,b in d if (a,b) not in ((-1,0),(0,2)))


def verify():
    polys = physical_rows()
    infinity_jacobians(polys)
    curvature_variable_zeros()
    first,second = (determinant(sampled_matrix(polys,k)) for k in (1,2))
    assert first.gcd(second)==fmpq_poly([0]*6+[1])
    print("Two degree-120 minors have gcd b^6. Infinity Jacobians and both zero-pole faces verified.")


if __name__ == "__main__":
    verify()
