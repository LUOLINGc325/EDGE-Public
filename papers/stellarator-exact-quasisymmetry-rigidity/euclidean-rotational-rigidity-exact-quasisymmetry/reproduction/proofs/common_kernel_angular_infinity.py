"""Check the physical curl and first integrals at large non-isotropic Frenet data."""
import sympy as sp

from common_kernel_algebraic import e, f, h, lam, monomials
from common_kernel_joint_boundary import original_chart


def angular_primitive(D, P, T, j, n, Q):
    return (D*(j-D*T)*n-(Q+P*D)*j**2-8*Q*D*T*j-Q**3-P*D*Q**2
            - D**2*(6*D+4*T**2)*Q+2*P*D**4)/D**2


def physical_angular_layers():
    x, y, v, j, n = sp.symbols("x y v j n")
    D, P, T, Z, Q, J, N = sp.symbols("D P T Z Q J N")
    change = {x: D/Z, y: P/T, v: Z*T/Q, j: J/Q, n: Z*N/Q**2}
    original, source = original_chart()

    def transform(rows, power):
        # Z=z/r², S=1/r, G=1/z. The output keys are the powers of S,G,Z.
        result = {}
        for order, row in rows.items():
            top, bottom = sp.fraction(row)
            poles = 0
            while sp.rem(bottom, 1+y*y, y) == 0:
                bottom = sp.cancel(bottom/(1+y*y))
                poles += 1
            # 1/(1+y²)=T²/D, and s_fast=S/T. Keep D independent until the last check.
            coeff = sp.cancel((top/bottom).subs(change, simultaneous=True) *
                              Q**power*T**(2*poles-order)/(Z**(power-1)*D**poles))
            for (zi,), term in monomials(coeff, (Z,)).items():
                inverse = max(0, -zi)
                key = (order-2*inverse, inverse, max(0, zi))
                assert key[0] >= 0 and not term.has(Z)
                result[key] = result.get(key, 0)+term
        return {key: sp.factor(value) for key, value in result.items() if sp.cancel(value) != 0}

    return transform(original, 3), transform(source, 4)


def check_physical_layers():
    D, P, T, Q, J, N = sp.symbols("D P T Q J N")
    primitive, forcing = physical_angular_layers()
    # Check the first fast correction at zero torsion without setting any
    # small physical parameter to zero. At N=0 only weight two can contribute.
    S, G, delta = sp.symbols("S G delta")
    for q in (sp.I, -sp.I):
        orbit = {P: (D+1)/2, T: q*(D-1)/2}
        correction = 0
        for (si, gi, zi), row in primitive.items():
            for (ji, qi), coeff in sp.Poly(row.subs(N, 0), J, Q).terms():
                if ji+qi == 2:
                    correction += coeff.subs(orbit)*(-q)**ji*S**si*G**gi*delta**zi
        assert sp.cancel(correction-4*(1-D)/D-2*delta/D**2) == 0
    expected = angular_primitive(D, P, T, J, N, Q)
    assert sp.cancel((primitive.pop((0, 0, 0))-expected).subs(D, P*P+T*T)) == 0
    assert sp.cancel((forcing.pop((0, 0, 0))-3*Q**2/(2*h)).subs(D, P*P+T*T)) == 0
    for rows, bound in ((primitive, 2), (forcing, 1)):
        for key, coeff in rows.items():
            assert sum(key) > 0
            for (ji, ni, qi), term in sp.Poly(coeff, J, N, Q).terms():
                assert ji+2*ni+qi <= bound
                assert not term.has(J, N, Q)
    # The derivative of the removed cubic, together with 6h times the source,
    # contributes beta*Q² - 3a*(r/z)*T*Q². The removed quadratic is lower order.
    lam_star = lam-e*f**2/8
    rho = -24*lam_star/h**3
    a = 12*lam_star/h**2
    beta = 9*(1-8*e*lam_star/h**2)
    assert sp.cancel(9+3*rho*e*h-beta) == 0
    assert sp.cancel(3*rho*h/2+3*a) == 0


def check_ordinary_energy():
    D, P, T, Z, K, n, b = sp.symbols("D P T Z K n b", nonzero=True)
    j = K-2*D*T
    mixed = angular_primitive(D, P, T, j, n, Z)/Z**2
    expected = ((K-3*D*T)*n/(Z**2*D) - (Z+P*D)*K**2/(Z**2*D**2)
                + (4*P*T/Z**2-4*T/(Z*D))*K + 2*P*D*(P**2-T**2)/Z**2
                + (2*T**2-6*P**2)/Z - Z/D**2-P/D)
    assert sp.cancel((mixed-expected).subs(D, P**2+T**2)) == 0
    # YD=2Z and K=T*YP-P*YT determine both polar velocities.
    yp, yt = (P*Z+T*K)/D, (T*Z-P*K)/D
    yk = n-6*Z*T+4*Z*T+2*D*yt
    assert sp.cancel(yk+2*P*K-n) == 0
    dp = sp.Symbol("dp")
    td = (1-2*P*dp)/(2*T)
    assert sp.cancel((2*Z**2*(T*dp-P*td)-Z**2*(2*D*dp-P)/T).subs(D, P**2+T**2)) == 0

    # D=y^6 makes both exponents integral in the complete mixed primitive.
    y, C = sp.symbols("y C", nonzero=True)
    for eta, linear in ((sp.Rational(1, 2), False), (sp.Rational(5, 6), True)):
        size = y**6
        zv = C*y**(6*eta)
        pv = eta*zv/size
        tv = y**3*sp.sqrt(1-pv**2/size)
        kv = (n*size/2+b)/zv if linear else b/zv
        values = {D: size, Z: zv, P: pv, T: tv, K: kv}
        for sign in (1, -1):
            expr = expected.subs({**values, T: sign*tv}, simultaneous=True)
            if not linear:
                expr = expr.subs(n, 0)
            leading = sp.limit(expr/y**(6*(1-eta)), y, sp.oo)
            assert sp.simplify(leading-2*(1-eta)/C) == 0
            assert 4*(1-eta)**2 > 0


def check_fast_orbits():
    D, P, T, Z, B, j, n, u, scale = sp.symbols("D P T Z B j n u scale", nonzero=True)
    row = angular_primitive(D, P, T, j*scale, n*scale**2, B*scale)
    assert sp.cancel(sp.expand(row).coeff(scale, 3) - (D*j*n-B*j*j-B**3)/D**2) == 0
    row = angular_primitive(D, P, T, j*scale, n*scale, 0)
    assert sp.cancel(sp.expand(row).coeff(scale, 2) - (j*n-P*j*j)/D) == 0
    for q in (sp.I, -sp.I):
        # On the limiting affine orbit P+qT=1, P-qT=u, Yu=2ZB.
        pp, tt = (1+u)/2, (1-u)/(2*q)
        yp, yt = 2*Z*B*pp.diff(u), 2*Z*B*tt.diff(u)
        assert sp.expand(pp**2+tt**2-u) == 0
        assert sp.simplify(tt*yp-pp*yt+q*Z*B) == 0
        assert sp.simplify(yp+q*yt) == 0 and sp.simplify(yp-q*yt-2*Z*B) == 0


def check_zero_torsion_rows():
    # Compute the first three coefficients in x=D-1 and total degree two in
    # the initial momentum correction, acceleration and two scale parameters.
    ring, x, shift, accel, eps, drive, beta = sp.ring("x,u,n,E,A,B", sp.QQ)
    one = ring.one

    def trim(poly):
        return ring.from_dict({powers: c for powers, c in poly.terms()
                               if powers[0] <= 3 and sum(powers[1:5]) <= 2})

    def product(*factors):
        value = one
        for factor in factors:
            value = trim(value*factor)
        return value

    def integral(poly):
        out = {}
        for powers, coeff in poly.terms():
            k = powers[0]+1
            if k <= 3:
                out[(k,)+powers[1:]] = coeff/k
        return ring.from_dict(out)

    D = one+x
    reciprocal_d = one-x+x**2-x**3
    torque = one+shift+accel*x/2+drive*x**2/8
    n = accel+drive*x/2
    P, V, Z, reciprocal_z = one, ring.zero, one, one
    for _ in range(3):
        kz = product(torque, reciprocal_z, reciprocal_z)
        dp = product(reciprocal_d, P-product(V, kz))/2
        dv = product(reciprocal_d, V-product(P, kz))/2
        P, V, Z, reciprocal_z = (one+integral(dp), integral(dv), one+integral(product(eps, P)),
                                 one-integral(product(eps, P, reciprocal_z, reciprocal_z)))
    j = product(torque, reciprocal_z)-2*product(eps, D, V)
    numerator = (-product(D, j-product(eps, D, V), n)
                 +product(Z+product(eps, P, D), j, j)+8*product(eps, Z, D, V, j)
                 -product(Z, Z, Z)-product(eps, P, D, Z, Z)
                 -product(eps**2, Z, D, D, 6*D-4*product(V, V)))
    # The next geometric term is cubic in eps and cannot enter this two-jet.
    mixed = product(numerator, reciprocal_z, reciprocal_z, reciprocal_d, reciprocal_d)
    source = (product(beta*eps**2, reciprocal_z)+3*product(drive*eps, V, reciprocal_z, reciprocal_z))/2
    coefficients = (mixed+integral(source)).as_expr().expand()
    x, u, n, E, A, B = ring.symbols
    rows = [coefficients.coeff(x, i) for i in (1, 2, 3)]
    zero = {u: 0, n: 0, E: 0, A: 0}
    linear = n/2-3*E/2-A/8
    slopes = [row.diff(u).subs(zero) for row in rows]
    assert slopes[0] == -4
    reduced = [sp.expand(row.subs(u, linear)) for row in rows]
    second = sp.expand(reduced[1]-slopes[1]*reduced[0]/slopes[0])
    third = sp.expand(reduced[2]-slopes[2]*reduced[0]/slopes[0]+4*second/3)
    assert sp.expand(second+4*n*E+3*n*A/8-3*E**2*(B+2)/4-3*E*A/4) == 0
    assert sp.expand(48*third-12*E**2+73*E*A+3*A**2) == 0

    # For all delta,S,G, the full first variation at n=0 is a constant and
    # a multiple of D^-2. Adjusting the initial j removes that multiple.
    d, delta = sp.symbols("d delta")
    dz = E*(d**2+2*d-3)/4
    dn = A*(d-1)/2
    dj = u+(A/8+3*E/4)*(d-1)**2
    variation = (2*dj-d*dn-2*dz)/d**2+E*(4*(1-d)/d+2*delta/d**2)
    target = (2*u+A/4+(3+2*delta)*E)/d**2-A/4-3*E
    assert sp.cancel(variation-target) == 0


if __name__ == "__main__":
    check_physical_layers()
    check_ordinary_energy()
    check_fast_orbits()
    check_zero_torsion_rows()
    print("PASS  physical angular curl, both energy exponents, both fast signs and three zero-torsion slope candidates")
