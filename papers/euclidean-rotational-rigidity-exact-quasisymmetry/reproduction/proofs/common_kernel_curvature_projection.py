"""Check removal of the d=0 denominator and both bounded-torsion pole balances."""
import sympy as sp

from common_kernel_algebraic import (
    arclength, e, f, h, lam, mixed_drift, monomials, p, p1, p2, t, t1, t2, w, z,
)
from common_kernel_joint_boundary import original_chart


def at_energy_zero():
    x, y, v, j, n, s, g = sp.symbols("x y v j n s g")
    R = sp.Symbol("R")
    theta = 1 + y*y
    primitive, source = original_chart()

    def scaled_numerator(layers, power):
        # s²/(1+y²)=g/x. The only remaining possible denominator is a power of x.
        numerator = 0
        for order, row in layers.items():
            top, bottom = sp.fraction(row)
            poles = 0
            while sp.rem(bottom, theta, y) == 0:
                bottom = sp.cancel(bottom/theta)
                poles += 1
            term = sp.cancel(x**power*top*g**poles*s**(order-2*poles)/(bottom*x**poles))
            assert not sp.denom(term).has(x, y, s, g)
            numerator += term
        return numerator

    mixed = scaled_numerator(primitive, 2)
    forcing = scaled_numerator(source, 3)
    for q in (sp.I, -sp.I):
        at_zero = {x: 0, y: q}
        assert sp.factor(mixed.subs(at_zero) + (j+q+2*v)*(j-q)) == 0
        assert sp.expand(forcing.subs(at_zero)) == 0
        angle = 1 - y*j - 2*y*(1+x)*v
        root = {**at_zero, j: -q-2*v}
        assert sp.expand(angle.subs(root)) == 0
        # These are x times Yy, Yv+v*omega, Yr and Ys respectively.
        singular = (theta*(j+(1+2*x)*v), v*angle, 2*R*(x*y*v-angle), -s*angle)
        assert all(sp.simplify(entry.subs(root)) == 0 for entry in singular)

    # At v=s=g=0 the projected field is Yx=2, Yj=n, Yn=0. Compute x³F directly.
    boundary = sp.factor(mixed.subs({v: 0, s: 0, g: 0}))
    curl = sp.factor(x*(2*boundary.diff(x) + n*boundary.diff(j))-4*boundary)
    assert sp.expand(curl-4*((j-x*n/2)**2+1)) == 0
    for q in (sp.I, -sp.I):
        assert curl.diff(j).subs({j: -q, n: 0}) == -8*q


def bounded_torsion_faces():
    mixed, source = mixed_drift()
    c03 = sp.Symbol("c03")
    mixed -= 3*(e*f*f-8*lam)*w**3 - 9*c03*e*w**2
    dp = (h*z*w - t*t1 - p*z)/p
    chart = {p1: dp, p2: arclength(dp).subs(p1, dp)}
    variables = (z, p, t1, t2, w)
    slots = [monomials(row.xreplace(chart), variables) for row in (mixed, source)]
    gamma, b = sp.symbols("gamma b")
    balances = (
        (sp.S.Zero, 2-gamma/2, 5-2*gamma, {(-2, 5, 0, 0, 0): 2}),
        (b, 3+b-gamma, 5+3*b-2*gamma, {(1, -4, 0, 0, 3): -h**3}),
    )
    for speed, shear_bound, degree, leading in balances:
        weights = (gamma, 1, 1+speed, 2+2*speed, shear_bound)
        for slot, limit, expected in zip(slots, (degree, degree+1+speed), (leading, {})):
            top = {}
            for powers, coefficient in slot.items():
                if coefficient.expand() == 0:
                    continue
                gap = sp.expand(limit - sum(i*j for i, j in zip(powers, weights)))
                slope = gap.diff(b)
                left = gap.subs({b: 0, gamma: 0})
                right = gap.subs({b: 0, gamma: 2})
                assert sp.expand(gap - (left+(right-left)*gamma/2+slope*b)) == 0
                assert min(left, right, slope) >= 0, (powers, gap)
                if left == right == slope == 0:
                    top[powers] = sp.factor(coefficient)
            assert top == expected, top
        # The derivative of the removed cubic or quadratic shear term has degree
        # at most twice the shear bound because Xw=e+t/(2z) stays bounded.
        gap = sp.expand(degree+1+speed-2*shear_bound)
        assert gap == (2-gamma if speed == 0 else 2*b)


if __name__ == "__main__":
    at_energy_zero()
    bounded_torsion_faces()
    print("PASS  d=0 in both physical curl slots, simple roots at both signs, and both open pole-weight ranges")
