"""Recompute the common-kernel intermediate limit from both physical curl slots."""
import sympy as sp

from common_kernel_algebraic import e, f, h, lam
from common_kernel_angular_infinity import physical_angular_layers


def check_transport():
    P, V, Z, B, j, n, eps, delta, tail = sp.symbols("P V Z B j n eps delta tail")
    D = P**2-V**2
    C = B-eps*delta*P
    angular = j+eps*(2*D+delta*Z)*V
    dp = (P*Z*C-V*angular)/D
    dv = (V*Z*C-P*angular)/D
    dz = 2*eps*P*Z
    dj = n-6*eps*Z*B*V+tail
    derivatives = {P: dp, V: dv, Z: dz, j: dj}

    def along(value):
        return sum(value.diff(var)*velocity for var, velocity in derivatives.items())

    K = Z*(j+2*eps*D*V)
    assert sp.cancel(along(D)-2*Z*C) == 0
    assert sp.cancel(V*dp-P*dv-angular) == 0
    assert sp.cancel(along(K)/Z-n-tail+8*eps**2*delta*Z*P*V) == 0
    assert sp.cancel(D*along(P+V)/(P+V)-Z*C+K/Z+eps*delta*Z*V) == 0


def check_scaled_drifts():
    """Scale the independent curvature, shear and torque drifts in physical units."""
    r, z0, eps, P, V, Z, B, n, D = sp.symbols("r z0 eps P V Z B n D")
    A, c, m, ls = sp.symbols("A c m ls")
    delta, s, g = z0/r**2, 1/r, 1/z0
    W0 = r**3/(z0*eps)
    a = 12*ls/h**2
    for q in (sp.I, -sp.I):
        z, p, t, W = z0*Z, r*P, -q*r*V, W0*B
        H = r*r*D+z
        J_unit, L_unit = -q*z0*W0, -q*(z0*W0)**2/r**2
        Xz, XH, XW = 2*p*z, 2*z*W, e*h+h*t/(2*z)
        XJ = L_unit*n-6*z*W*t+3*h*p/2+c*H
        XL = a*z*W**2+4*A*z+2*e*h*z*t+h*(H-m*m)/4+3*ls/(4*z)
        Rj = q*eps**2*(3*h*s**3*P/2+c*s**2*(D+delta*Z))
        Rn = q*eps**3*(4*A*delta*Z*s**3-2*q*e*h*delta*Z*V*s**2
                       +h*(D+delta*Z)*s**3/4-h*m*m*s**5/4+3*ls*g*s**5/(4*Z))
        assert sp.cancel((eps/r)*Xz/z0-2*eps*P*Z) == 0
        assert sp.cancel((eps/r)*(XH-Xz)/r**2-2*Z*(B-eps*delta*P)) == 0
        assert sp.cancel((eps/r)*XW/W0-eps**2*(e*h*delta*s**2-q*h*s**3*V/(2*Z))) == 0
        assert sp.cancel((eps/r)*XJ/J_unit-n+6*eps*Z*B*V-Rj) == 0
        assert sp.cancel((eps/r)*XL/L_unit-(q*a*r/z0)*eps*Z*B**2-Rn) == 0


def check_mixed_limit():
    D, P, T, J, N, Q = sp.symbols("D P T J N Q")
    alpha, E, x, U, Z, B, j, n = sp.symbols("alpha E x U Z B j n")
    eps = E*alpha**2
    pp = (U+x/(alpha*U))/2
    vv = (U-x/(alpha*U))/2
    Y = E*x*x/(2*U)
    expected = (-x*(j+Y)*n+(Z+Y)*j**2-8*Z*Y*j-Z**3-Y*Z**2+4*Z*Y**2)/(Z**2*x**2)
    primitive, source = physical_angular_layers()
    for q in (sp.I, -sp.I):
        change = {D: x/alpha, P: pp, T: -q*vv, J: -q*j/eps,
                  N: -q*alpha*n/eps**2, Q: Z*B/eps}
        assert sp.cancel(pp**2+change[T]**2-change[D]) == 0
        for rows, factor in ((primitive, eps**3/(Z**2*alpha**2)),
                             (source, 6*h*eps**4/(Z**2*alpha**3))):
            for key, row in rows.items():
                value = sp.cancel(factor*row.subs(change, simultaneous=True))
                # All coefficients are bounded on compact subintervals of x>0.
                # Every other layer carries a positive power of 1/r, 1/z or z/r².
                assert not sp.denom(value).has(alpha, E), key
                if key == (0, 0, 0):
                    limit = value.subs({alpha: 0, B: 1})
                    target = expected if rows is primitive else 0
                    assert sp.cancel(limit-target) == 0
                else:
                    assert all(index >= 0 for index in key) and sum(key) > 0

        # Restore the derivative of the two pure shear monomials, using XW from the drift.
        r, z0, rho2, k, s = sp.symbols("r z0 rho2 k s", nonzero=True)
        lam_star = lam-e*f**2/8
        a = 12*lam_star/h**2
        rho3 = -24*lam_star/h**3
        W = r**3*B/(z0*eps)
        dW = e*h-q*h*r*vv/(2*z0*Z)
        restored = (3*rho3*W**2+2*rho2*W)*dW*z0**2*eps**4/r**6
        # k=q*a*r/z0, s=1/r. This substitution keeps both small parameters independent.
        scaled = sp.cancel((restored/alpha**3).subs(z0, q*a*r/k).subs(r, 1/s))
        assert not sp.denom(scaled).has(alpha, s)
        assert sp.cancel(scaled.subs({alpha: 0, s: 0, B: 1})+3*k*E**2*x/(2*U*Z)) == 0


def check_infinity():
    y, F, G = sp.symbols("y F G")
    bracket = -2*G*(F+3*y)+(1+y)*(F+2*y)**2-8*y*(F+2*y)-1-y+4*y**2
    assert bracket.subs({y: 1, F: -1, G: -2}) == 4
    assert bracket.subs({y: sp.Rational(3, 2), F: 0, G: 0}) == -7
    # When Z grows as Cx the energy has the additional contribution -12 C/x.
    assert 2*4+3*(-8) == 2*(-8)


def check_local_obstruction():
    # Rescale x by sqrt(E), so E=1 and N is divided by the same square root.
    ring, x, n, k = sp.ring("x,n,k", sp.QQ)
    order = 6

    def product(*factors):
        value = ring.one
        for factor in factors:
            value = ring.from_dict({m: c for m, c in (value*factor).terms() if m[0] <= order})
        return value

    def coefficient(value, degree):
        return ring.from_dict({(0, a, b): c for (i, a, b), c in value.terms() if i == degree})

    K = 1+n*x/2+k*x**2/8
    Z = inv_z = inv_u = ring.one
    for i in range(1, order+1):
        if i >= 2:
            Z += coefficient(inv_u, i-2)*x**i/(2*i)
        inv_z -= coefficient(product(Z, inv_z), i)*x**i
        inv_u += coefficient(product(inv_u, product(K, inv_z, inv_z)-1), i)*x**i/(2*i)
    assert product(Z, inv_z) == 1
    Y = product(x*x/2, inv_u)
    j = product(K, inv_z)+2*Y
    numerator = (-2*product(x, n/2+k*x/4, j+Y)+product(Z+Y, j, j)
                 -8*product(Z, Y, j)-product(Z, Z, Z)-product(Y, Z, Z)+4*product(Z, Y, Y))
    energy = product(numerator, inv_z, inv_z)+3*k*product(x, x, inv_z)/2
    # A constant energy times x² has zero coefficients at orders three through six.
    rows = [coefficient(energy, i).as_expr() for i in range(3, order+1)]
    _, n, k = ring.symbols
    expected = [-n*(3*k+32)/12, -(3*k**2+73*k+17*n**2-12)/64,
                -n*(39*k+3*n**2-740)/480,
                (639*k**2+306*k*n**2+34470*k+69*n**4+26950*n**2+3240)/55296]
    assert all(sp.expand(row-target) == 0 for row, target in zip(rows, expected))
    assert list(sp.groebner(rows, n, k)) == [1]


if __name__ == "__main__":
    check_scaled_drifts()
    check_transport()
    check_mixed_limit()
    check_infinity()
    check_local_obstruction()
    print("PASS  exact torque, both physical curl slots at both signs, restored source, "
          "both pole orders and the unit ideal of the four local coefficients")
