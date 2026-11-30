"""Large-slope nonzero Euler obstruction from the original physical qga rows."""

import json
from functools import reduce
from math import gcd, isqrt
from pathlib import Path

from flint import fmpq_mpoly_ctx
import sympy as sp


VARIABLES = ("e", "K", "N", "F", "T", "X", "P", "B")
BOX = fmpq_mpoly_ctx.get(VARIABLES)
e, K, N, F, T, X, P, B = sp.symbols(" ".join(VARIABLES))
COORDINATES = (e, K, N, F, T, X, P, B)
PARITY = (1, 1, 0, 0, 1, 0)


def chart_polynomials(raw):
    """Read the six physical rows, then normalize the two velocities and terminal row."""
    ev, kv, nv, fv, tv, xv, pv, bv = BOX.gens()
    zero = BOX.constant(0)
    one = BOX.constant(1)
    images = (ev*kv, ev*kv + ev**2*nv, ev**2*fv, ev-one,
              (one+ev)*xv/2, ev*tv, one, one, one, one, one, one,
              one, one, pv, one, one, bv, one, one)
    retain = (0, 1, 2, 3, 4, 5, 14, 17)
    chosen = {}
    for j, divisor in ((0, 16*ev**2), (2, -65536*ev**3), (4, ev**8)):
        row = raw[j]
        result = zero
        for number, m in row["terms"]:
            if any(m[i] for i in range(8, 20) if i not in (14, 17)):
                continue
            phase = (m[3] + m[4] + m[5] + m[7]) % 4
            if phase % 2 != PARITY[j]:
                continue
            term = one
            for i in retain:
                if m[i]:
                    term *= images[i]**m[i]
            numerator = (-16)**m[4] * int(number) * (-1 if phase >= 2 else 1)
            result += numerator * term
        quotient, leftover = divmod(result, int(row["den"])*divisor)
        assert not leftover
        chosen[j] = quotient
    h, velocity, terminal = (chosen[j] for j in (0, 2, 4))
    second, leftover = divmod(velocity + xv*h/2 - ev*xv*fv/2, ev**2)
    assert not leftover

    def to_expr(poly):
        terms = {m: sp.Rational(int(c.numerator), int(c.denominator))
                 for m, c in poly.to_dict().items()}
        return sp.Poly.from_dict(terms, COORDINATES).as_expr()

    return tuple(to_expr(row) for row in (h, terminal, second))


def specialize(poly, **values):
    return sp.expand(poly.subs(values, simultaneous=True))


def require_identity(value, expected):
    assert sp.cancel(value - expected) == 0


def remove_allowed_factors(poly, factors):
    poly = sp.Poly(poly)
    for factor in factors:
        factor = sp.Poly(factor, poly.gen)
        while poly.degree() >= factor.degree() and poly.rem(factor).is_zero:
            poly = poly.exquo(factor)
    return poly.primitive()[1]


def positive_divisors(n):
    return sorted({j for d in range(1, isqrt(n) + 1) if n % d == 0 for j in (d, n//d)})


def varying_centre(h, terminal, second):
    y, t, ell = sp.symbols("y t ell")
    denominator = t*t - 4*t + 9
    xc = t*(2*t-5)/denominator
    kc, nc = 1-t, 1-2*t
    fc = -kc*nc
    pc = 2-1/t-(sp.Rational(3, 2)-2/t)/xc
    row_euler = K+T/4-X*(1+T*(y+P-2))/2
    rows = [r.subs(e, 0) for r in (h, terminal, row_euler, second+2*N*F+X*N*N)]
    variables = (K, N, F, X, T, y)
    centre = {K: kc, N: nc, F: fc, X: xc, T: t, P: pc, y: 0, B: 0}
    slope = sp.cancel(rows[1].diff(B).subs(centre, simultaneous=True))
    require_identity(slope, 1649267441664*t*t*xc*xc)
    centre[B] = -sp.cancel(rows[1].subs(centre, simultaneous=True) / slope)
    gradients = [[sp.cancel(r.diff(z).subs(centre, simultaneous=True)) for z in variables] for r in rows]

    def variation(angle, strain, source):
        speed = 2*t*ell
        dk = -angle-speed*strain/(2*xc)
        dn = (2*ell-1)*angle+dk
        df = (speed-nc)*dk-kc*dn
        change = (dk, dn, df, strain, angle, source)
        result = [sum(a*b for a, b in zip(row, change)) for row in gradients]
        result[3] -= speed*(df + xc*dn/2)
        return [sp.cancel(r) for r in result]

    matrix = sp.Matrix.hstack(*(sp.Matrix(variation(*seed))
                                 for seed in ((1, 0, 0), (0, 1, 0), (0, 0, 1))))
    allowed = (t, 2*t-5, denominator)

    def minor(first, other):
        rational_minor = sp.cancel(matrix.extract([first, other], [0, 1]).det())
        numerator, denominator_minor = sp.fraction(rational_minor)
        assert not denominator_minor.has(ell)
        assert remove_allowed_factors(sp.Poly(denominator_minor, t), allowed).degree() == 0
        coefficients = sp.Poly(numerator, ell).all_coeffs()
        divisor = reduce(sp.Poly.gcd, (sp.Poly(c, t) for c in coefficients))
        assert remove_allowed_factors(divisor, allowed).degree() == 0
        return sp.cancel(numerator/divisor.as_expr())

    eliminant = sp.resultant(minor(2, 1), minor(3, 2), ell)
    p = remove_allowed_factors(sp.Poly(eliminant, t), allowed)
    assert p.degree() == 17
    # Rational GCD normalization can leave denominators from the cleared rows.
    _, p = p.clear_denoms(convert=True)
    p = p.primitive()[1]
    assert (abs(p.nth(0)), abs(p.LC())) == (13604889600, 480)
    numerators, denominators = (positive_divisors(int(abs(x))) for x in (p.nth(0), p.LC()))
    coefficients = list(map(int, reversed(p.all_coeffs())))
    checks = 0
    for a in numerators:
        for b in denominators:
            if gcd(a, b) == 1:
                assert sum(c*(-a)**i*b**(17-i) for i, c in enumerate(coefficients))
                checks += 1
    assert (len(numerators), len(denominators), checks) == (429, 24, 896)
    first_order = sp.cancel(matrix.subs(ell, 1)[1:, :].det())
    numerator, denominator_order = sp.fraction(first_order)
    assert remove_allowed_factors(sp.Poly(denominator_order, t), allowed).degree() == 0
    final = remove_allowed_factors(sp.Poly(numerator, t), allowed)
    sextic = sp.Poly(4*t**6-69*t**5+326*t**4-338*t**3-2404*t*t+10815*t-14958, t)
    assert final.monic() == sextic.monic()
    values = [int(sextic.eval(j)) % 11 for j in range(11)]
    assert values == [2, 9, 3, 6, 8, 9, 4, 10, 3, 7, 5]
    return {"eliminantDegree": 17, "negativeRationalCandidates": checks, "sexticMod11": values}


def vanishing_centre(h, terminal, second):
    y, a, d = sp.symbols("y a d")
    require_identity(specialize(terminal, e=0, K=1, T=0, X=2, F=-N),
                     412316860416*(10-N))
    third = sp.Poly(second - X*h/2, X)
    assert third.degree() == 1
    lead = third.nth(1)
    pi = 2-1/T
    require_identity(specialize(lead, K=T, N=0, F=0, P=pi),
                     (1+e)*(3*T*T-8)/2)
    n0, k0 = -2*T*a, T*(1-2*a)
    f0 = -n0*k0
    root_balance = 4*T*T*a*a+(4*T-8*T*T)*a+3*T*T-8
    require_identity(2*(specialize(lead, e=0, K=k0, N=n0, F=f0, P=pi) + n0*n0),
                     root_balance)
    quadratic = sp.Poly(terminal, X).nth(2)
    inverse = 1/T+y
    profile = 3-sp.Rational(13, 4)*inverse+sp.Rational(3, 4)*inverse**2
    residual = sp.Poly(specialize(quadratic, P=2-inverse, B=profile,
                                  K=T-(e-1)*N-2*T*T*y), y)
    require_identity(residual.nth(0), 0)
    require_identity(residual.nth(1), -137438953472*T*T*(e**4+2*e**3-2*e-1))
    profile0 = 3-sp.Rational(13, 4)/T + sp.Rational(3, 4)/T**2
    require_identity(specialize(quadratic, e=0, K=k0, N=n0, F=f0, P=pi),
                     1649267441664*T*T*(B-profile0))
    large = sp.Poly(specialize(terminal, N=d/e), X)
    assert large.degree() == 2
    for coefficient in large.all_coeffs():
        exponents = [term.as_powers_dict().get(e, 0) for term in sp.Add.make_args(coefficient)]
        assert max(exponents) == 4
    top = sp.expand(large.nth(2)).coeff(e, 4)
    require_identity(specialize(top, K=T-d, P=pi), -1649267441664*T*T*(B-profile0))
    return {"vanishingCentre": "finite, small, and large angle identities verified",
            "finiteNonzeroEulerTerminal": "412316860416*(10-N)"}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    here = Path(__file__).resolve().parent
    frame = json.loads((here / "fast_four_faces_physical.json").read_text(encoding="utf-8"))
    h, terminal, second = chart_polynomials(frame["frames"]["qga"])
    print(json.dumps({**varying_centre(h, terminal, second), **vanishing_centre(h, terminal, second)}))
