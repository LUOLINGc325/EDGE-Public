"""Exact rank and leading-balance checks on the weighted boundary of the phase surface."""
from math import factorial

from flint import fmpq_poly
import sympy as sp

from common_kernel_algebraic import (
    A as profile_A, a0, arclength, e, f, h, lam, mixed_drift, monomials,
    p, p1, p2, t, t1, t2, w, z,
)
from common_kernel_phase import differentiate_numerator, phase_ring, principal_numerator


def centre_gradients():
    """Differentiate first, then restrict to zero k and b."""
    primitive = principal_numerator(*phase_ring.gens())
    rows = []
    for power_d in range(2, 6):
        primitive = differentiate_numerator(primitive, power_d)
        if power_d >= 3:
            rows.append([
                {powers[:4]: c for powers, c in primitive.derivative(i).to_dict().items()
                 if powers[4:] == (0, 0)}
                for i in (3, 4, 5)
            ])
    return rows


def quadratic_determinant(matrix, square):
    """Return the coefficients of 1 and y in a 3 by 3 determinant with y²=square."""
    def multiply(left, right):
        a, b = left
        c, d = right
        return a*c + square*b*d, a*d + b*c

    even = odd = 0
    for i in range(3):
        for sign in (1, -1):
            first = multiply(matrix[0][i], matrix[1][(i + sign) % 3])
            a, b = multiply(first, matrix[2][(i - sign) % 3])
            even += sign*a
            odd += sign*b
    return even, odd


def determinant_at_curvature(rows, energy, x):
    """Keep j indeterminate. Substitute v=V/L and u=y/L at Z=x."""
    j = fmpq_poly([0, 1])
    denominator = 2*x*j
    v_numerator = 2*energy**2*(energy - x) - j**2
    square = denominator**2*(energy - x) - v_numerator**2
    matrix = []
    for row in rows:
        row_degree = max(p + t for entry in row for _, p, t, _ in entry)
        values = []
        for entry in row:
            parts = [fmpq_poly(), fmpq_poly()]
            for (z, p, t, j_power), coefficient in entry.items():
                weight = coefficient*x**z*j**j_power*denominator**(row_degree - p - t)
                parts[p % 2] += weight*square**(p // 2)*v_numerator**t
            values.append(parts)
        matrix.append(values)
    return quadratic_determinant(matrix, square)


def uniform_rank():
    rows = centre_gradients()
    j = fmpq_poly([0, 1])
    for energy, exponent in ((1, 33), (0, 51)):
        common = fmpq_poly()
        for x in (-1, 2):
            even, odd = determinant_at_curvature(rows, energy, x)
            assert odd == 0
            common = common.gcd(even)
        assert common == j**exponent

    # The separate fibre H=j=0 has Z=-(u²+v²); choose u=v=1.
    matrix = [[(sum(c*(-2)**z for (z, _, _, a), c in entry.items() if a == 0), 0)
               for entry in row] for row in rows]
    assert quadratic_determinant(matrix, 0) == (-19327352832, 0)


def centre_identities():
    z, u, v, j, k, b = sp.symbols("z u v j k b")
    d = u*u + v*v
    energy = d + z
    invariant = (j*j + 2*z*v*j)/d - 2*energy**2
    rotation = j + (2*d + z)*v
    field = (2*u*z, (u*z*(b-u) + v*rotation)/d,
             (v*z*(b-u) - u*rotation)/d, k - 6*b*z*v)
    variables = (z, u, v, j)

    def drift(expr):
        return sum(expr.diff(q)*speed for q, speed in zip(variables, field))

    assert sp.cancel(drift(energy) - 2*b*z) == 0
    assert sp.cancel(v*field[1] - u*field[2] - (2*energy - z)*v - j) == 0
    centre = {b: 0, k: 0}
    assert sp.cancel(drift(invariant).subs(centre)) == 0
    primitive = principal_numerator(z, u, v, j, k, b)/(z*z*d*d)
    assert sp.cancel(primitive.subs(centre) + u*invariant/z**2) == 0
    assert sp.cancel(z*(j + 2*v*energy)/d + j - energy*(invariant + 2*energy**2)/j) == 0

    x, rho = sp.symbols("x rho")
    cubic = 4*rho*x*x*(1-x) - (2-rho-2*x)**2
    assert sp.groebner([cubic, cubic.diff(x), cubic.diff(x, 2)], x, rho) == sp.groebner([1], x, rho)


def infinity_balance():
    """Check the normalized mixed primitive for every Puiseux exponent above -3."""
    # A=us, B=d/(Zs), L=j/(dv), E=1/s and Q=1/(s²d).
    # The k term is estimated separately. Eliminate v²=d-u² exactly.
    z, u, v, b, A, B, L, E, Q, delta = sp.symbols("z u v b A B L E Q delta", nonzero=True)
    numerator = principal_numerator(z, u, v, L*(u*u+v*v)*v, 0, b)
    terms = sp.Poly(numerator, v).terms()
    assert all(power % 2 == 0 for (power,), _ in terms)
    reduced = sum(coeff*(delta-u*u)**(power//2) for (power,), coeff in terms)
    scaled = sp.cancel((E*reduced/(z*z*delta**2)).subs({z: delta*E/B, u: A*E})
                       .subs(delta, E**2/Q))
    assert sp.denom(scaled).free_symbols.isdisjoint({E, Q})
    leading = scaled.subs({E: 0, Q: 0, L: -2})
    assert sp.simplify(leading - 2*b*B + 2*A*B*B) == 0
    alpha = sp.Symbol("alpha")
    assert sp.factor(leading.subs({A: alpha/2, B: 2*b/(alpha + 1)})) == 4*b*b/(alpha + 1)**2


def stationary_balance():
    """Take the first nonzero normal terms at the generic stationary (Z,v) plane."""
    z, u, v, j, k, b = sp.symbols("z u v j k b")
    P, B, x, E, dp = sp.symbols("P B x E dp")
    d = u*u + v*v
    j0 = -(2*v*v + z)*v
    dz = 2*z*P
    dv = z*(B-P)/v
    dx = 2*(B - (x+1)*P)
    A = (4*x+1)*P - B
    K = z**2*A/v
    X = {x: v*v/z}
    assert sp.cancel(2*v*dv/z - v*v*dz/z**2 - dx.subs(X)) == 0
    assert sp.cancel(6*B*z*v + j0.diff(z)*dz + j0.diff(v)*dv - K.subs(X)) == 0
    dk = K.diff(z)*dz + K.diff(v)*dv + K.diff(x)*dx + K.diff(P)*dp + K.diff(B)*E
    k_equation = (4*x+1)*dp + 4*P*dx - E + (3*P - dx/(2*x))*A - 2*E*x
    assert sp.cancel((v/z**2*(dk - 2*E*z*v) - k_equation).subs(X)) == 0
    primitive = principal_numerator(z, u, v, j, k, b)/(z**2*d**2)
    linear = sum(primitive.diff(q)*s for q, s in ((u, P), (b, B), (k, K), (j, 0)))
    value = linear.subs({u: 0, b: 0, k: 0, j: j0})
    expected = 2*((x + 19)*B - x*(x + 4)*P)
    assert sp.cancel((value - expected).subs(X)) == 0

    # When B vanishes at this order, the constant mixed primitive fixes DP.
    dp_zero = 2*(x + 1)*(2*x + 4)*P**2/(x*(x+4))
    assert k_equation.subs({B: 0, E: 0, dp: dp_zero}).subs(x, 1) == 33*P**2

    # For B constant nonzero or DB=E nonzero, eliminate DP exactly. In both
    # cases the second drift gives a nonzero algebraic equation in time and x.
    s, beta, a, c2, c1, c0 = sp.symbols("s beta a c2 c1 c0")
    unforced = (x + 19 + beta*s/2)/(x*(x+4))
    forced = (s*(x+19) - (a*s**3 + c2*s*s + c1*s + c0))/(x*(x+4))
    for b_profile, forcing, time_speed, speed, order, coefficient in (
        (1, 0, 1, unforced, 2, -beta**2/4),
        (s, E, E, forced, 6, -a**2),
    ):
        dx_sub = dx.subs({P: speed, B: b_profile})
        dp_sub = time_speed*speed.diff(s) + dx_sub*speed.diff(x)
        evaluated = k_equation.subs({dp: dp_sub, E: forcing, P: speed, B: b_profile},
                                    simultaneous=True).subs(x, -1)
        poly = sp.Poly(evaluated.expand(), s)
        assert poly.degree() == order and poly.LC() == coefficient


def original_slow_layers():
    """Bound every omitted monomial of the physical curl slots for all 0<g<=1."""
    primitive, source = mixed_drift()
    dt = (h*z*w - p*p1 - p*z)/t
    ddt = arclength(dt).subs(t1, dt)
    x = t*t/z
    c03, c12 = sp.symbols("c03 c12")
    shift = -3*profile_A*h - 3*a0*e*h/2 - 6*c12*e
    retained = (3*(e*f*f - 8*lam)*w**3 - 9*c03*e*w**2 + shift*w
                + 2*((x + 19)*h*w - x*(x + 4)*p))
    retained_source = 3*profile_A*e/2 + 3*a0*e**2/4 + 3*h*w*w/2 - 3*e
    variables = (z, p, p1, p2, t, w)
    for row, leading, bound in ((primitive, retained, 1), (source, retained_source, 2)):
        remainder = row.xreplace({t1: dt, t2: ddt}) - leading
        for powers, coefficient in monomials(remainder, variables).items():
            if coefficient.expand() == 0:
                continue
            z_power, speed, first, second, torsion, shear = powers
            # With delta=1-g, the exponent is intercept+slope*delta.
            # The strict bound at zero and weak bound at one imply strictness
            # everywhere on [0,1). A time derivative adds at most delta.
            intercept = 2*z_power + torsion
            slope = speed + 2*first + 3*second + shear
            assert intercept < 0 and intercept + slope <= bound


def complex_shear_determinant():
    """Jacobian at U=iZ,V=0 on the infinite-shear chart for every u,v, at Z=1."""
    u, v, beta = sp.symbols("u v beta")
    d = u*u + v*v
    numerator = principal_numerator(*phase_ring.gens())
    matrix = []
    for r in (1, 2, 3):
        numerator = differentiate_numerator(numerator, r + 1)
        # G_r has layers of fast degree r+3,r+2,r+1. For each layer keep
        # its U derivative, V derivative and value at U=i,V=0.
        layers = [[0, 0, 0] for _ in range(3)]
        for (_, p_power, t_power, j_power, k_power, b_power), c in numerator.to_dict().items():
            layer = r + 3 - j_power - 2*k_power - b_power
            if not 0 <= layer <= 2:
                continue
            term = sp.Rational(str(c))*u**p_power*v**t_power
            if k_power == 0:
                layers[layer][2] += term*sp.I**j_power
                if j_power:
                    layers[layer][0] += term*j_power*sp.I**(j_power-1)
            if k_power == 1:
                layers[layer][1] += term*sp.I**j_power
        if r == 1:
            layers[2][2] += beta*d**3
            first = layers
            matrix.append([layers[0][0], layers[0][1], layers[1][2]])
        else:
            factor = (-2)**(r-1)*factorial(r+1)//2
            matrix.append([layers[1][0] - factor*first[1][0],
                           layers[1][1] - factor*first[1][1],
                           layers[2][2] - factor*first[2][2]])
    matrix = [[sp.Poly(entry, u, v, beta, extension=sp.I) for entry in row] for row in matrix]
    determinant = sum(sign*matrix[0][i]*matrix[1][(i+sign) % 3]*matrix[2][(i-sign) % 3]
                      for i in range(3) for sign in (1, -1))
    expected = -3072*(u-sp.I*v)**4*(u+sp.I*v)**7
    assert determinant == sp.Poly(expected, u, v, beta, extension=sp.I)


if __name__ == "__main__":
    centre_identities()
    infinity_balance()
    uniform_rank()
    stationary_balance()
    original_slow_layers()
    complex_shear_determinant()
    print("PASS  infinity balance, centre ranks, cubics, both slow limits, physical curl and full complex shear determinant")
