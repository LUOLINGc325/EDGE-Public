"""Verify the qga effective profiles and exact nonzero Euler law."""

from collections import defaultdict
import json
from pathlib import Path

import sympy as sp


VARIABLES = sp.symbols("k u v Q G t b i A m k1 k2 P2 h30 h12 h03 h40 h22 h13 h04")
k, u, v, Q, G, t, b, i, A, m, k1, k2, P2, h30, h12, h03, h40, h22, h13, h04 = VARIABLES
P, H = sp.symbols("P H")
C, D, E, F, K, L, N, T, U, V, X, a, r, s = sp.symbols("C D E F K L N T U V X a r s")
PARITY = (1, 1, 0, 0, 1, 0)
EFFECTIVE_SLOTS = (0, 1, 2, 3, 4, 5, 7, 14, 17)


def poly_from_row(row, parity, select_profile):
    terms = defaultdict(int)
    for coefficient, exponents in row["terms"]:
        if select_profile and any(value for j, value in enumerate(exponents) if j not in EFFECTIVE_SLOTS):
            continue
        phase = sum(exponents[j] for j in (3, 4, 5, 7)) % 4
        assert phase % 2 == parity
        monomial = tuple(order if j != 7 else 0 for j, order in enumerate(exponents))
        terms[monomial] += int(coefficient) * (-1 if phase >= 2 else 1)
    values = {e: sp.Rational(coefficient, int(row["den"])) for e, coefficient in terms.items() if coefficient}
    return sp.Poly.from_dict(values, VARIABLES).as_expr()


def at(row, values):
    return sp.expand(row.subs(values, simultaneous=True))


def equals(a, b):
    assert sp.expand(a-b) == 0


def read_effective(raw):
    offset = k1-2*m
    shift = A*offset
    profiles = {
        P: h12-shift,
        H: h22-3*h12*shift+shift/2+9*A*h03*h03-6*A*h04-3*offset*h30,
    }
    assert len(raw) == 6
    effective = []
    for row, phase in zip(raw, PARITY):
        reduced = poly_from_row(row, phase, True).subs({h12: P, h22: H}, simultaneous=True)
        equals(at(reduced, profiles), poly_from_row(row, phase, False))
        effective.append(reduced)
    return effective


def euler_law(rows):
    numerator, denominator = rows[:2]
    strain = -G/16
    sum_q = 1+Q
    speeds = (v, numerator, Q*(u-k), G*(2*sum_q-2*t-k-u), t*(t-k))
    effective_y = (k+sum_q*u+(2+Q)*t/4)/(strain*t)+2-P-sum_q/t
    simple_y = (k+u+t/2)/(strain*t)+2-P-1/t

    def residual(y):
        return sp.expand(sum(y.diff(z)*speed*(1 if z == u else denominator)
                             for z, speed in zip((k, u, Q, G, t), speeds))-2*t*y*denominator)

    equals(residual(effective_y), 0)
    assert len(sp.Add.make_args(residual(simple_y))) == 13


def initial_charts(rows):
    velocity, denominator, terminal = rows[2:5]
    division = {Q: t*L-1, v: t*t*F, u: t*K+t*t*D, k: t*K}
    c = at(terminal, division)
    for g in range(3):
        polynomial = sp.Poly(c.coeff(G, g), t)
        assert all(polynomial.nth(n) == 0 for n in range(8))
    c0 = c.coeff(G, 0).coeff(t, 8)
    centre = {L: 1-r, K: 1-r, D: -r*(1-r), F: r*(1-r)}
    equals(at(c0, centre), 103079215104*(r-1)**6*(9+14*r-16*r*r))
    at_zero = {k: t, u: 2-t, v: 0, Q: 0, G: 0}
    common = sp.Poly(at(velocity, at_zero), t).gcd(sp.Poly(at(terminal, at_zero), t))
    equals(common.monic().as_expr(), t+2)
    regular = {k: t, u: t, v: 0, Q: t-1, G: 0}
    equals(at(velocity, regular), 589824*t**5*(t+1))
    equals(at(terminal, regular), 927712935936*t**8*(t+1)**2)
    large = {Q: t*L-1, v: t*t*F, u: t*U, k: t*K, G: t*E}
    large_velocity = sp.expand(at(velocity, large)-at(denominator, large)*t**3*V)
    f = 2*r*(1-2*r)
    c6 = at(large_velocity.coeff(t, 6), {L: 1, K: 1-2*r, U: 1, F: f, V: 4*r*f, E: 0})
    equals(c6, -65536*(4*r-9)*(2*r*r-7*r+1))
    e_chart = {Q: s-1, v: s*s*F, u: s*U, k: s*K, G: s*E, t: s*T}

    def check_parity(row, radial, scale):
        lead = row.coeff(radial, 12)
        nearly = row.coeff(radial, 11)
        equals(scale*nearly+(U-K)*lead.diff(U)+E*lead.diff(E), 2*lead)

    check_parity(at(terminal, large), t, L)
    check_parity(at(terminal, e_chart), s, 1)
    low = at(velocity, {Q: 0, G: -32, t: 0, k: K, u: 2-K, v: 0})
    equals(low, 262144*K*(K+1)*(K+2))
    near = at(velocity, {Q: s-1, G: -16*(1+s), k: s, u: s, v: 0, t: 0})
    equals(near, 786432*s**5*(s+1))
    e_velocity = at(velocity, e_chart)-at(denominator, e_chart)*s**3*V
    ff = a*(1-a)
    winding = {K: a, U: 1, F: ff, V: 2*(1-a)*ff, T: 0, E: -16}
    equals(at(sp.expand(e_velocity).coeff(s, 6), winding), 65536*a*(a+2)*(a+3))
    small = {Q: s-1, k: s*K, u: s*K+s*s*N, v: s*s*F, t: s*T, G: -8*(1+s)*X}
    small_terminal = sp.Poly(at(terminal, small), s)
    assert all(small_terminal.nth(n) == 0 for n in range(8))
    equals(at(small_terminal.nth(8), {X: 2, T: 0, K: 1, F: -N}), 412316860416*(10-N))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    data = Path(__file__).resolve().with_name("fast_four_faces_physical.json")
    rows = read_effective(json.loads(data.read_text(encoding="utf-8"))["frames"]["qga"])
    euler_law(rows)
    initial_charts(rows)
    print("Verified all six effective profiles, the exact Euler law and the leading chart polynomials.")
