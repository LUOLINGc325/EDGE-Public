"""Verify the angular energy balance and the pressure forcing on every Riccati circle."""

import sympy as sp

from planar_axis_certificate import A, a, ia, k1, names, p, p1, torsions, w
from spatial_contact_certificate import physical_strain_rows, strain_derivative, torsion_index


def energy_balance(row):
    left, dl = p, p1
    right, dm = torsions[:2]
    z = a*a
    q = (-232*z+80*ia**2*(w*w+A))/3+16*k1
    first = q*left-40*w*right-96*left*right
    second = ia**2+q*right+40*w*left+32*left**2-64*right**2
    area = left*dm-right*dl
    quadratic = 16*z*(dl**2+dm**2)+64*right*dm**2+64*left*dl*dm
    remainder = (row-16*strain_derivative(strain_derivative(area))
                 -strain_derivative(first*dl+second*dm)-quadratic)
    # The residual has the form H(z,w,V) dot V' + F_base(z,w,V).
    for ex in remainder.to_dict():
        assert not any(ex[5:9]) and not any(ex[torsion_index+2:])
        assert ex[4]+ex[torsion_index+1] <= 1


def frozen(row, z, w_value, params, invariant=None):
    result = sp.Integer(0)
    for ex, c in row.to_dict().items():
        if any(ex[3:9]) or any(ex[torsion_index:]):
            continue
        power = int(ex[0])-int(ex[1])
        assert power % 2 == 0
        term = sp.Rational(str(c))*z**(power//2)
        w_power = int(ex[2])
        if invariant is None:
            term *= w_value**w_power
        else:
            term *= w_value**(w_power % 2)*(invariant*z-params[0]-z*z)**(w_power//2)
        for degree, parameter in zip(ex[9:torsion_index], params):
            term *= parameter**int(degree)
        result += term
    return sp.expand(result)


def circle_forcing(rows):
    z, shear, I = sp.symbols("z w I", nonzero=True)
    params = sp.symbols(" ".join(names[9:torsion_index]))
    fixed = dict(zip(names[9:torsion_index], params))
    A, m, k1, h12, h30, h03 = (fixed[k] for k in ("A", "m", "k1", "h12", "h30", "h03"))
    c = 4*A*m-2*A*k1+2*h12-4
    d = 4*A*m*m+4*m-k1
    eta = 9*A-6*A*h12-6*h30
    D = frozen(rows[0], z, shear, params, I)
    assert sp.expand(z*D-((c*I+d)*z+12*A*h03*shear+eta)) == 0

    # A>0 and I>0 on the physical nonconstant circle.
    shape = {h03: 0, h30: 3*A/2-A*h12}
    h12_value = 2+A*k1-2*A*m-d/(2*I)
    F = frozen(rows[1], z, shear, params, I)
    force = sp.expand((z*F).subs(shape).subs(h12, h12_value))
    poly = sp.Poly(force, shear, z)
    assert poly.total_degree() == 1
    assert poly.coeff_monomial(shear) == 6*fixed["h13"]
    assert force.diff(fixed["h22"]) == -2
    assert force.diff(fixed["P2"]) == -z/2

    # The second row can exclude a limit even when D_* vanishes identically.
    example = {"A": 1, "m": -1, "h12": 4, "h30": -sp.Rational(5, 2),
               "h04": -sp.Rational(5, 3), "h22": 1, "P2": 16}
    values = {v: example.get(k, 0) for k, v in fixed.items()}
    assert frozen(rows[0], z, shear, params).subs(values).expand() == 0
    assert frozen(rows[1], z, shear, params).subs(values).expand() == 1


def reference_period():
    a, r, x, y = sp.symbols("a r x y", nonzero=True)
    c, d, beta, eta = sp.symbols("c d beta eta")
    denom = 1-2*r*x+r*r
    z = a*(1-r*r)/denom
    shear = -2*a*r*y/denom
    invariant = 2*a*(1+r*r)/(1-r*r)
    circle = sp.together(shear**2+z**2+a**2-invariant*z).as_numer_denom()[0]
    assert sp.rem(circle, x*x+y*y-1, x) == 0
    force = c*invariant+d+(beta*shear+eta)/z
    harmonic = (c+eta/(2*a*a))*invariant+d-2*r*(beta*y+eta*x/a)/(1-r*r)
    assert sp.cancel(force-harmonic) == 0
    # At zero amplitude the propagator is a rotation about the constant Frenet vector.
    drift = sp.symbols("m", real=True)
    trace = sp.cos(sp.pi*sp.sqrt((drift+1)**2+sp.Rational(1, 4))/2)
    root = -1+sp.sqrt(3)/2
    assert sp.simplify(trace.subs(drift, root)) == 0
    assert sp.simplify(trace.diff(drift).subs(drift, root)+sp.pi*sp.sqrt(3)/4) == 0


if __name__ == "__main__":
    rows = physical_strain_rows()
    energy_balance(rows[1])
    circle_forcing(rows)
    reference_period()
    print("Verified the angular energy balance, Riccati-circle forces and independent sign obstruction.")
