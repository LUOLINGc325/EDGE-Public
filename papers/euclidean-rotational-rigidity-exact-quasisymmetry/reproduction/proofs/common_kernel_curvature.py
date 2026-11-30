"""Recover candidate common-kernel torsions from exact arclength derivatives of curvature."""
from functools import lru_cache
from math import factorial

from flint import fmpq
import sympy as sp

from common_kernel_shape import Profile, sample_axis_series


z, t, u = sp.symbols("z t u")
rates = sp.symbols("p0:5")
p, p1, p2, p3, p4 = rates
e, h, mu, alpha, m, c = parameters = sp.symbols("e h lambda_star alpha m c")


def base_derivative(expr):
    return 2*p*z*expr.diff(z) + sum(b*expr.diff(a) for a, b in zip(rates, rates[1:]))


@lru_cache(maxsize=1)
def curvature_rows():
    """Generate a cubic in torsion speed and its polynomial arclength derivative."""
    D = p*p1 + p*z
    A0 = e*h*z + 2*p*D - base_derivative(D)
    u_prime = 2*p*u - u*u/t + h/2 + A0/t

    def along(expr):
        return base_derivative(expr) + u*expr.diff(t) + u_prime*expr.diff(u)

    H = p*p + t*t + z
    w = (D + t*u)/(h*z)
    J = t*p1 - p*u - (2*H - z)*t
    L = sp.expand(along(J) + 6*h*z*w*t - 3*h*p/2 - c*H)
    B = p2 + 2*p*p1 + 4*p*z
    expected = p*(u*u - A0)/t - (4*p*p + z)*u + B*t - c*t*t - 2*h*p - c*(p*p + z)
    assert sp.expand(L - expected) == 0
    residual = (3*mu*(1/(4*z) + 4*z*w*w) + 4*alpha*z + 2*e*h*z*t + h*(H - m*m)/4)
    R = sp.Poly(sp.expand(t*t*(along(L) - residual)), t, u)
    prolonged = sp.Poly(sp.expand(t*along(R.as_expr())), t, u)
    assert R.degree(u) == 3 and R.degree(t) == 4
    assert R.coeff_monomial(u**3) == -3*p and R.coeff_monomial(t**4*u*u) == -12*mu/(h*h*z)
    assert sp.expand(R.as_expr().subs(t, 0) + 3*p*u*(u*u - A0)) == 0
    assert sp.expand(prolonged.as_expr().subs(t, 0) - (A0 - u*u)*R.as_expr().subs(t, 0).diff(u)) == 0
    assert max(i + 4*j for (i, j), _ in prolonged.terms()) <= 16
    assert prolonged.degree(t) <= 5 and not R.as_expr().has(p4)
    return R, prolonged


def point_rows(z0, p_jet, profile):
    if len(p_jet) != 5 or not z0 or not p_jet[0] or not profile.h or not profile.lam:
        raise ValueError("Expected nonzero z, p, h, lambda and p through four arclength derivatives.")
    values = (profile.e, profile.h, profile.lam, profile.alpha, profile.m, profile.offset)
    at_point = {symbol: sp.Rational(str(value)) for symbol, value in
                zip((z, *rates, *parameters), (z0, *p_jet, *values))}
    return [row.as_expr().xreplace(at_point) for row in curvature_rows()]


def torsion_polynomial(z0, p_jet, profile):
    """Return a necessary polynomial in t=tau-m. Zero indicates an exceptional sample point."""
    first, second = point_rows(z0, p_jet, profile)
    resultant = sp.Poly(sp.resultant(first, second, u), t, domain=sp.QQ)
    return resultant.exquo(sp.Poly(t*t, t, domain=sp.QQ))


if __name__ == "__main__":
    profile = Profile(fmpq(1), fmpq(2), fmpq(-1), fmpq(2), fmpq(1, 2), fmpq(1, 3))
    initial = (2, 1, 1, 1, 0, 2)
    curve = sample_axis_series(initial, profile)
    jet = [curve[1][i]*factorial(i) for i in range(5)]
    assert jet == [fmpq(v) for v in ("1", "4", "-17/2", "-551/12", "27347/24")]
    first, second = point_rows(initial[0], jet, profile)
    assert first.subs({t: 1, u: -2}) == second.subs({t: 1, u: -2}) == 0
    poly = torsion_polynomial(initial[0], jet, profile)
    assert poly.eval(1) == 0 and poly.degree() == 24
    print("Verified the original drift, zero and infinity coefficients, and the exact curvature-to-torsion sample.")
    print("p jets:", jet, "torsion polynomial degree:", poly.degree())
