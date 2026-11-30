"""Exact algebra for eliminating nonconstant curvature in the quartic-axis equations."""

import sympy as sp


def check_drift_reduction():
    z, t, p, J, w = sp.symbols("z t p J w")
    D, C, Cu, c, e, h0, h2, h3 = sp.symbols("D C Cu c e h0 h2 h3")
    d = D-z
    y = 1/(4*z)
    L = (-J**2/(2*z*d) + (C/(2*z)-t/d)*J - (2*C+Cu)*t
         + 3*C**2/8 - 7*D/2 + (4*D**3-C**2*D**2)/(4*D*z))
    original = (3*C**2/8 - (2*C+Cu)*t - 7*D/2 + J*(2*D*t+J)/(2*D*(z-D))
                - (C**2*D**2-2*C*D*J-4*D**3+2*J**2)/(4*D*z))
    assert sp.cancel(L-original) == 0

    P = h0*w**2+h2
    Q = h0*w**3+3*h2*w-h3
    assert sp.diff(Q,w) == 3*P
    first_drift = c+h0*y+P/y
    second_drift = e+(h3-2*h2*w)/y
    forced = e-(c+h0*y)*w-Q/y
    assert sp.expand(second_drift-w*first_drift-forced) == 0

    dz = 2*p*z
    dt = -p*(2*D*t+J)/d
    A = sp.diff(L,J)+t/z
    numerator = forced/4 - sp.diff(L,z)*dz - sp.diff(L,t)*dt
    a1 = sp.expand(A).coeff(J)
    n2 = sp.expand(numerator).coeff(J,2)
    n3 = sp.expand(numerator).coeff(w,3)
    assert sp.cancel(a1+1/(z*d)) == 0
    assert sp.cancel(n2-a1*p) == 0
    assert sp.cancel(n3/a1-h0*z**2*d) == 0
    data = {D: 3, z: 1, t: 1, p: 1, C: 2, Cu: 1, J: 5, w: 2,
            h0: 1, h2: -1, h3: 2, c: 3, e: 2}
    assert L.subs(data) == -sp.Rational(47,4)
    assert A.subs(data) == -1
    assert (numerator/A).subs(data) == sp.Rational(193,8)
    assert first_drift.subs(data) == sp.Rational(61,4)
    for variable in (t,p):
        assert sp.diff(sp.cancel(a1),variable) == 0
        assert sp.diff(n3,variable) == 0
        assert sp.diff(sp.expand(numerator).coeff(w),variable) == 0


def check_newton_polygon(degree):
    # A J' = N. Dot denotes the arclength derivative with J held fixed.
    J, w, p, t, d = sp.symbols("J w p t d")
    a1, a0, n1, n0 = sp.symbols("a1 a0 n1 n0")
    a1dot, a00, a01, p0 = sp.symbols("a1dot a00 a01 p0")
    n10, n11, n00, n01, wdot = sp.symbols("n10 n11 n00 n01 wdot")
    weights = sp.symbols(f"b1:{degree+1}")
    derivatives = sp.symbols(f"db1:{degree+1}")
    forcing = sum(value*w**j for j, value in enumerate(sp.symbols(f"s:{degree}")))
    profile = sum(value*w**j for j, value in enumerate(weights, 1))
    profile_dot = sum(value*w**j for j, value in enumerate(derivatives, 1))
    A = a1*J+a0
    N = a1*p*J**2+n1*J+n0+profile
    dot_A = a1dot*J+a00+a01*J
    dot_N = ((a1dot*p+a1*(p0+t*J/d))*J**2 + (n10+n11*J)*J + n00+n01*J
             + profile_dot + sp.diff(profile,w)*wdot)
    # Clear the denominator in (N/A)' - forcing.
    equation = ((dot_N*A-N*dot_A)*A + (sp.diff(N,J)*A-N*sp.diff(A,J))*N
                - forcing*A**3)
    polynomial = sp.Poly(equation,J,w)
    weighted = {power: 2*degree*power[0]+5*power[1] for power in polynomial.monoms()}
    assert max(weighted.values()) == 10*degree
    assert {power for power, weight in weighted.items() if weight == 10*degree} == {
        (5,0), (0,2*degree)}
    assert sp.cancel(polynomial.coeff_monomial(J**5)-a1**3*t/d) == 0
    assert sp.cancel(polynomial.coeff_monomial(w**(2*degree))+a1*weights[-1]**2) == 0


def check_local_branch():
    y, f, q, fy, qy, D = sp.symbols("y f q fy qy D")
    p, t = -f/(2*y), f*q/(2*y)

    def along(expression):
        return f*(sp.diff(expression,y)+fy*sp.diff(expression,f)+qy*sp.diff(expression,q))

    drift = t*along(p)-p*along(t)-(2*D-1/(4*y))*t
    assert sp.cancel(drift-f*(2*f**2*qy+q*(1-8*D*y))/(8*y**2)) == 0

    beta, B = sp.symbols("beta B", nonzero=True)
    epsilon = sp.I
    j0, t0 = epsilon/8, epsilon/2
    local_L = 4*j0*t0+8*j0**2
    assert local_L == -sp.Rational(3,8)
    j_power = -sp.Rational(3,2)
    f_power = sp.Rational(3,2)-beta
    first = 8*j0*B**2*j_power*(j_power+f_power-1)
    second = -4*B*local_L+8*epsilon*j0*B*j_power
    assert sp.expand(first-3*epsilon*B**2*(1+beta)/2) == 0
    assert sp.expand(second-3*B) == 0
    # Matching the two ratios would require beta = 3/(2*r-1).
    for r in (0,1,2):
        candidate = sp.Rational(3,2*r-1)
        assert not 0 < candidate <= sp.Rational(1,4)


if __name__ == "__main__":
    check_drift_reduction()
    for degree in (2,3):
        check_newton_polygon(degree)
    check_local_branch()
    print("Two drifts, both exact Newton edges, and local branch coefficients verified.")
