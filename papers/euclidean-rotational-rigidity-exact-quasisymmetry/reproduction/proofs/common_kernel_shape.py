"""Exact arclength-speed constraints for a prescribed common-kernel curvature--torsion graph."""
from dataclasses import dataclass
from math import factorial

from flint import fmpq, fmpq_mpoly_ctx, fmpq_series
import sympy as sp


@dataclass(frozen=True)
class Profile:
    e: fmpq
    h: fmpq
    lam: fmpq
    alpha: fmpq
    m: fmpq
    offset: fmpq


chart = fmpq_mpoly_ctx.get(("x", "p", "inverse_p", "y"))
x, p, inverse_p, y = chart.gens()
unit = chart.constant(1)
reciprocal = p*inverse_p - 1
speed, acceleration = sp.symbols("p y")


def speed_rows(z0, jets, profile):
    """Evaluate R through its third prolongation from six logarithmic derivatives of t."""
    z0 = fmpq(z0)
    if not z0 or not profile.h or not profile.lam or len(jets) != 7:
        raise ValueError("Expected nonzero z, h, lambda and t through its sixth logarithmic derivative.")

    def cut(poly):
        reduced = poly % reciprocal
        return chart.from_dict({ex: co for ex, co in reduced.to_dict().items() if ex[0] <= 6})

    def series(values):
        return sum((fmpq(value)*x**i/factorial(i) for i, value in enumerate(values)), chart.constant(0))

    Z = z0*series([1]*7)
    inv_z = series([(-1)**i for i in range(7)])/z0
    t = series(jets)
    theta = cut(t*t)
    D = Z + theta.derivative(0)
    U = theta.derivative(0) - theta.derivative(0).derivative(0)
    V = profile.h*(profile.e*Z + t/2)
    dy = cut(y + U + inverse_p**2*(V - y*y - D*y)/2)

    def along(poly):
        return cut(poly.derivative(0) + y*inverse_p*poly.derivative(1)/2
                   - y*inverse_p**3*poly.derivative(2)/2 + dy*poly.derivative(3))

    def ds(poly):
        return cut(2*p*along(poly))

    H = p*p + theta + Z
    J = cut(t*y - 2*(t + t.derivative(0))*p*p - (2*theta + Z)*t)
    drift = cut(ds(J) + 6*t*p*(y + D) - 3*profile.h*p/2 - profile.offset*H)
    rhs = cut(3*profile.lam*inv_z*(unit/4 + 4*p*p*(y + D)**2/profile.h**2)
              + 4*profile.alpha*Z + 2*profile.e*profile.h*Z*t + profile.h*(H - profile.m**2)/4)
    row = cut(p*p*(ds(drift) - rhs))
    rows = []
    for order in range(4):
        terms = {}
        for (degree, power, inverse, angular), coeff in row.to_dict().items():
            if degree:
                continue
            assert not inverse and power <= 6 + 2*order and angular <= 3 + order
            terms[power, angular] = sp.Rational(str(coeff))
        rows.append(sp.Poly.from_dict(terms, (speed, acceleration), domain=sp.QQ))
        if order < 3:
            row = cut(2*p*p*along(row))
    return rows


def speed_polynomial(rows):
    """Return a necessary signed-speed polynomial. Zero signals a degenerate input jet."""
    first, second, third, fourth = (row.as_expr() for row in rows)

    def nonzero_speeds(poly):
        while poly and poly.eval(0) == 0:
            poly = poly.exquo(sp.Poly(speed, speed, domain=sp.QQ))
        return poly.monic() if poly else poly

    if not first.has(acceleration):
        return nonzero_speeds(sp.Poly(first, speed, domain=sp.QQ))
    common = sp.Poly(0, speed, domain=sp.QQ)
    for constant in range(7):
        comparison = second + constant*third + constant**2*fourth
        value = sp.Poly(sp.resultant(first, comparison, acceleration), speed, domain=sp.QQ)
        if value:
            common = nonzero_speeds(sp.gcd(common, value))
            if common.degree() == 0:
                break
    return common


def sample_axis_series(initial, profile, *, logarithmic_curvature=False):
    """Integrate both physical drifts in arclength or in log(z) through sixth Taylor order."""
    z, p, t, w, J, nu = state = [fmpq_series([fmpq(value)], prec=7) for value in initial]
    for degree in range(6):
        d = p*p + t*t
        H = z + d
        energy = profile.h*z*w - p*z
        rotation = J + (2*H - z)*t
        ps = (p*energy + t*rotation)/d
        ts = (t*energy - p*rotation)/d
        zs = 2*p*z
        ws = profile.e + t/(2*z)
        right = (3*profile.lam*(1/(4*z) + 4*z*w*w) + 4*profile.alpha*z
                 + 2*profile.e*profile.h*z*t + profile.h*(H - profile.m**2)/4)
        product_prime = 4*(zs*w*t + z*ws*t + z*w*ts)
        ns = right - 3*profile.h*(product_prime - ps)/2 + profile.offset*2*profile.h*z*w
        for component, derivative in zip(state, (zs, ps, ts, ws, nu, ns)):
            if logarithmic_curvature:
                derivative = derivative/(2*p)
            component[degree + 1] = derivative[degree]/(degree + 1)
    return state


def sample_jet(initial, profile):
    t = sample_axis_series(initial, profile, logarithmic_curvature=True)[2]
    return [t[i]*factorial(i) for i in range(7)]


def verify_infinity_coefficients():
    """Derive the three coefficients at infinite signed speed directly from the drift."""
    Z, P, Y = sp.symbols("z P Y")
    h, mass, amp, lam, alpha, offset = sp.symbols("h m e lam alpha offset")
    tj = sp.symbols("t0:5")
    t = tj[0]

    def base(expr):
        return sp.expand(Z*expr.diff(Z) + sum(tj[i + 1]*expr.diff(tj[i]) for i in range(4)))

    theta = t*t
    D = Z + base(theta)
    U = base(theta) - base(base(theta))
    V = h*(amp*Z + t/2)
    dy = Y + U + (V - Y*Y - D*Y)/(2*P**2)

    def ds(expr):
        return sp.expand(2*P*base(expr) + Y*expr.diff(P) + 2*P*dy*expr.diff(Y))

    energy = P*P + theta + Z
    J = t*Y - 2*(t + tj[1])*P*P - (2*theta + Z)*t
    drift = ds(J) + 6*t*P*(Y + D) - 3*h*P/2 - offset*energy
    rhs = (3*lam*(1/sp.Integer(4) + 4*P**2*(Y + D)**2/h**2)/Z
           + 4*alpha*Z + 2*amp*h*Z*t + h*(energy - mass**2)/4)
    row = sp.Poly(sp.expand(P**2*(ds(drift) - rhs)), P, Y)
    assert (row.degree(P), row.degree(Y), row.total_degree()) == (6, 3, 6)
    assert row.coeff_monomial(Y**3) == 3*t and not row.as_expr().has(tj[4])
    assert sp.expand(row.as_expr().subs(P, 0) - t*(V - Y**2 - D*Y)*(-3*Y - D)) == 0

    def at_infinity(degree, slope, intercept):
        return sp.expand(sum(co*sp.binomial(j, k)*slope**k*intercept**(j-k)
                             for (i, j), co in row.terms() for k in range(j + 1)
                             if i + k == degree + 2))

    a, b, c, ell, log_z, gamma, j = sp.symbols("a b c ell log_z gamma j")
    linear = gamma*Z
    assert sp.expand(at_infinity(4, linear, 0) + 8*(tj[2] + tj[3]) + 12*lam*gamma**2*Z/h**2) == 0
    shape = a/Z + b + c*Z + ell*log_z
    jet = {}
    for variable in tj:
        jet[variable] = shape
        shape = sp.expand(Z*shape.diff(Z) + shape.diff(log_z))
    intercept = -base(theta) - linear**2 + j*Z
    degree_three = at_infinity(3, linear, intercept).subs(jet).subs(c, -3*lam*gamma**2/(4*h**2))
    expected = (Z*gamma*(8*(ell*log_z + b - ell) - 24*(j + 1)*lam/h**2)
                + 36*lam*gamma**3*Z**2/h**2)
    assert sp.expand(degree_three - expected) == 0
    degree_two = sp.expand(at_infinity(2, 0, -base(theta) + j*Z).subs(jet).subs(c, 0))
    constant_power = degree_two.coeff(Z, 0)
    assert sp.expand(constant_power - (8*ell**3*log_z + 8*b*ell**2 - h/4)) == 0


def verify_curve_differentials():
    """Check the isotropic-pole coefficient and the exact differential obstruction."""
    q, H0, lam, scale, gamma = sp.symbols("q H0 lam scale gamma", nonzero=True)
    leading_W = H0/(2*q*gamma*(2 - gamma))
    leading_balance = (2*(gamma - 1)*H0/q - 3*lam*(-2*q)*leading_W/scale).subs(gamma, 5)
    assert sp.simplify(leading_balance.subs(scale, lam*q/40)) == 0
    assert sp.rem((5*q/2)**5*lam*q/40, q*q + 1, q) == -625*lam/256

    Z, v, a, b, f, Y = sp.symbols("z v a b f Y", nonzero=True)
    factor = (2*a + b*Z**2)/(2*Z*(a + b*Z**2))
    v_z = b*Z/(2*v**3)
    Y_z = -factor*(Y - 1/f - 1/(16*Z**2))

    def on_curve(expr):
        num, den = sp.cancel(expr).as_numer_denom()
        return sp.rem(num, v**4 - a - b*Z**2, v) == 0 and sp.rem(den, v**4 - a - b*Z**2, v) != 0

    potential = (Z/v)*(Y - 1/f - 1/(16*Z**2))
    total = potential.diff(Z) + v_z*potential.diff(v) + Y_z*potential.diff(Y)
    assert on_curve(total - 1/(8*Z**2*v))
    exact = v**3/Z
    assert on_curve(exact.diff(Z) + v_z*exact.diff(v) - b/(2*v) + a/(Z**2*v))


def verify_rational_laws():
    """Check the Laurent coefficients in both possible rational laws at infinite curvature."""
    eps, B, b, a, h, e, w0, offset = sp.symbols("eps B b a h e w0 offset", nonzero=True)
    z0, p1 = sp.symbols("z0 p1")
    z = -eps**-2 + B/eps + z0
    p = -1/eps - B/2 + p1*eps
    t = b - a*eps**2
    w = w0 + e*eps
    H = sp.expand(p*p + t*t + z)
    assert sp.expand(2*p*z - z.diff(eps)).coeff(eps, -2) == 0
    J = sp.expand(t*p.diff(eps) - p*t.diff(eps) - (2*H - z)*t)
    assert J.coeff(eps, -2) == 0 and J.coeff(eps, -1) == -3*B*b
    L = sp.expand(J.diff(eps) + 6*h*z*w*t - 3*h*p/2 - offset*H)
    assert sp.expand((L.diff(eps).expand().coeff(eps, -3) - 6*B*b).subs(B, h*w0)) == 0
    I = sp.expand(z*(w*w - e/h) + H*e/h)
    assert sp.expand(I.coeff(eps, -1).subs({B: h*w0, w0**2: e/h}, simultaneous=True)) == 0
    assert I.coeff(eps, -2).subs(w0**2, e/h) == 0

    scale, H0, H1, c1 = sp.symbols("scale H0 H1 c1")
    z = scale/eps
    p = -1/(2*eps)
    H = H0 + H1*eps
    uJ = sp.expand(-H.diff(eps)/2 + (H - z)*(p.diff(eps) + z - 2*H)/p + 2*H*p)
    assert uJ.coeff(eps, -2) == scale
    Z, P = sp.symbols("z p", nonzero=True)
    H = P**2 + (a/Z + b + c1*Z)**2 + Z
    Q = P**2 + (a/Z + b)**2
    assert sp.expand(Q - (H - Z - 2*c1*Z*(a/Z + b) - c1**2*Z**2)) == 0
    assert sp.expand(4*Z**2*(b**2 - (a/Z + b)**2) + 8*a*b*Z + 4*a**2) == 0


def verify_curvature_laws():
    """Check pole comparisons in the double cover x = sqrt(z) and the original drift expansion."""
    s, h, e, offset = sp.symbols("s h e offset")
    p, t, z = (sp.Function(name)(s) for name in ("p", "t", "z"))
    H = p**2 + t**2 + z
    J = t*p.diff(s) - p*t.diff(s) - (2*H - z)*t
    isotropic = -H.diff(s)/2 + (H - z)*(p.diff(s) + z - 2*H)/p + 2*H*p
    assert sp.expand((t*J - p*isotropic).subs(z.diff(s), 2*p*z)) == 0
    no_cubic = (t*p.diff(s, 2) - p*t.diff(s, 2) + 2*p*(t*p.diff(s) - p*t.diff(s))
                + 4*p*z*t - z*t.diff(s) - 3*h*p/2)
    difference = J.diff(s) + 3*t*H.diff(s) - 3*h*p/2 - no_cubic
    assert sp.expand(difference.subs(z.diff(s), 2*p*z)) == 0

    x, A, B, C, D, F = sp.symbols("x A B C D F", nonzero=True)
    h0, h1, h2, h3 = sp.symbols("h0 h1 h2 h3")
    t = A/x**2 + B/x + C + D*x + F*x**2
    K1 = 2*(A*D + B*C)
    Y = -(A**2/x**4 + 2*A*B/x**3 + (2*A*C + B**2)/x**2 + K1/x)
    energy = sp.expand(Y + t*t + x*x)
    assert sp.Poly(energy, x).degree() == 4
    H = h0 + h1*x + h2*x*x + h3*x**3 + F**2*x**4

    def shear(Y, H, t):
        return sp.expand(2*Y*(H.diff(x, 2) - H.diff(x)/x) + Y.diff(x)*H.diff(x)
                         - 4*e*h - 2*h*t/x**2)

    eq = shear(Y, H, t)
    assert sp.expand(eq.coeff(x, 1) + 12*F*F*K1) == 0
    assert eq.coeff(x, -5) == 6*A**2*h1
    assert sp.expand(eq.coeff(x, -4).subs(h1, 0) - (8*A*A*h2 - 2*h*A)) == 0
    assert sp.expand(eq.coeff(x, -3).subs({h1: 0, h: 4*A*h2}) - (6*A*A*h3 + 4*A*B*h2)) == 0
    reduced = sp.expand((6*A*A*energy.coeff(x, 3) + 4*A*B*energy.coeff(x, 2))
                        .subs({D: -B*C/A, F: C*C/A}))
    assert sp.expand(reduced - 4*A*B*(1 + B**2*C**2/A**2 - C**3/A)) == 0
    quadratic = (2*A*C + B*B)*x*x + 2*A*B*x + A*A
    assert sp.discriminant(quadratic, x) == -8*A**3*C

    eps, beta, eta, w0 = sp.symbols("eps beta eta w0", nonzero=True)
    z = -eps**-2 + beta/eps
    p = -eps**-1 - beta/2
    t = C + B*eta*eps
    H = p*p + t*t + z
    J = sp.expand(t*p.diff(eps) - p*t.diff(eps) - (2*H - z)*t)
    assert J.coeff(eps, -1) == -3*beta*C + B*eta
    L = J.diff(eps) + 6*h*z*(w0 + e*eps)*t - 3*h*p/2 - offset*H
    third = L.diff(eps).expand().coeff(eps, -3).subs(w0, beta/h)
    assert sp.expand(third - 6*beta*C - 2*B*eta) == 0
    k, const = sp.symbols("k const", nonzero=True)
    H = k*x + const
    t = C + B/x + A/x**2
    eq = shear(H - x*x - t*t, H, t)
    assert eq.coeff(x, -5) == 6*k*A*A
    assert sp.expand(eq.coeff(x, -2).subs(A, 0) - 2*C*(3*k*B - h)) == 0
    assert sp.expand(eq.coeff(x, -3).subs(A, 0) - 2*B*(2*k*B - h)) == 0


def verify_high_curvature_branches():
    """Derive the first fractional exponent and the regular system at bounded torsion."""
    v, b, A, delta, e, h, lam = sp.symbols("v b A delta e h lam", nonzero=True)
    W0 = (e + b/2)/A
    profile_h = 2*b**2*A**2/(e + b/2)
    profile_lam = -h*b*(2*e + b/4)/(12*W0**2)
    matrix = sp.Matrix([[4*b*b, -2*h, 2*b*A*(4 - delta)],
                        [W0, A*(1 - delta), -sp.Rational(1, 2)],
                        [0, 24*lam*W0, 2*e*h + h*b/2]])
    determinant = sp.factor(matrix.det().subs(lam, profile_lam).subs(h, profile_h))
    predicted = -2*(b*b + 16*e*b + 16*e*e)/(b*(b + 2*e))
    assert sp.degree(determinant, delta) == 1 and sp.cancel(determinant.subs(delta, predicted)) == 0
    assert sp.cancel(predicted - 2 + 4*(b + e)*(b + 8*e)/(b*(b + 2*e))) == 0

    P, K, w, t, j, ell, c, m, alpha = sp.symbols("P K w t j ell c m alpha")
    Kv = (K - 2*h*w/P)/v
    wv = -(e + t*v*v/2)/P
    tv = (j + (2*K - h*w/P)*t)/(v*K - 1)
    Pv = (K + v*Kv - 2*v*t*t - 2*v*v*t*tv)/(2*P)
    jv = (j + 6*h*w*t/P - v*(ell + 3*h*P/2 + c*K)/P)/v
    ellv = (ell - (12*lam*w*w + 4*alpha + 2*e*h*t + h*K*v/4
                   - h*m*m*v*v/4 + 3*lam*v**4/4)/P)/v
    # The arclength derivative of v is -P and P^2 = vK-1-v^2t^2.
    def ds(expr):
        return -P*(expr.diff(v) + sum(expr.diff(q)*dq for q, dq in
                  ((P, Pv), (K, Kv), (w, wv), (t, tv), (j, jv), (ell, ellv))))
    def vanishes(expr):
        num, den = sp.cancel(expr).as_numer_denom()
        rel = P*P - v*K + 1 + v*v*t*t
        return sp.rem(num, rel, P) == 0 and sp.rem(den, rel, P) != 0
    p, z, H, J, L = P/v, 1/v**2, K/v, j/v, ell/v
    assert vanishes(ds(H) - 2*h*z*w) and vanishes(ds(w) - e - t/(2*z))
    assert vanishes(t*ds(p) - p*ds(t) - (2*H - z)*t - J)
    assert vanishes(ds(J) + 6*h*z*w*t - 3*h*p/2 - c*H - L)
    rhs = 3*lam*(1/(4*z) + 4*z*w*w) + 4*alpha*z + 2*e*h*z*t + h*(H - m*m)/4
    assert vanishes(ds(L) - rhs)
    state = (w, t, K, j, ell)
    center = sp.Matrix([sp.cancel(v*f).subs(v, 0) for f in (wv, tv, Kv, jv, ellv)])
    jacobian = center.jacobian(state)
    assert jacobian.is_lower and list(jacobian.diagonal()) == [0, 0, 1, 1, 1]


def verify():
    verify_infinity_coefficients()
    verify_curve_differentials()
    verify_rational_laws()
    verify_curvature_laws()
    verify_high_curvature_branches()
    profile = Profile(fmpq(1), fmpq(2), fmpq(-1), fmpq(2), fmpq(1, 2), fmpq(1, 3))
    initial = (2, 1, 1, 1, 0, 2)
    jets = sample_jet(initial, profile)
    expected = ("1", "-1", "-5/8", "1475/96", "-70715/384", "2116735/768", "-483456031/9216")
    assert jets == [fmpq(value) for value in expected]
    rows = speed_rows(initial[0], jets, profile)
    assert all(row.as_expr().subs({speed: 1, acceleration: 4}) == 0 for row in rows)
    first, second, _, fourth = (row.as_expr() for row in rows)
    speed_constraints = []
    for companion, degree in ((second, 28), (fourth, 44)):
        result = sp.Poly(sp.resultant(first, companion, acceleration), speed, domain=sp.QQ)
        result = result.exquo(sp.Poly(speed**4, speed, domain=sp.QQ))
        assert result.degree() == degree and result.eval(0) != 0
        speed_constraints.append(result)
    assert sp.gcd(*speed_constraints).monic().as_expr() == speed - 1
    local = [sp.Poly(expr.subs(speed, 1), acceleration, domain=sp.QQ) for expr in (first, second)]
    assert [row.degree() for row in local] == [3, 4]
    assert sp.gcd(*local).monic().as_expr() == acceleration - 4
    assert speed_polynomial(rows).as_expr() == speed - 1
    jets[-1] += 1
    assert speed_polynomial(speed_rows(initial[0], jets, profile)).as_expr() == 1
    print("Verified the cubic drift, signed speed constraints, elliptic differential and rational laws of curvature and curvature squared.")


if __name__ == "__main__":
    verify()
