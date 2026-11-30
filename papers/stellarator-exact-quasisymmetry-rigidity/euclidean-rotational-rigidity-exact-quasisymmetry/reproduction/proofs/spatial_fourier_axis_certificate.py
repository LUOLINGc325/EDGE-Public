"""Exact geometry and pole-coefficient tests for a closed, varying-torsion axis."""
from itertools import product

import sympy as sp


def geometry():
    c, h, y = sp.symbols("c h y", real=True)
    # h = a cos(2s), y = a sin(2s); the vectors use the frame rotating about z.
    tangent = sp.Matrix([c,h,y])
    def ds(v):
        rotated = sp.Matrix([-v[1],v[0],0])
        return rotated + v.diff(y)*(2*h) - v.diff(h)*(2*y)

    acceleration = ds(tangent)
    jerk = ds(acceleration)
    Z = y+2*c
    q = 5-Z**2
    def reduce_h(f):
        return sp.rem(f.expand(),h*h+y*y+c*c-1,h).expand()
    assert not reduce_h(acceleration.dot(acceleration)-q)
    assert not reduce_h(tangent.cross(acceleration).dot(jerk)-(Z*q+4*Z-10*c))
    assert not reduce_h((2*h)**2-4*(1-5*c*c+4*c*Z-Z**2))


def curvature_pole(raw):
    """Evaluate z*D2 where a meromorphic Frenet frame forces a*tau -> +/-i/2."""
    from planar_axis_certificate import names
    from math import prod

    offset = names.index("tau")
    coeffs = raw[0].to_dict()
    def order(key):
        return key[0]-key[1]-sum(key[offset:])
    assert min(map(order,coeffs)) == -2
    w, p = sp.symbols("w p")
    low = dict(zip(names[9:offset],sp.symbols(" ".join(names[9:offset]))))
    result = 0
    for key,coefficient in coeffs.items():
        if order(key)!=-2 or any(key[4:9]):
            continue
        value = sp.Rational(str(coefficient))*w**key[2]*p**key[3]
        value *= prod(v**n for v,n in zip(low.values(),key[9:offset]) if n)
        value *= prod((sp.I/2**(j+1))**n for j,n in enumerate(key[offset:]) if n)
        result += value
    target = -3*(-3*p*w+(3-2*low["h12"])*w*w+4*low["h03"]*w**3+2*low["h30"])
    assert sp.expand(result.subs(low["A"],-w*w)-target) == 0


def residue_checks():
    c, d = sp.symbols("c d")
    def speed(u):
        return 1-5*c*c+4*c*u-u*u
    def residues(u):
        value = 16*u-40*c
        return -1/(2*value), -1+1/(2*value)
    def required_m(u, r, other):
        potential = sp.Rational(1,16)-2*u+5*c
        return (u-potential/u**2-2/u-16*u*(u-2*c)*r*(1+2*r)
                +16*speed(u)*r*other)
    def norm_numerator(expr):
        numerator = sp.together(expr).as_numer_denom()[0]
        numerator = sp.rem(numerator,d*d-5,d)
        return sp.Poly(sp.resultant(numerator,d*d-5,d),c).sqf_part()

    lower = sp.Rational(12,13)
    upper = sp.Rational(93,100)
    # Double-pole residues and the simple coefficient at z=+/-sqrt(5).
    r, other, m, u = sp.symbols("r other m u", nonzero=True)
    coef = 4*(u-2*c)*r*(1+2*r)-4*speed(u)*r*other/u
    target = -(m-u)/(4*u)-1/(2*u*u)-(sp.Rational(1,16)-2*u+5*c)/(4*u**3)
    assert not sp.cancel((coef-target).subs(m,required_m(u,r,other)))
    combinations = list(product(residues(d),residues(-d)))
    for r, other in combinations:
        moving = norm_numerator(speed(0)*(other-r)-c*d)
        fixed = norm_numerator(required_m(d,r,other)-required_m(-d,other,r))
        assert moving.count_roots(lower,upper) == fixed.count_roots(lower,upper) == 0
        assert moving.count_roots(lower,1) == 0
        if (r,other) == combinations[0]:
            exceptional = sp.Poly(70*c**4+c**3-116*c*c-c+48,c).monic()
            assert fixed.monic() == exceptional and fixed.count_roots(lower,1) == 1
        else:
            assert fixed.count_roots(lower,1) == 0


if __name__ == "__main__":
    from planar_axis_certificate import AlgebraicTorsionSection, planar_rows
    geometry()
    curvature_pole(planar_rows(AlgebraicTorsionSection))
    residue_checks()
    print("Spatial axis: Frenet geometry, simple-pole coefficients and real interval exclusions verified.")
