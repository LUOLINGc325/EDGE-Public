"""Exact coefficients in the nonlinear compatibility conditions of planar and spatial axes."""

import sympy as sp


def planar_obstruction():
    m, m1, m2, m3, m4 = jets = sp.symbols("m m1 m2 m3 m4")
    sigma, eta, area, spin, circulation = sp.symbols("sigma eta d nu C")
    b = area / m
    curvature = eta / m
    sigma_prime = circulation / b**2 - spin * (1 + m**2 / b**2 + sigma**2)

    def scalar_derivative(value):
        return sp.expand(
            sum(sp.diff(value, x) * dx for x, dx in zip(jets, jets[1:]))
            + sp.diff(value, sigma) * sigma_prime
        )

    def frame_derivative(value):
        tangent, normal, vertical = value
        return sp.Matrix([
            scalar_derivative(tangent) - curvature * normal,
            scalar_derivative(normal) + curvature * tangent,
            scalar_derivative(vertical),
        ]).applyfunc(sp.expand)

    transverse = sp.Matrix([[0, 0], [m, 0], [b * sigma, b]])
    transverse_prime = sp.Matrix.hstack(*(frame_derivative(transverse[:, i]) for i in range(2)))
    quarter_turn = sp.Matrix([[0, -1], [1, 0]])
    gram = transverse.T * transverse
    connection = transverse.T * transverse_prime
    linear_beta = circulation * quarter_turn / 2
    tangent_hessian = (linear_beta - connection - spin * gram * quarter_turn).applyfunc(sp.expand)
    assert tangent_hessian == tangent_hessian.T

    mixed = quarter_turn.T * (tangent_hessian + connection)
    normal_q = (
        transverse_prime.T * transverse_prime
        + tangent_hessian.applyfunc(scalar_derivative)
        + spin * (mixed + mixed.T) / 2
        - sp.diag(eta**2, 0) + spin * circulation * sp.eye(2) / 2
    ).applyfunc(lambda value: sp.expand(value / eta))
    second_q = sp.Matrix([
        [0, -eta - normal_q[0, 0]],
        [-eta - normal_q[0, 0], -normal_q[0, 1]],
    ])
    gamma = {
        (i, j): (sp.Matrix([tangent_hessian[i, j], 0, 0])
                 + transverse * sp.Matrix([normal_q[i, j], second_q[i, j]])).applyfunc(sp.expand)
        for i in range(2) for j in range(2)
    }
    velocity_gradient = transverse_prime + spin * transverse * quarter_turn

    def velocity_hessian(i, j):
        result = frame_derivative(gamma[i, j])
        for k in range(2):
            result += spin * (quarter_turn[k, i] * gamma[k, j] + quarter_turn[k, j] * gamma[k, i])
        return result.applyfunc(sp.expand)

    normalized_curl = []
    for j in range(2):
        coefficient = (
            2 * eta * linear_beta[1, j] + (2 * eta * circulation if j == 0 else 0)
            + velocity_hessian(0, j).dot(transverse[:, 1])
            - velocity_hessian(1, j).dot(transverse[:, 0])
            + velocity_gradient[:, 0].dot(gamma[1, j])
            - velocity_gradient[:, 1].dot(gamma[0, j])
        )
        normalized_curl.append(sp.expand(coefficient / b**2))
    zu, zv = normalized_curl
    obstruction = sp.expand(spin * zu + scalar_derivative(zv) + 2 * spin * sigma * zv)
    return obstruction, jets, sigma, eta, spin, circulation


def general_axis_coefficients():
    """Retain torsion and a zero or nilpotent transverse linearization in action coordinates."""
    radius, first, second, third, fourth = jets = sp.symbols("r r1 r2 r3 r4")
    tilt, circulation, upper, lower = sp.symbols("tilt circulation upper lower")
    torsion, torsion1, torsion2, torsion3, torsion4 = twists = sp.symbols("tau tau1 tau2 tau3 tau4")
    variables = (radius, first, second, third, tilt, *twists[:-1])
    derivatives = (first, second, third, fourth,
                   (circulation - 2 * torsion) * radius**2 - lower + upper * (radius**4 + tilt**2),
                   *twists[1:])

    def ds(value):
        return sp.expand(sum(sp.diff(value, x) * dx for x, dx in zip(variables, derivatives)))

    def frenet(value):
        t, n, z = value
        return sp.Matrix([ds(t) - n / radius, ds(n) + t / radius - torsion*z,
                          ds(z) + torsion*n]).applyfunc(sp.expand)

    basis = sp.Matrix([[0, 0], [radius, 0], [tilt / radius, 1 / radius]])
    basis_prime = sp.Matrix.hstack(*(frenet(basis[:, j]) for j in range(2)))
    quarter_turn = sp.Matrix([[0, -1], [1, 0]])
    linear = sp.Matrix([[0, upper], [lower, 0]])
    connection = basis.T * basis_prime
    tangent = (circulation * quarter_turn / 2 - connection - basis.T * basis * linear).applyfunc(sp.expand)
    assert tangent == tangent.T
    mixed = linear.T * (tangent + connection)
    p11, p12, p22 = sp.symbols("p11 p12 p22")
    q1 = (basis_prime.T * basis_prime + tangent.applyfunc(ds) + (mixed + mixed.T) / 2
          + sp.Matrix([[p11, p12], [p12, p22]])).applyfunc(sp.expand)
    q2 = sp.Matrix([[0, 1 - q1[0, 0]], [1 - q1[0, 0], -q1[0, 1]]])
    unit_t = sp.Matrix([1, 0, 0])
    embedding = {(i, j): (unit_t * tangent[i, j] + basis * sp.Matrix([q1[i, j], q2[i, j]])).applyfunc(sp.expand)
                 for i in range(2) for j in range(2)}
    speed_gradient = (2, 0)
    field_gradient = basis_prime + basis * linear + unit_t * sp.Matrix([speed_gradient])
    v11, v12, v22, w11, w12, w22 = sp.symbols("v11 v12 v22 w11 w12 w22")
    velocity_hessians = (sp.Matrix([[v11, v12], [v12, v22]]), sp.Matrix([[w11, w12], [w12, w22]]))

    def hessian(i, j):
        # The omitted longitudinal term is orthogonal to both transverse basis vectors.
        result = speed_gradient[i] * basis_prime[:, j] + speed_gradient[j] * basis_prime[:, i]
        result += frenet(embedding[i, j]) + basis * sp.Matrix([mat[i, j] for mat in velocity_hessians])
        for index in range(2):
            result += embedding[index, j] * linear[index, i] + embedding[index, i] * linear[index, j]
        return result.applyfunc(sp.expand)

    curl = []
    for j in range(2):
        value = (hessian(0, j).dot(basis[:, 1]) + field_gradient[:, 0].dot(embedding[1, j])
                 - hessian(1, j).dot(basis[:, 0]) - field_gradient[:, 1].dot(embedding[0, j]))
        curl.append(sp.expand(radius**2 * value))
    wu, wv = sp.symbols("wu wv")
    zu, zv = curl
    condition = sp.expand(ds(zv - wv * radius**2) - 2 * upper * tilt * (zv - wv * radius**2)
                          - upper * (zu - wu * radius**2))
    poly = sp.Poly(condition, tilt)
    assert poly.degree() == 3 and sp.factor(poly.nth(3)) == 32 * upper**3 * radius * first
    special = (8 * first * second - (8 * first**3 + 2 * first) / radius
               - v22 * (radius**4 + tilt**2) + (2 * p22 * lower + v12 - w22) * tilt
               - 2 * p12 * lower + w12 - wv * radius**2)
    planar = {upper: 0, **dict.fromkeys(twists, 0)}
    assert sp.expand(zv.subs(planar) - wv * radius**2 - special) == 0
    # With zero upper entry the v slot itself, before arclength differentiation,
    # determines one second-order component for every lower entry and disk Hessian.
    lower_rank = zv.subs(upper, 0)
    assert sp.expand(sp.diff(lower_rank, second)-8*first) == 0
    assert sp.expand(sp.diff(lower_rank, torsion1)+4*radius**2*(circulation-2*torsion)) == 0
    zero_hessian = dict.fromkeys((upper, lower, v11, v12, v22, w11, w12, w22), 0)
    first_integral = (4*first**2 + 1)/radius**2 + (circulation-2*torsion)**2
    assert sp.expand(zv.subs(zero_hessian)-radius**2*ds(first_integral)) == 0
    lower_nilpotent = {key:value for key,value in zero_hessian.items() if key != lower}
    assert sp.expand(zv.subs(lower_nilpotent)-radius**2*ds(first_integral)
                     -2*lower*(p22*tilt-p12)) == 0
    assert sp.expand(sp.diff(condition, third) - 8 * (first - upper * radius * tilt)) == 0
    assert sp.expand(sp.diff(condition, torsion2) + 4*radius**2*(circulation + 2*upper*radius**2 - 2*torsion)) == 0
    assert sp.diff(condition, fourth) == 0 and sp.diff(condition, torsion3) == 0
    # At a simple complex zero of the squared speed use x = radius**(1/3).
    # The multipliers below are arbitrary bounded quantities, including the limiting tilt.
    x, i0, i2, i3, i4, t1, t2, t3 = sp.symbols("x i0 i2 i3 i4 t1 t2 t3")
    scaling = {radius: x**3, first: i0, second: i2/x, third: i3/x**4, fourth: i4/x**7,
               torsion1: t1/x, torsion2: t2/x**4, torsion3: t3/x**7}
    for value, exponent, coefficient in (
        (condition, -6, 2*i0**2*(4*i0**2 + 1)),
        (zv.subs(upper, 0) - wv*radius**2, -3, -2*i0*(4*i0**2 + 1)),
    ):
        scaled = sp.expand(value.subs(scaling, simultaneous=True))
        assert min(term.as_powers_dict().get(x, 0) for term in scaled.as_ordered_terms()) == exponent
        assert sp.factor(scaled.coeff(x, exponent) - coefficient) == 0
    print("general cubic coefficient =", sp.factor(poly.nth(3)))
    print("zero-upper-entry identity and both simple-isotropic-point leading terms verified")
    v, profile, limit = sp.symbols("v profile limit")
    pole_scaling = {**scaling, tilt: v / (upper*x**3)}
    pole = sp.expand(condition.subs(pole_scaling, simultaneous=True))
    leading = (8*i0**4 + 24*i0**3*v - 32*i0**2*v**2 + 2*i0**2
               + 32*i0*v**3 + 6*i0*v - 4*v**2 + profile*v**2)
    combination = (circulation*lower*upper - 2*lower*p22 - 4*p11*upper + 2*w22)/(2*upper)
    assert sp.expand(pole.coeff(x, -6) - leading.subs(profile, combination)) == 0
    assert all(term.as_powers_dict().get(x, 0) >= -6 for term in pole.as_ordered_terms())
    assert pole.coeff(x, -5) == 0
    subleading = -2*((4*i0**2 + 1)*i2 - 8*i0*i3)
    assert sp.expand(pole.coeff(x, -4).subs(v, -i0) - subleading) == 0
    at_root = {i0: limit, v: -limit, profile: 80*limit**2 + 8}
    assert leading.subs(at_root).expand() == 0
    variation = (sp.diff(leading, i0) - sp.Rational(3, 5)*sp.diff(leading, v)).subs(at_root)
    variation += subleading.subs({i0: limit, i2: 2*limit/3, i3: -2*limit**2/9})
    assert sp.rem(sp.expand(variation), limit**2 + 9, limit) == 21472*limit/15
    print("singular branch subleading coefficient per unit variation = 21472*limit/15")
    return condition, jets, tilt


def morse_principal_symbol():
    """Project the cubic harmonic complement and restore physical curvature/torsion jets."""
    x, y, t, k, a, b, e, circulation, spin, radius, z = sp.symbols(
        "x y t k a b E C nu r z", nonzero=True)
    coordinate = sp.Matrix([x, y])
    quarter_turn = sp.Matrix([[0, -1], [1, 0]])
    strain = sp.Matrix([[a, b], [b, -a]])
    grad = lambda value: sp.Matrix([sp.diff(value, x), sp.diff(value, y)])
    curl = lambda vec: sp.diff(vec[1], x)-sp.diff(vec[0], y)
    laplace = lambda value: sp.diff(value, x, 2)+sp.diff(value, y, 2)
    potential = -(t*(x**3-3*x*y**2)+k*(3*x**2*y-y**3))/(12*e)
    harmonic = grad(potential)
    first = laplace((coordinate.T*(2*strain+circulation*quarter_turn)*harmonic)[0])
    second = (coordinate.T*quarter_turn*grad(curl(strain*harmonic)))[0]
    projection = (first-2*second)/3
    assert sp.simplify(projection+2*((a*t+b*k)*x+(a*k-b*t)*y)/e) == 0
    principal = sp.Matrix([[2*a/spin, 2*b/spin], [b, -a]])*sp.diag(2/radius, -2)/z
    assert sp.factor(principal.det()-8*(a*a+b*b)/(spin*radius*z*z)) == 0
    print("noncharacteristic Morse determinant = 8*(a**2+b**2)/(nu*r*z**2)")


def periodic_orbit_metric_identities():
    """Check the angular inverse and its only third spatial derivatives mode by mode."""
    radius, height, mode = sp.symbols("R Z d", nonzero=True)
    A, tilt, C = (sp.Function(name)(radius, height) for name in ("A", "b", "C"))
    dr = lambda field: sp.diff(field, radius)
    dz = lambda field: sp.diff(field, height)
    speed = A + radius*mode*tilt
    mixed_r = radius**2*dr(tilt) + mode*A
    mixed_z = radius**2*dz(tilt) + mode*C
    volume = dr(A) + A/radius + mode*tilt + dz(C)
    f = (mixed_r-mode*speed)/radius
    h = dz(mixed_z) + mode*(dr(speed)+speed/radius-volume)
    q = mode**2*(1+mode**2)
    recover = lambda f0, h0: (2+mode**2)*h0-radius*dr(h0)+radius**2*dz(dz(f0)) + mode**2*(radius*dr(f0)-f0)
    assert sp.simplify(2*q*tilt-recover(f,h)) == 0
    assert sp.simplify(dr(C)-(2+mode**2)*C/radius
                       -(dr(mixed_z)-(2+mode**2)*mixed_z/radius-radius*dz(f))/mode) == 0
    M, N = (sp.Function(name)(radius,height) for name in ("M", "N"))
    recovered_height = (N-radius**2*dz(recover(M/radius,dz(N)))/(2*q))/mode
    spatial_top = {v: sp.factor(recovered_height.expand().coeff(v))
                   for v in recovered_height.atoms(sp.Derivative) if len(v.variables)==3}
    assert spatial_top == {dz(dz(dz(M))): -radius**3/(2*mode*q),
                           dr(dz(dz(N))): radius**3/(2*mode*q)}
    print("periodic orbit metric inverse and high angular multipliers = exact")


def cylindrical_metric_inverse():
    """Eliminate the cylindrical pitch mode without division by its axial symbol."""
    R, h, hp, T, Z = sp.symbols("R h hp T Z", nonzero=True)
    G, angular, shear = R*R+h*h, T-h*Z, 2*h-R*hp
    matrix = sp.Matrix([[Z, T],[-(T**3+T+R*hp*Z), G*Z+shear*T]])
    P = T**4+T*T+2*h*T*Z+G*Z**2
    assert sp.expand(matrix.det()-P) == 0
    dP = P.diff(R)+hp*P.diff(h)+hp*Z*P.diff(T)
    assert sp.expand(dP-2*Z*(2*hp*T*(T*T+1)+(R+2*h*hp)*Z)) == 0
    multiplier = T-2*h*Z - h*h/G*(T**3+T+2*h*Z)
    assert sp.simplify(angular**2-multiplier*T-h*h*P/G) == 0
    coeff = 2*hp/(R+2*h*hp)
    substituted = sp.Poly(P.subs(Z,-coeff*T*(1+T*T)),T)
    assert substituted.degree() == 6 and sp.simplify(substituted.LC()-G*coeff**2) == 0
    print("cylindrical metric determinant and smooth finite elimination = exact")


def mirror_transport_identities():
    e, t, tau = sp.symbols("e t tau")
    volume, flux, radial, vertical, speed, connection = [
        sp.Function(name)(e, t) for name in ("J", "I", "b", "d", "c", "k")
    ]
    A, W, angular = [sp.Function(name)(e, t, tau) for name in ("A", "W", "v")]
    xe, xt = flux*A/volume, flux*W/volume
    # Contract Cartan's identity with the symmetry generator; combine with div X.
    change_flux = xe*flux.diff(e) + xt*flux.diff(t)
    hu = -flux*(angular.diff(tau) + connection*xe.diff(tau)) - change_flux
    divergence = ((volume*xe).diff(e) + (volume*xt).diff(t)
                  + volume*angular.diff(tau))
    first = W.diff(t) + A.diff(e) - connection*A.diff(tau) - volume*hu/flux**2
    assert sp.simplify(first-divergence/flux) == 0

    def along_field(value):
        return radial*value.diff(e) + vertical*value.diff(t) + speed*value.diff(tau)

    vertical_bracket = along_field(xt) - xe*vertical.diff(e) - xt*vertical.diff(t)
    second = (along_field(W) + radial.diff(e)*W
              - volume*(vertical_bracket+xe*vertical.diff(e))/flux)
    field_divergence = ((volume*radial).diff(e)+(volume*vertical).diff(t))/volume
    assert sp.simplify(second-W*(field_divergence-along_field(flux)/flux)) == 0
    print("mirror transport in independent orbit coordinates = exact")


def quartic_axis_variations():
    """Check both quartic angular drifts and the nonlinear periodic compatibility."""
    p, t, z, D, J, J1, C, Cu = sp.symbols("p t z D J J1 C Cu")
    slope = (2*D*t+J)/(D-z)
    ps, ts, zs = -z+t*slope, -p*slope, 2*p*z
    def along(value):
        return sum(value.diff(v)*dv for v, dv in ((p, ps), (t, ts), (z, zs), (J, J1)))
    def reduce_on_axis(value):
        num, den = sp.cancel(value).as_numer_denom()
        return sp.factor(sp.rem(num, p*p-D+z+t*t, p)/den)
    tau, ws = t+C/2, t/(2*z)
    lv, normal_spin = -(2*p*tau+ts), ps+p*p-tau*tau
    lu = reduce_on_axis((ps-p*p-3*tau*tau+2*C*tau)/(4*z)-1)
    du_p = reduce_on_axis(along(lu)+ws*lv-p)
    du_t = reduce_on_axis(along(-lv/(4*z))+ws*normal_spin-C-Cu/2)
    L = (3*C*C/8 - (2*C+Cu)*t - 7*D/2 + J*(2*D*t+J)/(2*D*(z-D))
         - (C*C*D*D-2*C*D*J-4*D**3+2*J*J)/(4*D*z))
    assert reduce_on_axis(2*p*du_p+2*t*du_t+2*z*lu-L) == 0
    assert reduce_on_axis(J*(2*D*t+J)/(2*D*(z-D))-(ps+z)+((ps+z)**2+ts**2)/(2*D)) == 0
    a, b, m, moment, x = sp.symbols("a b m k0 x", nonzero=True)
    c, d = 2*b*m-a*moment, 2*(2*b*m-a*moment)*m-b*moment
    delta = b*b-a*c
    cubic = a*x**3+3*b*x*x+3*c*x+d
    assert sp.factor(sp.discriminant(cubic,x)-108*delta**2*(moment-m*m)) == 0
    print("two quartic drift equations and cubic discriminant = exact")

    u, v, eta = sp.symbols("u v eta", real=True)
    square = ((v+b*u)**2+eta*u*u)**2
    h0, h1, h2 = [sp.diff(square, u, j, v, 4-j) for j in range(3)]
    assert sp.expand(h1*h1-h0*h2+h0*h0*eta/3) == 0
    eps, w0, w1, p1, t1 = sp.symbols("eps w0 w1 p1 t1")
    radius = D-eps**2*(p*p+t*t)
    Y = 1/(4*radius)
    w = w0+eps*w1
    source = -h0*Y-(c-2*w*b+w*w*h0)/Y
    assert sp.factor(sp.diff(source, eps).subs(eps,0)-8*D*(b-h0*w0)*w1) == 0
    square_source = Y+((eps*w1)**2+eta/3)/Y
    assert sp.diff(square_source,eps).subs(eps,0) == 0
    angular_current = eps**2*(t*p1-p*t1)-(2*D-radius)*eps*t
    assert sp.diff(angular_current,eps).subs(eps,0) == -D*t
    print("quartic positive square sign and circular first variations = exact")


def binormal_period_identities():
    """Check the mixed Frenet variations and pointwise periodic conservation law."""
    ell = sp.symbols("ell", real=True)
    curvature, torsion, drift, vertical = (
        sp.Function(name)(ell) for name in ("kappa", "tau", "A", "g")
    )
    circulation, circulation_v = sp.symbols("C C_v")
    prime = lambda expr: sp.diff(expr, ell)
    curvature_v = -2*prime(curvature)*torsion - curvature*prime(torsion)
    torsion_v = prime(prime(prime(curvature))/curvature - torsion**2 + curvature**2/2)
    p = prime(curvature)/curvature
    w_prime = (2*torsion-circulation)/curvature**2
    w_v = -1 + 2*(prime(p)-torsion*(2*torsion-circulation))/curvature**2
    normal = drift*curvature + prime(curvature)/curvature**2 - vertical*torsion
    binormal = prime(vertical)-torsion/curvature
    curvature_u = prime(normal)-binormal*torsion-curvature
    tangent_residual = circulation-torsion-vertical*prime(curvature)+curvature*binormal
    assert sp.simplify(tangent_residual - curvature**2*(prime(vertical/curvature)-w_prime)) == 0
    vertical_v = (curvature_u-drift*prime(curvature)
                  + (prime(prime(curvature))/curvature-torsion**2)/curvature)
    reconstructed = (vertical_v - (vertical/curvature)*curvature_v)/curvature
    reconstructed = reconstructed.subs(prime(drift), 0)
    reconstructed = reconstructed.subs(prime(vertical), curvature*w_prime + vertical*p)
    assert sp.simplify(reconstructed-w_v) == 0
    mixed = (2*torsion_v-circulation_v)/curvature**2
    mixed -= 2*w_prime*curvature_v/curvature + prime(w_v)
    invariant = 4*p**2+curvature**2+(2*torsion-circulation)**2
    assert sp.simplify(curvature**2*mixed-prime(invariant)+circulation_v) == 0

    p, t, z = (sp.Function(name)(ell) for name in ("p", "t", "z"))
    level, first_integral = sp.symbols("D J")
    p_dot = -prime(prime(t))-2*prime(p*t)
    t_dot = prime(prime(p)+p**2-t**2+2*z)
    z_dot = -2*prime(z*t)
    flux = t*prime(p)-p*prime(t)-2*level*t+z*t
    balance = 2*p*p_dot+2*t*t_dot+z_dot-2*prime(flux)
    assert sp.expand(balance.subs(level, p**2+t**2+z).subs(
        prime(z), -2*p*prime(p)-2*t*prime(t))) == 0
    measured = (z*t+first_integral/2)/(level-z)
    t_prime = -p*(2*level*t+first_integral)/(level-z)
    assert sp.factor(prime(measured).subs({prime(t): t_prime, prime(z): 2*p*z})) == 0
    # Retain the cubic transverse Hamiltonian velocity for a quartic flux.
    u, v, kappa, w = sp.symbols("u v kappa w", nonzero=True)
    coeff = sp.symbols("h0:5")
    quartic = sum(h*u**i*v**(4-i) for i, h in enumerate(coeff))
    xi, eta = -sp.diff(quartic, v), sp.diff(quartic, u)
    xt = -(1/kappa**2+kappa**2*w**2)*xi-kappa**2*w*eta
    yt = -kappa**2*(w*xi+eta)
    delta = sp.diff(yt, u)-sp.diff(xt, v)
    contracted = (-sp.diff(quartic, v, 4)/kappa**2 - kappa**2*(
        sp.diff(quartic, u, 2, v, 2)-2*w*sp.diff(quartic, u, v, 3)
        + w**2*sp.diff(quartic, v, 4)))
    assert sp.expand(sp.diff(delta, v, 2)-contracted) == 0
    mixed_contraction = (-sp.diff(quartic,u,v,3)/kappa**2 - kappa**2*(
        sp.diff(quartic,u,3,v)-2*w*sp.diff(quartic,u,2,v,2)+w*w*sp.diff(quartic,u,v,3)))
    assert sp.expand(sp.diff(delta,u,v)-mixed_contraction) == 0
    circular = {coeff[0]: 1, coeff[1]: 0, coeff[2]: 2, coeff[3]: 0, coeff[4]: 1,
                kappa: 1, w: 0}
    assert contracted.subs(circular) == -32
    # A circular (w,Y) trajectory would force a rational square after (7).
    y, center, plane_radius, invariant_level = sp.symbols(
        "y center plane_radius invariant_level", nonzero=True
    )
    local_defect = invariant_level - 1/(4*y)
    arc_factor = plane_radius**2 - (y-center)**2
    drift = center*(2*invariant_level-1/(4*y))-sp.Rational(1,4)
    assert sp.simplify(2*y*local_defect
                       -(2*invariant_level-1/(4*y))*(y-center)-drift) == 0
    drift_derivative = (sp.diff(local_defect, y)*drift
                        + 2*local_defect*sp.diff(drift, y))
    j_value = sp.sqrt(local_defect)*drift/plane_radius
    y_speed_squared = 4*y**2*local_defect*arc_factor/plane_radius**2
    assert sp.simplify(sp.diff(j_value,y)**2*y_speed_squared
                       - arc_factor*(y*drift_derivative/plane_radius**2)**2) == 0
    print("binormal mixed derivatives and closed-orbit conservation identities = exact")


def morse_high_order_profiles():
    """Vary the full disk one-form before taking its curl on a general moving section."""
    u, v, spin, circulation = sp.symbols("u v spin circulation")
    g11, g12, g22, s11, s12, s22 = sp.symbols("g11 g12 g22 s11 s12 s22")
    position = sp.Matrix([u, v])
    quarter_turn = sp.Matrix([[0, -1], [1, 0]])
    rotation = spin * quarter_turn
    gram = sp.Matrix([[g11, g12], [g12, g22]])
    inverse_gram = gram.adjugate()  # det G = 1 in the physical coordinates.
    connection = sp.Matrix([[s11, s12], [s12, s22]]) + circulation * quarter_turn / 2
    velocity = rotation * position

    for order in (4, 5):
        for j in range(order + 2):
            potential = u**(order + 1 - j) * v**j
            displacement = quarter_turn * sp.Matrix([potential.diff(u), potential.diff(v)])
            derivative = displacement.jacobian(position)
            one_form = (gram * derivative * velocity + (connection - gram*rotation) * displacement
                        + derivative.T * connection * position)
            direct_curl = one_form[1].diff(u) - one_form[0].diff(v)
            transported = velocity.dot(sp.Matrix([potential.diff(u), potential.diff(v)]))
            expected = sp.trace(inverse_gram * sp.hessian(transported, (u, v)))
            assert sp.expand(direct_curl - expected) == 0

    # At z=1+s+O(s³), w=s²+O(s³), these six rows give the fourth-order test.
    rows = sp.Matrix([
        [1, 1, 0, 1, 0], [0, 0, 1, 0, 1],
        [0, 1, 0, -1, 0], [0, 0, 1, 0, -1],
        [0, 0, -4, 2, 0], [0, 0, 0, -4, 2],
    ])
    relation = sp.Matrix([[0, 3, 0, 5, 2, 1]])
    assert rows.rank() == 5 and relation * rows == sp.zeros(1, 5)
    print("fourth- and fifth-order profile variation and fourth-order elimination = exact")


if __name__ == "__main__":
    morse_principal_symbol()
    morse_high_order_profiles()
    periodic_orbit_metric_identities()
    cylindrical_metric_inverse()
    mirror_transport_identities()
    quartic_axis_variations()
    binormal_period_identities()
    obstruction, (m, m1, m2, m3, m4), sigma, eta, spin, circulation = planar_obstruction()
    polynomial = sp.Poly(obstruction, sigma)
    cubic = sp.factor(polynomial.nth(3))
    third_derivative = sp.factor(sp.diff(obstruction, m3))
    assert polynomial.degree() == 3 and sp.diff(obstruction, m4) == 0
    assert sp.simplify(cubic + 32 * m * m1 * spin**3 / eta) == 0
    assert sp.simplify(third_derivative - 8 * (m1 + m * spin * sigma) / eta) == 0
    print("coefficient of sigma^3 =", cubic)
    print("coefficient of third arclength derivative of m =", third_derivative)
    general_axis_coefficients()

    area = sp.Symbol("d")
    A, B, X, Y, lam = sp.symbols("A B X Y lambda", real=True)
    g = m**4 / area**2
    F = (obstruction - A - B * m**2 / area**2 - X * (3 * g - sigma**2)
         - Y * (4 * m**3 * m1 / area**2 + 2 * sigma * (circulation * m**2 / area**2 - spin)))
    base = {m: 1, m1: 0, m2: 0, m3: 0, m4: 0, sigma: 1, eta: 1, area: 1,
            spin: sp.Rational(1, 2), circulation: sp.Rational(3, 2)}
    coefficients = [F.diff(x).subs(base) for x in (m, m1, m2, m3, sigma)]
    symbol = sp.expand((lam + 1) * sum(v * lam**k for k, v in enumerate(coefficients[:4])) + coefficients[4])
    real, imag = symbol.subs(lam, 2 * sp.I).as_real_imag()
    root = {X: 0, B: sp.Rational(943, 72), Y: -sp.Rational(347, 72)}
    assert sp.det(sp.Matrix([real, imag]).jacobian((B, Y))) == 72
    assert sp.expand(symbol.subs(root) - (lam**2 + 4) * (72 * lam**2 + 99 * lam + 50) / 18) == 0
    assert sp.simplify(F.subs(base).subs(A, -B - 2 * X - 2 * Y - sp.Rational(5, 4))) == 0
    print("period-pi resonance =", sp.factor(symbol.subs(root)), "unfolding determinant = 72")
