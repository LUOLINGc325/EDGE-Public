"""Physical profile restrictions at any bounded time slope over z=infinity."""
from sympy import I, Rational, Symbol, expand, symbols, sympify
from axis_profile_at_zero_curvature import (
    AlgebraicTorsionSection, OrbitExpansion, normalized, planar_rows, profile_conditions,
)


def conditions():
    orbit = OrbitExpansion(normalized(planar_rows(AlgebraicTorsionSection)), constant_torsion=True)
    names = {str(v): Symbol(str(v), real=True) for v in orbit.ring.gens()}
    names[str(orbit.i)] = I
    H = Symbol("H")
    slope = Symbol("slope")
    A, m, k1, h12, h03, h30, h04, h13, h22, P2, k2 = (
        names[n] for n in ("A", "m", "k1", "h12", "h03", "h30", "h04", "h13", "h22", "P2", "k2")
    )
    leading_values = {
        names[str(orbit.ys[0])]: slope,
        names[str(orbit.twist)]: m + I * (H - slope),
    }
    physical = []
    for row in profile_conditions(orbit):
        polynomial = sympify(str(row).replace("^", "**"), locals=names)
        physical.append(expand(polynomial.subs(leading_values, simultaneous=True)))

    cubic = physical[0]
    assert cubic == expand(
        8*I*H**3 + 16*m*H**2 + (8*I*(A-m**2) + 24*h03)*H + 8*A*k1 - 8*h12 + 15
    )
    h12_value = expand(cubic + 8*h12)/8
    second, third = [expand(row.subs(h12, h12_value)) for row in physical[1:]]
    assert all(not row.has(slope) for row in (cubic, second, third))
    assert not (second.has(h12) or third.has(h12))

    variables = (k2, P2, h13, h22, h30, h04)
    half = Rational(1, 2)
    for row, derivatives in (
        (second, (-half, -half, 6*I, 0, -36, -24*I*H)),
        (third, (0, 0, 12*H, -8, 24*(I*H+k1), 0)),
    ):
        for variable, derivative in zip(variables, derivatives):
            assert expand(row.diff(variable) - derivative) == 0

    v = symbols("v", real=True)
    assert cubic.subs(H, I*v).expand(complex=True).as_real_imag()[1] == 24*v*h03
    assert second.subs({H: I*v, h03: 0, h13: 0}).expand(complex=True).as_real_imag()[1] == 0
    imag_at_zero = third.subs(H,0).expand(complex=True).as_real_imag()[1]
    assert expand(imag_at_zero - 6*h03*(k1-4*m-8*A*m**2)) == 0
    return cubic, second, third


if __name__ == "__main__":
    rows = conditions()
    print("Three physical residuals after eliminating h12:", *(len(row.as_ordered_terms()) for row in rows))
    print("The cubic has no slope dependence. Both other rows also lose all slope dependence on the cubic.")
    print("The four real profile pivots have factors -1/2, 6, -8, and 24 Re(H).")
