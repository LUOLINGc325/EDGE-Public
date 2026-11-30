"""Exact mixed-curl and pole calculations for algebraically related curvature and torsion."""
from collections import defaultdict

import sympy as sp

from rankone_drift_certificate import variable_curvature_rows


z, p, p1, p2, p3, t, t1, t2, t3, w = sp.symbols("z p p1 p2 p3 t t1 t2 t3 w")
e, f, m, a0, A, lam = sp.symbols("e f m a0 A lam")
h = e*f
H = p*p + t*t + z
J = t*p1 - p*t1 - (2*H - z)*t


def arclength(expr):
    directions = {z: 2*p*z, w: e + t/(2*z), p: p1, p1: p2, p2: p3,
                  t: t1, t1: t2, t2: t3}
    return sp.expand(sum(expr.diff(var)*value for var, value in directions.items()))


def mixed_drift():
    """Transfer a polynomial primitive from the lower curl slot to the mixed slot."""
    labels, _, _, _, _, _, raw_G, raw_psi = variable_curvature_rows()
    symbols = sp.symbols(labels)

    def from_frenet(poly):
        terms = []
        for powers, coefficient in poly.to_dict().items():
            radial = powers[1] - powers[0]
            assert radial % 2 == 0
            terms.append(sp.Rational(str(coefficient))*(4*z)**(radial//2)
                         * sp.prod(q**n for q, n in zip(symbols[2:], powers[2:]) if n))
        return sp.Add(*terms)

    G, psi = from_frenet(raw_G), from_frenet(raw_psi)
    k0 = psi.diff(p2)*p1 + psi.diff(t2)*t1
    remainder = sp.expand(psi - arclength(k0))
    k1 = sp.integrate(remainder.diff(p1), p)
    remainder = sp.expand(remainder - arclength(k1))
    k2 = sp.integrate(remainder.diff(t1).subs(p, 0), t)
    k3 = 2*m*m*z*w**3 + 3*m*m*w/(8*z) - H*w/(2*z) + p*t/(8*z**2)
    primitive = k0 + k1 + k2 + k3
    pi = (3*A*e/2 + 3*a0*e**2/4 - 3*e + (a0 - 4*m)/(4*z)
          + 3*h*w*w/2 + h/(32*z**2) + ((m + t)*(H - z) - m*m*t)/(4*z**2)
          + 3*t/(8*z) - J/(8*z**2))
    lower = arclength(H)/2 - h*z*w
    assert sp.expand(psi - arclength(primitive) - pi - w*lower/z) == 0
    return sp.expand(G + 6*h*primitive), sp.expand(pi)


def monomials(expr, variables):
    coefficients = defaultdict(lambda: sp.S.Zero)
    for term in sp.Add.make_args(expr.expand()):
        powers = tuple(term.as_powers_dict().get(q, 0) for q in variables)
        coefficients[powers] += term/sp.prod(q**k for q, k in zip(variables, powers))
    return coefficients


def initial_form(terms, weights, target, coefficients, endpoints=()):
    """Check every lower bound and evaluate precisely the terms attaining it on the open interval."""
    gamma = sp.Symbol("gamma")
    value = sp.S.Zero
    for powers, scalar in terms.items():
        gap = sp.expand(sum(n*a for n, a in zip(powers, weights)) - target)
        if endpoints:
            assert sp.degree(gap, gamma) in (0, 1, -sp.oo)
            assert all(gap.subs(gamma, endpoint) >= 0 for endpoint in endpoints)
        else:
            assert gap >= 0
        if gap == 0:
            value += scalar*sp.prod(a**n for a, n in zip(coefficients, powers))
    return value


def verify_growing_torsion(G, pi):
    variables = (z, p, p1, p2, t, t1, t2, w)
    weights = (-2, 1, 2, 3, -2, -1, 0, -1)
    b, a, W, mu, Hc = sp.symbols("b a W mu h", nonzero=True)
    leading = (1, a, -a*a, 2*a**3, b, 2*b*a, 2*b*a*a, W)
    g0 = initial_form(monomials(G, variables), weights, -3, leading)
    pi0 = initial_form(monomials(pi, variables), weights, -2, leading)
    coefficient = sp.expand(3*a*g0 + 6*h*pi0)
    coefficient = coefficient.subs(lam, mu + e*f*f/8).subs(f, Hc/e).subs(W, 2*b*b*a/Hc)
    coefficient = sp.expand(coefficient).subs(a*a, Hc*(e + b/2)/(2*b*b))
    coefficient = coefficient.subs(mu, -Hc**2*(2*e + b/4)/(24*b*(e + b/2)))
    assert sp.factor(coefficient - 3*b*Hc*(19*b*b + 38*b*e + 16*e*e)/4) == 0


def verify_zero_curvature(G, pi):
    q, r, r1, r2, W, C, H0, W0, mu = sp.symbols("q r r1 r2 W C H0 W0 mu")
    gamma = sp.Symbol("gamma")
    variables = (z, p, p1, p2, r, r1, r2, W)
    chart = {t: q*p + r, t1: q*p1 + r1, t2: q*p2 + r2, w: (W - q/4)/z}

    def on_null_chart(expr):
        poly = sp.rem(expr.xreplace(chart).expand(), q*q + 1, q)
        return monomials(poly, variables)

    def zero_mod_i(expr):
        numerator, denominator = sp.cancel(expr).as_numer_denom()
        return sp.rem(numerator, q*q + 1, q) == 0 and sp.rem(denominator, q*q + 1, q) != 0

    g_terms, pi_terms = on_null_chart(G), on_null_chart(pi)
    r0 = -h/(2*gamma)
    leading = (C, gamma/2, -gamma/2, gamma, r0, 2*r0, 2*r0, W0)
    expected = h*q*(gamma - 2)*(gamma - 1)*(gamma + 1)**2/(2*C**2)
    for w_order, interval in ((gamma, (1, 3)), (3, (3, 5))):
        weights = (gamma, -1, -2, -3, 2, 1, 0, w_order)
        g0 = initial_form(g_terms, weights, -2*gamma - 2, leading, interval)
        initial_form(pi_terms, weights, -2*gamma - 1, leading, interval)
        assert zero_mod_i((-2*gamma - 2)*g0 - expected)

    # The sole remaining large exponent with H(0) nonzero is 5.
    r0 = H0/(5*q)
    leading = (C, sp.Rational(5, 2), -sp.Rational(5, 2), 5, r0, r0, 0, -r0/6)
    weights = (5, -1, -2, -3, 1, 0, -1, 2)
    g0 = initial_form(g_terms, weights, -13, leading)
    initial_form(pi_terms, weights, -11, leading)
    expected = 91*H0*mu/(4*C**3*q)
    assert zero_mod_i((-13*g0 - expected).subs({lam: mu + e*f*f/8, C: mu*q/40}))


def verify_quartic():
    """Substitute the two meromorphic first integrals into the original torsion drift."""
    s, a, alpha, m = sp.symbols("s a alpha m")
    h, e, mu = sp.symbols("h e mu", nonzero=True)
    z = a - s*s/(4*e*h)
    energy = a + 16*e*e*a*a
    H = energy + s
    speed_squared = 4*e*h*z*(z - s) - h*h/4
    p_over_speed = z.diff(s)/(2*z)
    t = -4*e*a - s/(8*e*z)
    w_squared = (speed_squared/(4*h*h*z*z)).cancel()
    assert sp.cancel(h*z*w_squared.diff(s) - e - t/(2*z)) == 0
    assert sp.cancel(p_over_speed**2*speed_squared + t*t + z - H) == 0
    p_prime = p_over_speed.diff(s)*speed_squared + p_over_speed*speed_squared.diff(s)/2
    J = sp.cancel(t*p_prime - p_over_speed*speed_squared*t.diff(s) - (2*H - z)*t)
    jstar = sp.cancel(J.diff(s) + 3*t - 3*h*p_over_speed/2)
    assert sp.cancel(jstar - (1 - 48*a*e**2)/(8*e)) == 0
    rhs = (3*mu*(1/(4*z) + 4*z*w_squared) + 4*alpha*z
           + 2*e*h*z*t + h*(H - m*m)/4)
    expected = (12*mu*e/h + 4*alpha - 8*e*e*h*a)*z - 12*mu*e*s/h + h*(energy - m*m)/4
    assert sp.cancel(rhs - expected) == 0
    assert sp.degree(speed_squared.diff(s), s) == 3 and sp.degree(expected, s) <= 2
    assert sp.expand(expected).coeff(s) == -12*mu*e/h


def verify_shear_graph():
    """Recover the cubic coefficient of J and check the last algebraic shear identity."""
    z, v, e, k, ell = sp.symbols("z v e k ell", nonzero=True)
    A1 = sp.Function("A1")(z)
    b, A2 = -2*e*z, 1 + A1**2
    p0, H0 = -b*A1/A2, z + b*b/A2
    p = p0 + v/sp.sqrt(A2)
    t = A1*p + b
    H = v*v + H0
    assert sp.simplify(p*p + t*t + z - H) == 0
    # At highest degree, X raises a coefficient by (2z/sqrt(A2)) times its z derivative.
    cubic = -2*z*A1.diff(z)/A2**sp.Rational(3, 2) - 2*A1/sp.sqrt(A2)
    F = A1/sp.sqrt(A2)
    assert sp.simplify(cubic + 2*(F + z*F.diff(z))) == 0
    F = k + ell/z
    G1 = sp.sqrt(1 - F*F)
    assert sp.simplify(G1.diff(z)/(4*ell) - F/(4*z*z*G1)) == 0
    H0 = z + 4*e*e*z*z*(1 - F*F)
    assert sp.expand(H0.diff(z) - (1 - 8*e*e*k*ell + 8*e*e*(1 - k*k)*z)) == 0
    assert sp.discriminant(sp.expand(z*z*(1 - F*F)), z) == 4*ell**2


def verify_bounded_residues():
    """Extract the two exact differentials' residues directly in z=-1/v^2."""
    v, W, mu, h = sp.symbols("v W mu h", nonzero=True)
    T, alpha, c, H1, w3 = sp.symbols("T alpha c H1 w3")
    e = h*W**2
    B, T1 = h*W, -3*h*W*T
    z, w, H = -1/v**2, W + e*v, 2*B/v
    t, p = T + T1*v, -1/v - B
    D0 = 12*mu*W**2 + 4*alpha + 2*e*h*T
    ds_dv = 1 - B*v
    rhs = 3*mu*(1/(4*z) + 4*z*w*w) + 4*alpha*z + 2*e*h*z*t + h*(H - m*m)/4
    dL = sp.expand(rhs*ds_dv).coeff(v, -1)
    dJ = sp.expand((D0/v - 6*h*z*w*t + 3*h*p/2 + c*H)*ds_dv).coeff(v, -1)
    target = (12*mu*e - 4*h*alpha - h**2/2)/(8*e*h*h)
    assert sp.expand(dL - W*(-12*mu*e + 4*h*alpha + 8*e*h*h*T + h*h/2)) == 0
    assert sp.expand(dJ - (12*mu*e/h + 4*alpha - 16*e*h*T - 3*h/2 + 2*c*h*W)) == 0
    assert sp.cancel(dJ.subs(T, target)/(2*h) - (c*W - 6*mu*e/h**2 + 6*alpha/h - sp.Rational(1, 4))) == 0
    w = W + e*v - e*B*v**2/2 + w3*v**3
    H = 2*B/v + H1
    energy = sp.expand(H + z*(h*w*w/e - 1) + h/(16*e*z))
    assert all(energy.coeff(v, order) == 0 for order in (-2, -1))
    assert energy.coeff(v, 0) == H1
    intercept = sp.expand(z + (H - energy)**2/(4*e*h))
    assert all(intercept.coeff(v, order) == 0 for order in (-2, -1))


def verify_regular_torsion_pole(mixed, lower):
    """Compute the highest coefficients when z is a unit and t has a pole."""
    ratio = sp.Symbol("ratio")
    rows = [sp.Poly(row.subs(w, ratio*t), t) for row in (mixed, lower)]
    assert [row.degree() for row in rows] == [4, 3]
    assert rows[0].LC() == -2*p/z**2 and rows[1].LC() == 1/(2*z**2)
    residue_derivative = -p**2*sp.diff(p/z**2, p) + 2*z*p*sp.diff(p/z**2, z)
    assert sp.expand(residue_derivative + 5*p**2/z**2) == 0


if __name__ == "__main__":
    mixed, lower = mixed_drift()
    verify_growing_torsion(mixed, lower)
    verify_zero_curvature(mixed, lower)
    verify_quartic()
    verify_shear_graph()
    verify_bounded_residues()
    verify_regular_torsion_pole(mixed, lower)
    print("Verified the mixed curl, Puiseux weights, quartic contradiction, transverse residues and invariant-pole coefficients.")
