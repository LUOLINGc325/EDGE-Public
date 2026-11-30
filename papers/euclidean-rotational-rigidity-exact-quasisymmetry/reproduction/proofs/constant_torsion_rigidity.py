"""Closure of the two constant-torsion shear-pole resonances from all three curl rows."""
import sympy as sp

import planar_axis_certificate as physical
import planar_zero_fiber_certificate as pole
from spatial_arclength_certificate import reduced_rows


ring = pole.ring
v, e, u, y, u2 = pole.v, pole.e, pole.u, pole.u1, pole.u2
A, m, k1, h12, h03, h13 = pole.A, pole.m, pole.k1, pole.h12, pole.h03, pole.h13
symbols = dict(zip(pole.labels, sp.symbols(" ".join(pole.labels))))


def exact_divide(poly, divisor):
    quotient, remainder = divmod(poly, divisor)
    assert not remainder
    return quotient


def coefficient(poly, index, degree):
    terms = {ex[:index] + (0,) + ex[index + 1:]: co
             for ex, co in poly.to_dict().items() if ex[index] == degree}
    return ring.from_dict(terms)


def replace(poly, index, value):
    variables = list(ring.gens())
    variables[index] = value
    return poly.compose(*variables)


def pole_chart(row, v_shift, e_shift):
    """Specialize all derivatives of torsion to zero, then clear the chart denominators."""
    stop = physical.names.index("tau") + 1
    coefficients = {}
    for ex, co in row.to_dict().items():
        if any(ex[stop:]):
            continue
        radial, parity = divmod(ex[0] - ex[1], 2)
        assert parity == 0
        jets = ex[3:9]
        weight = sum((j + 1) * count for j, count in enumerate(jets))
        v_power = v_shift + 2 * radial - ex[2] - weight
        e_power = e_shift + radial
        assert min(v_power, e_power) >= 0
        key = (v_power, e_power) + jets + (0, 0) + ex[9:stop]
        coefficients[key] = coefficients.get(key, 0) + co
    return ring.from_dict(coefficients)


def pole_constraint():
    raw = physical.planar_rows(physical.ConstantTorsionSection)
    D, F, T = (pole_chart(row, *shift) for row, shift in
               zip(reduced_rows(raw), ((4, 1), (8, 2), (10, 2))))
    P = D.derivative("u2")
    B = P*u2 - D
    assert P == 16*e*(1 - u) and not B.derivative("u2")

    def transport(poly):
        return (v*pole.L*poly.derivative("v") - 2*e*(u + pole.L)*poly.derivative("e")
                + (pole.L*u - y)*poly.derivative("u0") + 2*pole.L*y*poly.derivative("u1"))

    N = (3*pole.L*B - transport(B))*P + B*transport(P) + B*B.derivative("u1")

    def on_graph(row):
        groups = {}
        for ex, co in row.to_dict().items():
            i, j = ex[4:6]
            assert i + 2*j <= 2 and not any(ex[6:9])
            key = ex[:4] + (0, 0) + ex[6:]
            groups.setdefault((i, j), {})[key] = co
        numerator = sum((ring.from_dict(terms)*B**i*N**j*P**(2 - i - 2*j)
                         for (i, j), terms in groups.items()), pole.nil)
        return exact_divide(numerator, v**4)

    f, t = on_graph(F), on_graph(T)
    assert not f.derivative("h04").derivative("h04")
    assert not t.derivative("h04").derivative("h04")
    G = exact_divide(t*f.derivative("h04") - f*t.derivative("h04"), v*e**5)
    assert not G.derivative("h04")
    assert coefficient(G, 0, 0) == 4718592*e*(u - 1)**4*(2*A*m*h03 - A*k1*h03 - 3*h12*h03 + h13)
    J0 = y - coefficient(D, 1, 0)
    assert not J0.derivative("u1")
    assert not replace(coefficient(G, 1, 0), 3, J0)
    h13_value = (A*k1 - 2*A*m + 3*h12)*h03
    H = exact_divide(replace(G, pole.labels.index("h13"), h13_value), v)
    assert not replace(coefficient(H, 1, 0), 3, J0)
    H0 = coefficient(H, 0, 0)
    assert H0.derivative("h22") == -4718592*e*(u - 1)**4
    return coefficient(D, 0, 0), H0


def symbolic(poly):
    return sp.sympify(str(poly).replace("^", "**"), locals=symbols)


def normalized_slope(base, slope):
    """Impose the affine endpoint equation using its nonzero h22 coefficient."""
    h22 = symbols["h22"]
    coeff = sp.factor(base.diff(h22))
    assert coeff != 0 and not coeff.has(h22) and slope.diff(h22, 2) == 0
    return sp.factor((slope - slope.diff(h22)*base/coeff)/coeff)


def strong_pole(H0):
    E, r, M = sp.symbols("E r M")
    twist, mass = symbols["tau"], symbols["m"]
    end_profile = symbols["A"]*symbols["k1"] - 2*symbols["A"]*mass - 80*E

    def endpoint(poly):
        value = symbolic(poly.subs({"u0": -1, "u1": -1}))
        return value.subs(symbols["e"], E).subs(symbols["h12"], end_profile)

    base = endpoint(H0)
    assert sp.factor(base.diff(symbols["h22"])) == -75497472*E
    first = (E*endpoint(H0.derivative("e")) - r*endpoint(H0.derivative("u0"))/2
             - r*(1 - r)*endpoint(H0.derivative("u1"))/2)
    slope = normalized_slope(base, first)
    Q = 2*r**2 - 5*r - 10
    ratio = (2*r**4 - 9*r**3 - 74*r**2 + 125*r + 356)/(24*(r + 2))
    quartic = 19*r**4 - 63*r**3 - 170*r**2 + 438*r + 760
    value = slope.subs(E, r/(16*Q)).subs(mass, M + twist).subs(twist, M*ratio)
    assert sp.cancel(value - r*(r + 3)*quartic/(96*Q**2)) == 0
    assert sp.Poly(quartic, r).count_roots(0, sp.oo) == 0


def weak_pole(D0, H0):
    def through_quadratic(poly):
        return ring.from_dict({ex: co for ex, co in poly.to_dict().items() if ex[1] <= 2})

    J = y - coefficient(D0, 1, 0)
    for degree in (1, 2):
        derivative = through_quadratic(-2*(1 + u)*e*J.derivative("e") + (u - J)*J.derivative("u0"))
        next_jet = 2*J - derivative
        residual = through_quadratic(replace(replace(D0, 4, next_jet), 3, J))
        assert all(ex[1] >= degree for ex in residual.to_dict())
        J -= e**degree*coefficient(residual, 1, degree)
    evaluated = through_quadratic(replace(through_quadratic(H0), 3, J))
    assert not coefficient(evaluated, 1, 0)
    base = coefficient(evaluated, 1, 1)
    first = coefficient(evaluated, 1, 2) + 20*(pole.q - 1)**2*base.derivative("u0")

    def endpoint(poly):
        at_q = replace(poly, 2, pole.q)
        return symbolic(replace(at_q, pole.labels.index("h12"), A*k1 - 2*A*m + 1 + pole.q))

    base, first = endpoint(base), endpoint(first)
    q, twist, mass = symbols["q"], symbols["tau"], symbols["m"]
    assert sp.factor(base.diff(symbols["h22"])) == -4718592*(q - 1)**4
    slope = normalized_slope(base, first)
    M = sp.Symbol("M")
    ratio = -(20*q**2 - 58*q + 11)/(6*(q - 1))
    value = slope.subs(mass, M + twist).subs(twist, M*ratio)
    assert sp.cancel(value + (q - 1)*(2*q - 1)*(2*q**2 - 8*q + 9)/3) == 0


if __name__ == "__main__":
    first_row, constraint = pole_constraint()
    strong_pole(constraint)
    weak_pole(first_row, constraint)
    print("Verified all three fixed-torsion curl rows, both pole identities and the positive-root exclusion.")
