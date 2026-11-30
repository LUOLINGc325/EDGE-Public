"""Exact comparable-wall Euler divisor and zero-Euler chart calculations."""

import json
from pathlib import Path

import sympy as sp


v, h, k, x, t, Y, P = sp.symbols("v h k x t Y P")
E, r, s, T, X = sp.symbols("E r s T X")
VARIABLES = (v, h, k, x, t, Y, P)
CUBIC = 9*t**3-42*t*t-120*t-32
half = sp.Rational(1, 2)


def read_rows(data):
    assert data["variables"] == [str(z) for z in VARIABLES]
    return [sp.Poly.from_dict({tuple(e): sp.Rational(int(c), int(row["denominator"]))
                               for e, c in row["terms"]}, VARIABLES).as_expr()
            for row in (data["rows"][name] for name in ("delta_v", "delta_h", "terminal"))]


def at(poly, images):
    return sp.cancel(poly.subs(images, simultaneous=True)).expand()


def equals(value, expected):
    assert sp.cancel(value-expected) == 0


def monic_gcd(a, b, variable):
    return sp.Poly(a, variable, domain=sp.QQ).gcd(sp.Poly(b, variable, domain=sp.QQ)).monic().as_expr()


def nonzero_euler(velocity, terminal):
    infinite = {v: 0, h: 2, k: t, x: 0, Y: 0}
    va, ca = [at(row, infinite) for row in (velocity, terminal)]
    equals(va, -(t+2)*(7*t*t-4))
    equals(4*ca, -7*t**4-36*t*t-80*t+96)
    equals(monic_gcd(va, ca, t), t+2)
    equals(at(velocity, {v: 0, h: 2, x: 2, t: 0, Y: 0}), -2*k*(k+1)*(k+2))
    zero_centre = {v: 0, k: t, Y: 0, P: 2-1/t}
    equals(at(velocity.coeff(x), zero_centre), (3*t*t-8)/2)
    finite_centre = {v: 0, k: t, h: 2-2*t, Y: 0, P: 2-1/t-(3*half-2/t)/x}
    vb, cb = [at(row, finite_centre) for row in (velocity, terminal)]
    equals(2*vb, x*(3*t*t-8)-24*t*t-24*t+16)
    equals(4*cb, x*(6*t**3+12*t*t-48)+9*t**4-108*t**3-156*t*t-144*t+96)
    equals(vb.coeff(x)*cb.subs(x, 0)-vb.subs(x, 0)*cb.coeff(x),
           3*sp.Rational(1, 8)*t*t*(t-2)*CUBIC)
    assert [int(CUBIC.subs(t, j)) % 7 for j in range(7)] == [3, 4, 3, 5, 1, 3, 2]


def quotient_field_reduction(expression, modulus):
    """Reduce a rational value modulo a separable polynomial over Q(s)."""
    domain = sp.QQ.frac_field(s)
    numerator, denominator = sp.fraction(sp.cancel(expression))
    numerator = sp.Poly(numerator, t, domain=domain)
    denominator = sp.Poly(denominator, t, domain=domain)
    modulus = sp.Poly(modulus, t, domain=domain)
    return ((numerator * denominator.invert(modulus)) % modulus).as_expr()


def ordinary_centres(velocity, terminal):
    xc = (24*t*t+24*t-16)/(3*t*t-8)
    uc = -1/(8*xc)
    n = 1-1/t
    profile = 2-1/t+(2/t-3*half)/xc
    dn = (4-16*n*(1-s))/(1+16*uc)
    jrate = -dn+n*s/uc
    dt = t*t*dn
    dk = dt*(1-2*n*s)
    dh = 2*t*jrate-2*n*dt
    dv = 2*t*n*s*dk
    dx = 1/(8*uc*uc)
    images = {v: 0, h: 2*(1-t), k: t, x: xc, Y: 0, P: profile}
    changes = (dv, dh, dk, dx, dt)
    normals = [sum(d*at(row.diff(variable), images) for d, variable in zip(changes, (v, h, k, x, t)))
               for row in (velocity, terminal)]
    normals[0] -= 2*t*n*s*dv
    for modulus in (t-2, CUBIC):
        reduced = [quotient_field_reduction(row, modulus) for row in normals]
        assert all(sp.fraction(sp.cancel(row))[1].has(s) is False for row in reduced)
        resultant = sp.resultant(*reduced, s)
        assert quotient_field_reduction(resultant, modulus) != 0
    equals(quotient_field_reduction(xc, t-2), 32)
    equals(quotient_field_reduction(profile, t-2), sp.Rational(95, 64))
    x_cubic = quotient_field_reduction(xc, CUBIC)
    equals(x_cubic, (9*t*t-48*t+12)/10)
    equals(quotient_field_reduction(profile, CUBIC), (2528-9*t*t-36*t)/1088)
    char_x = sp.Poly(sp.resultant(CUBIC, X-x_cubic, t), X).monic().as_expr()
    equals(char_x, (5*X**3-124*X*X+900*X-1632)/5)


def zero_gamma(velocity, terminal):
    bounded = {v: 0, h: -t/2, k: t, x: 0, Y: 0}
    equals(monic_gcd(at(velocity, bounded), at(terminal, bounded), t), 1)
    fixed = {v: 0, h: 2*(1-t), k: t, x: 2, Y: 0, P: sp.Rational(5, 4)}
    equals(monic_gcd(at(velocity, fixed), at(terminal, fixed), t), t)
    singular = {v: -2*r*(1+2*r)*t*t, h: -2*t, k: (1+2*r)*t, Y: 0, P: 2-3*half/x}
    row = sp.Poly(at(terminal, singular), t)
    assert row.degree() <= 4
    equals(row.nth(4), sp.Rational(3, 4)*(2*r+1)*(2*r+3))
    small = {v: 0, k: t, Y: 0, P: 2-1/t}
    equals(at(velocity.coeff(x), small), (3*t*t-8)/2)
    equals(sp.rem(at(terminal.coeff(x), small), 3*t*t-8, t), 4*(t-1))
    shape = 1+2*r
    scaling = {P: 2, Y: 0, h: 2*(s-1)*T, k: shape*T,
               v: -2*r*shape*T*T, x: (2*s-3*half)*T, t: T}
    weight_at_two = sp.Poly(at(velocity, {P: 2, Y: 0}), v, h, k, t, x)
    assert all(2*m[0]+sum(m[1:]) <= 3 for m, _ in weight_at_two.terms())
    polar = at(velocity, scaling).coeff(T, 3)-8*r*r*shape
    equals(polar.subs(r, s), -(24*s*s+36*s+9)/4)
    equals(polar.subs(s, sp.Rational(3, 4)), -(72*r+45)/8)
    ordinary_centres(velocity, terminal)
    affine = {v: 0, h: 0, k: 1, t: 1, Y: 0, P: 1+half/x}
    equals(at(velocity, affine), -(5*x+32)/2)
    equals(at(terminal, affine), -(30*x+303)/4)
    equals(at(velocity.coeff(x), {v: 0, k: 1, t: 1, P: 1, Y: 0}), -5*half)


def mixed_rows(velocity, terminal):
    for row in (velocity, terminal):
        mixed = {}
        for (a, b, c, d, j, g, p), coefficient in sp.Poly(row, VARIABLES).terms():
            assert g <= min(d, j) and d <= 1
            mixed[a, b, c, d-g, j-g, g, p] = coefficient
        yield sp.Poly.from_dict(mixed, (v, h, k, x, t, E, P)).as_expr()


def arbitrary_gamma(velocity, terminal):
    vp = sp.Poly(at(velocity, {P: 2}), v, h, k, x, t, Y)
    assert all((d, g) == (1, 1) and 2*a+b+c+j <= 3
               for (a,b,c,d,j,g), _ in vp.terms() if g)
    affine = {v: 0, h: 0, k: 1, t: 1, P: 1+half/x+4*Y}
    equals(2*at(velocity, affine), -5*x-32+80*x*Y)
    equals(4*at(terminal, affine), -30*x-303+672*x*Y)
    xf, xyf = sp.Rational(57, 20), sp.Rational(37, 64)
    equals(-5*xf-32+80*xyf, 0)
    equals(-30*xf-303+672*xyf, 0)
    equals(1+half/xf+4*xyf/xf, sp.Rational(151, 76))
    polar = {v: 0, k: 1, t: 1, P: 1+4*Y}
    equals(2*at(velocity.coeff(x), polar), -5+80*Y)
    last = 4*at(terminal.coeff(x), polar)
    equals(last, -30+672*Y+h*(5-80*Y))
    equals(last.subs(Y, sp.Rational(1, 16)), 12)
    slow = {v: 0, k: t, h: 0, x: 0, E: -t/8}
    equals(monic_gcd(*(at(f, slow) for f in mixed_rows(velocity, terminal)), t), t+2)
    assert CUBIC.subs(t, -2) != 0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    data = Path(__file__).resolve().with_name("comparable_projected_rows.json")
    velocity, _, terminal = read_rows(json.loads(data.read_text(encoding="utf-8")))
    nonzero_euler(velocity, terminal)
    zero_gamma(velocity, terminal)
    arbitrary_gamma(velocity, terminal)
    print("Verified the comparable-wall nonzero Euler divisor and zero Euler chart identities.")
