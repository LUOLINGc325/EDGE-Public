"""Check the generic finite-curvature torsion pole against the two physical curl slots."""
import sympy as sp

from common_kernel_algebraic import (
    arclength, e, f, h, lam, m, mixed_drift, monomials, p, p1, p2, t, t1, t2, w, z,
)


def strict_interior(terms, weights, bound, gamma, *, at_zero=False):
    """A linear gap nonnegative at 0,1 and positive at one endpoint is positive inside."""
    for powers, coefficient in terms.items():
        if coefficient.expand() == 0:
            continue
        gap = bound - sum(i*weight for i, weight in zip(powers, weights))
        left, right = gap.subs(gamma, 0), gap.subs(gamma, 1)
        assert left >= 0 and right >= 0 and left + right > 0, (powers, left, right)
        if at_zero:
            assert left > 0, powers


def physical_weights():
    raw, source = mixed_drift()
    c03 = sp.Symbol("c03")
    raw -= 3*(e*f*f-8*lam)*w**3 - 9*c03*e*w*w
    gamma = sp.Symbol("gamma")
    dt = (h*z*w - p*p1 - p*z)/t
    dp = (h*z*w - t*t1 - p*z)/p
    t_chart = {t1: dt, t2: arclength(dt).subs(t1, dt)}
    p_chart = {p1: dp, p2: arclength(dp).subs(p1, dp)}

    # Entries correspond to (fast coordinate, slow coordinate and its first
    # two derivatives, physical shear), with z retained in the coefficients.
    for chart, variables, weights, leading, degree, x_weight in (
        (t_chart, (t, p, p1, p2, w), (1, gamma, 2*gamma, 3*gamma, 1+3*gamma/2),
         -2*p*t**4/z**2, 4+gamma, gamma),
        (p_chart, (p, t, t1, t2, w), (1, gamma, 1+gamma, 2+gamma, 2+gamma/2),
         2*p**5/z**2, 5+0*gamma, 1),
    ):
        at_zero = variables[0] == p
        strict_interior(monomials(raw.xreplace(chart) - leading, variables),
                        weights, degree, gamma, at_zero=at_zero)
        strict_interior(monomials(source.xreplace(chart), variables),
                        weights, degree+x_weight, gamma, at_zero=at_zero)
        # Reintroducing the two pure shear terms and differentiating them
        # uses Xw=e+t/(2z). They are lower order in both open intervals.
        torsion_weight = weights[variables.index(t)]
        gap = degree+x_weight-2*weights[-1]-torsion_weight
        assert gap.subs(gamma, 0) >= 0 and gap.subs(gamma, 1) >= 0
        assert gap.subs(gamma, sp.Rational(1, 2)) > 0

    # At equal order of p,t, retain the entire primitive at degree five.
    # Here w has degree at most 5/2 and its pure cubic was removed above.
    P, T, j, n = sp.symbols("P T j n")
    values = (T, P, T*(j+2*T), T*n-P*(j+2*T)*(j+4*T), w)
    variables = (t, p, p1, p2, w)
    weights = (1, 1, 2, 3, sp.Rational(5, 2))
    leading = 0
    for powers, coefficient in monomials(raw.xreplace(t_chart), variables).items():
        if coefficient.expand() == 0:
            continue
        degree = sum(i*weight for i, weight in zip(powers, weights))
        assert degree <= 5
        if degree == 5:
            leading += coefficient*sp.prod(q**i for q, i in zip(values, powers))
    target = ((j-T)*n-P*j*j+2*P)/z**2
    numerator = sp.cancel(leading-target).as_numer_denom()[0]
    assert sp.rem(numerator, P*P+T*T-1, P).expand() == 0
    for powers, coefficient in monomials(source.xreplace(t_chart), variables).items():
        assert coefficient.expand() == 0 or sum(i*v for i, v in zip(powers, weights)) < 6
    radial_coefficients(raw.xreplace(t_chart))
    null_coefficients(raw.xreplace(t_chart))


def radial_coefficients(raw):
    """Expand the same physical primitive with s=1/sqrt(H), Q=zWs³ and k=s⁴(J'+6zWt)."""
    Z, P, T, j, k, Q, U, V = sp.symbols("Z P T j k Q U V")
    d = P*P + T*T
    layers = {}
    for powers, c in monomials(raw, (z, p, p1, p2, t, w)).items():
        if c.expand() == 0:
            continue
        zi, pi, up, vp, ti, wi = powers
        power_s = 5-pi-2*up-3*vp-ti-3*wi
        assert power_s >= 0
        if power_s <= 2:
            term = c*z**(2+zi-wi)*P**pi*U**up*V**vp*T**ti*(Q/h)**wi
            layers[power_s] = layers.get(power_s, 0)+term
    # Temporarily freeze the scale in the physical derivatives of p.
    # The omitted change of Q from XW starts at s³ after Z=zs².
    u = (P*(Q-P*Z)+T*(j+(2*d+Z)*T))/d
    vt = (T*(Q-P*Z)-P*(j+(2*d+Z)*T))/d
    v = (2*P*Z*u.diff(Z) + u*u.diff(P) + vt*u.diff(T)
         + (k-6*Q*T)*u.diff(j) + 2*P*Q*u.diff(Q))
    centre = {Z: 0, k: 0, Q: 0}
    state = {U: u.subs(centre), V: v.subs(centre)}
    values = [layers[i].subs(Q, 0).subs(state) for i in range(3)]

    def derivative(variable):
        first = layers[0]
        return (first.diff(variable) + first.diff(U)*u.diff(variable) + first.diff(V)*v.diff(variable)
                ).subs(centre).subs(state)

    assert sp.cancel(values[0] - (2*P*d*d-P*j*j/d)) == 0
    assert sp.cancel(values[1] - 2*m*P*j) == 0
    assert sp.cancel(values[2]+z*derivative(Z) - (4*z*P*d-2*z*T*P*j/d-2*m*m*P*d)) == 0
    assert sp.cancel(derivative(k) - (j/d-T)) == 0
    q_term = -(j*j+8*T*d*j+d*(6*P**4+16*P*P*T*T+10*T**4))/d**2
    assert sp.cancel(derivative(Q)-q_term) == 0


def resonant_residue():
    """Check the coefficient of z^0 at s², allowing all four signs of P,T."""
    P, T, W, beta = sp.symbols("P T W beta", nonzero=True)
    A = 2*P*W/T
    m1 = -3*A*T/(2*P)
    n1 = A/(2*P)
    j1 = n1/(2*P)
    t1z = -j1/4
    p1z = -T*t1z/P
    k1z = -W*W/P
    lhs = -2*p1z*m1 + 4*W*m1
    rhs = 3*A*(2*k1z*T/W+t1z) - beta*W*W
    for sign in (-1, 1):
        assert sp.cancel((lhs-rhs).subs(T, sign*P).subs(P**2, sp.Rational(1, 2))
                         - (beta+3)*W**2) == 0


def null_coefficients(raw):
    """Keep Dt/t and D(Dt/t) regular at p/t=±i. Compare the two linear terms."""
    y, u, v, Q, Z = sp.symbols("y u v Q Z")
    y1 = Q/y-Z-u
    dy = Q/y-Z-(1+y*y)*u
    # Terms containing s=1/t at degree two or higher cannot contribute
    # when d=p²+t² is divergent. Z=zs² has the same property.
    y2 = (dy*y1.diff(y) + (2*y-3*y*u)*Q*y1.diff(Q)
          + 2*y*(1-u)*Z*y1.diff(Z) + y*v*y1.diff(u) + 2*y*u*y1)
    layers = {}
    for powers, c in monomials(raw, (z, p, p1, p2, t, w)).items():
        if c.expand() == 0:
            continue
        zi, pi, up, vp, ti, wi = powers
        level = 5-pi-2*up-3*vp-ti-3*wi
        assert level >= 0
        if level <= 1:
            term = c*z**(2+zi-wi)*y**pi*y1**up*y2**vp*(Q/h)**wi
            layers[level] = layers.get(level, 0)+term
    first = layers[0].subs(Z, 0)
    d = 1+y*y
    angular = u**3 + 4*u*u + u*v + 2*u + 3*v - 4
    assert sp.cancel(first.subs(Q, 0)-d*y*(angular+2*d)) == 0
    for remainder in (first.diff(Q).subs(Q, 0)-(6*u-v), layers[1].subs({Z: 0, Q: 0})):
        num = sp.cancel(remainder).as_numer_denom()[0]
        assert sp.rem(num, d, y).expand() == 0

    # At z=infinity on the branch where W and Xd have the same order.
    gamma = sp.Symbol("gamma")
    coef = sp.factor(angular.subs({u: 2*gamma, v: 0})/(1-gamma)+12*gamma)
    assert sp.cancel(coef - (8*gamma**3+4*gamma**2+16*gamma-4)/(1-gamma)) == 0
    assert coef.subs(gamma, sp.Rational(1, 3)) != 0 and coef.subs(gamma, 0) == -4


def equal_order_infinity():
    """Verify the incompatible two coefficients on the cubic-growth branch."""
    T, q = sp.symbols("T q")
    gamma = sp.Rational(1, 3)
    P = q*T
    j = -2*(1+gamma)*T
    n = P*(2*gamma)*j
    y_n = sp.rem(P*4*gamma*n, q*q+1, q).expand()
    coefficient = sp.rem((j-T)*n-P*j*j, q*q+1, q).expand()
    assert y_n == 64*T**3/27
    assert coefficient == -q*y_n/4
    assert sp.rem(-2*P*coefficient, q*q+1, q).expand() == -T*y_n/2


if __name__ == "__main__":
    physical_weights()
    equal_order_infinity()
    resonant_residue()
    print("PASS  both pole orders, radial curl, resonant residue and both null energy-pole coefficients")
