"""Certify the finite fibres and the scale limit of the common-kernel axis equations."""
import argparse
from itertools import product
from math import factorial
import subprocess

from flint import fmpq_mpoly_ctx
import sympy as sp

from common_kernel_algebraic import (
    A, a0, e, f, h, lam, m, mixed_drift, monomials, p, p1, p2, t, t1, t2, w, z,
)


def angular_coefficients(mixed):
    """Extract the terms controlling both roots of the monic acceleration equation."""
    d = p*p + t*t
    energy = z*(h*w - p)
    up, ut = t/d, -p/d
    vp = (p*energy + (2*d + z)*t*t)/d
    vt = (t*energy - (2*d + z)*p*t)/d

    def angular(x):
        return up*x.diff(p) + ut*x.diff(t)

    def drift(x):
        return (2*z*p*x.diff(z) + (e + t/(2*z))*x.diff(w)
                + vp*x.diff(p) + vt*x.diff(t))

    derivatives = [(vp, up), (vt, ut),
                   (drift(vp), angular(vp) + drift(up), angular(up)),
                   (drift(vt), angular(vt) + drift(ut), angular(ut))]
    j = sp.Symbol("j")
    poly = sp.Poly(mixed, p1, t1, p2, t2)
    assert all(c + k <= 1 for (a, b, c, k), _ in poly.terms())
    acceleration = (up*mixed.diff(p2) + ut*mixed.diff(t2)).subs({p1: vp + up*j, t1: vt + ut*j})
    assert sp.cancel(acceleration - (j + z*t - (m + t)*d)/(z*z*d)) == 0

    coefficients = {2: [], 3: []}
    for powers, coeff in poly.terms():
        factors = [row for row, n in zip(derivatives, powers) for _ in range(n)]
        weight = sum(len(row) - 1 for row in factors)
        assert weight <= 3
        if weight < 2:
            continue
        for indices in product(*(range(len(row)) for row in factors)):
            degree = sum(indices)
            if degree in coefficients:
                coefficients[degree].append(coeff*sp.prod(row[i] for row, i in zip(factors, indices)))
    assert sp.cancel(sum(coefficients[3])) == 0
    second = sp.cancel(sum(coefficients[2]))
    assert sp.cancel(second + (h*z*w + p*d)/(z*z*d*d)) == 0
    cubic = sp.cancel(z*z*d*angular(second))
    assert cubic == -t/d and sp.cancel(angular(cubic) - p/d**2) == 0


def principal_numerator(z, p, t, j, k, b):
    """Numerator of the scale-one mixed primitive, with denominator z² (p²+t²)²."""
    d = p*p + t*t
    return (d*(j + (z - d)*t)*k - (b*z + p*d)*j*j
            - 2*z*t*(b*(4*d + z) + p*d)*j - z**3*b**3
            + p*z*z*(2*z - d)*b*b
            - z*d*(6*p**4 + 16*p*p*t*t - 37*p*p*z + 10*t**4 - 27*t*t*z + z*z)*b
            + 2*p*d*d*(d + z)**2)


def principal_drift(mixed, lower):
    """Compare the projected primitive and the source with the unscaled curl rows."""
    c03, c12 = sp.symbols("c03 c12")
    ts = (h*z*w - p*p1 - p*z)/t
    tss = (h*(2*p*z*w + z*e + t/2) - p1*p1 - p*p2 - p1*z - 2*p*p*z - ts**2)/t
    variables = (z, p, p1, p2, t, w)

    def layers(terms, weights):
        pieces = {}
        for powers, coeff in terms.items():
            degree = sum(a*b for a, b in zip(powers, weights))
            term = coeff*sp.prod(a**n for a, n in zip(variables, powers))
            pieces[degree] = pieces.get(degree, 0) + term
        return pieces

    terms = [monomials(row.xreplace({t1: ts, t2: tss}), variables) for row in (mixed, lower)]
    raw, source = [layers(row, (2, 1, 2, 3, 1, 1)) for row in terms]
    assert max(raw) == 3 and sp.expand(raw[3] - 3*(e*f*f - 8*lam)*w**3) == 0
    assert sp.expand(raw[2] + 9*c03*e*w*w) == 0
    assert max(source) == 2 and sp.expand(source[2] - 3*h*w*w/2) == 0

    b = h*w
    d = p*p + t*t
    ts0 = (z*b - p*p1 - p*z)/t
    tss0 = (2*p*z*b - p1*p1 - p*p2 - p1*z - 2*p*p*z - ts0*ts0)/t
    j = t*p1 - p*ts0 - (2*d + z)*t
    k = t*p2 - p*tss0 - (4*p*p1 + 4*t*ts0 + 2*p*z)*t - (2*d + z)*ts0 + 6*b*z*t
    shift = (-3*A*h - 3*a0*e*h/2 - 6*c12*e)*w
    expected = principal_numerator(z, p, t, j, k, b)/(z*z*d*d)
    assert sp.cancel(raw[1] - shift - expected) == 0

    # On the unsheared limiting solution, check both subsequent powers of 1/r.
    j, n = sp.symbols("j n")
    rotation = j + (2*d + z)*t
    ps, ts = (-p*p*z + t*rotation)/d, (-t*p*z - p*rotation)/d
    pss = 2*z*p*ps.diff(z) + ps*ps.diff(p) + ts*ps.diff(t)
    state = {p1: ps, p2: pss, w: 0}
    first = 2*m*p*j/z**2 + 2*(a0 - 4*m)*p*(j + 2*t*(d + z))/(z*d)
    assert sp.cancel(raw[0].xreplace(state) - first) == 0
    second = raw[-1] + raw[1].diff(p2)*e*h*z*p/d
    expected = -e*h*p*(3*d + z)/(z*d) - 2*m*m*p*(d + z)/z**2
    assert sp.cancel(second.xreplace(state) - expected) == 0

    # Independent large-shear limit at fixed curvature, torsion and curvature speed.
    fast, fast_source = [layers(row, (0, 0, 1, 2, 0, 1)) for row in terms]
    assert max(fast) == 3 and max(fast_source) == 2
    ps, ts = (p + t*j)/d, (t - p*j)/d
    pss = ps*ps.diff(p) + ts*ps.diff(t) + n*ps.diff(j)
    raw_leading = fast[3].xreplace({p1: ps, p2: pss, w: 1/(h*z)})
    expected = (j*n/d - (j*j + 1)/d**2)/z**2 + 3*(e*f*f - 8*lam)/(h*z)**3
    assert sp.cancel(raw_leading - expected) == 0

    # At one weight below the fastest flow, only one nonconstant term carries
    # an extra power of 1/r. Its rapid derivative vanishes identically.
    joint = {}
    for powers, coefficient in terms[0].items():
        speed = sum(a*b for a, b in zip(powers, (0, 0, 1, 2, 0, 1)))
        scale = sum(a*b for a, b in zip(powers, (2, 1, 2, 3, 1, 1)))
        if speed >= 2:
            monomial = coefficient*sp.prod(q**i for q, i in zip(variables, powers))
            joint[scale, speed] = joint.get((scale, speed), 0) + monomial
    assert set(joint) == {(0, 2), (1, 2), (1, 3), (2, 2), (3, 3)}
    ps, ts = (p*z + t*j)/d, (t*z - p*j)/d
    pss = ps*ps.diff(p) + ts*ps.diff(t) + n*ps.diff(j)
    assert sp.cancel(joint[0, 2].xreplace({p1: ps, p2: pss, w: 1/h}) + m*n/z**2) == 0


phase_ring = fmpq_mpoly_ctx.get(("z", "p", "t", "j", "k", "b"))


def differentiate_numerator(u, power_d, *, centre=False):
    z, p, t, j, k, b = phase_ring.gens()
    if centre:
        k = b = phase_ring.constant(0)
    d = p*p + t*t
    vector = (2*z*p*d, p*z*(b - p) + t*(j + (2*d + z)*t),
              t*z*(b - p) - p*(j + (2*d + z)*t), d*(k - 6*b*z*t))
    return (sum(u.derivative(i)*v for i, v in enumerate(vector))
            - (4*p*d + 2*power_d*z*(b - p))*u)


def fibre_rows():
    """Generate exact numerators for the first seven derivatives at z=p=t=1."""
    fibre = fmpq_mpoly_ctx.get(("j", "k", "b"))
    u = principal_numerator(*phase_ring.gens())
    rows = []
    for power_d in range(2, 9):
        u = differentiate_numerator(u, power_d)
        values = {}
        for powers, coefficient in u.to_dict().items():
            key = powers[3:]
            values[key] = values.get(key, 0) + coefficient
        rows.append(fibre.from_dict(values))
    return rows


def exceptional_shear_chart(rows):
    """Resolve the two complex roots on the large-shear boundary at the calibration."""
    u, v, beta = sp.symbols("u v beta")
    equations = []
    for order, row in enumerate(rows[:3], 1):
        layers = [sp.S.Zero]*3
        for (a, b, c), coefficient in row.to_dict().items():
            difference = order + 3 - a - 2*b - c
            assert difference >= 0
            if difference < len(layers):
                layers[difference] += sp.Rational(str(coefficient))*u**a*v**b/2**(order + 2)
        scale = sp.Rational((-1)**(order + 1)*factorial(order + 1), 4)
        assert sp.expand(layers[0] - scale*((u - v)**2 + 1)) == 0
        if order == 1:
            layers[2] += beta
            first = layers
            equations.append((first[0], first[1]))
        else:
            equations.append(tuple(sp.expand(layers[i] - 2*scale*first[i]) for i in (1, 2)))
    for sign in (sp.I, -sp.I):
        special = {u: sign, v: 0}
        cut = [sp.Poly(F.subs(u, v + sign), v, extension=sp.I) for F, _ in equations[1:]]
        assert cut[0].gcd(cut[1]).monic().as_expr() == v
        jacobian = sp.Matrix([[F.diff(u).subs(special), F.diff(v).subs(special), first_order.subs(special)]
                              for F, first_order in equations])
        minor = jacobian[:2, :2].det()
        assert minor != 0 and sp.simplify(jacobian.det()/minor - 3*sign) == 0

    # Check that the first corrections vanish on the two boundary sections for
    # every nearby base point, retaining z,p,t as polynomial indeterminates.
    z, p, t, j, k, b = phase_ring.gens()
    numerator = principal_numerator(z, p, t, j, k, b)
    for order in range(1, 4):
        numerator = differentiate_numerator(numerator, order + 1)
        parts = [phase_ring.constant(0), phase_ring.constant(0)]
        for (zi, pi, ti, ji, ki, bi), value in numerator.to_dict().items():
            if not ki and ji + bi == order + 2:
                signed = value if ji % 4 < 2 else -value
                parts[ji % 2] += signed*z**(zi + ji)*p**pi*t**ti
        if order == 1:
            first_parts = parts
        else:
            factor = (-2*z)**(order - 1)*(factorial(order + 1)//2)
            assert all(current == factor*first for current, first in zip(parts, first_parts))


def second_order_obstruction():
    """Eliminate the three unknown second-order corrections at both limiting roots."""
    z, p, t, j, k, b = phase_ring.gens()
    d = p*p + t*t
    x = sp.Symbol("x")
    quadratic = x*x + 2*x - 36

    def on_centre(poly):
        return phase_ring.from_dict({key: c for key, c in poly.to_dict().items() if key[4:] == (0, 0)})

    def at_sample(poly, power_d):
        values = {}
        for (_, _, _, exponent, ki, bi), coefficient in poly.to_dict().items():
            if not ki and not bi:
                values[exponent] = values.get(exponent, 0) + coefficient
        return sum(sp.Rational(str(c))*x**i for i, c in values.items())/2**power_d

    def reduce(poly):
        return sp.rem(poly, quadratic, x)

    u = principal_numerator(z, p, t, j, k, b)
    first_m = d*(2*p*(d - 4*z)*j - 16*z*p*t*(d + z))
    first_a = d*(2*p*z*j + 4*z*p*t*(d + z))
    second_h = -p*(3*d + z)*z*d
    second_m = -2*p*(d + z)*d*d
    j_m, j_a = -(22*x + 96)/37, (5*x + 42)/37
    gradients, corrections = [], []
    for power_d in range(2, 7):
        # The second-order change of the physical vector field on the centre,
        # divided by eh, is d/db + 2zt d/dk.
        source = d*on_centre(u.derivative(5) + 2*z*t*u.derivative(4))
        u = differentiate_numerator(u, power_d)
        first_m, first_a, second_m = [
            differentiate_numerator(v, power_d, centre=True) for v in (first_m, first_a, second_m)]
        second_h = differentiate_numerator(second_h, power_d, centre=True) + source
        order = power_d + 1
        gradients.append([reduce(at_sample(u.derivative(i), order)) for i in (3, 4, 5)])
        fm, fa = at_sample(first_m, order), at_sample(first_a, order)
        assert reduce(fm + j_m*at_sample(u.derivative(3), order)) == 0
        assert reduce(fa + j_a*at_sample(u.derivative(3), order)) == 0
        f_jj = at_sample(u.derivative(3).derivative(3), order)
        corrections.append([reduce(v) for v in (
            at_sample(second_h, order),
            at_sample(second_m, order) + j_m*fm.diff(x) + j_m**2*f_jj/2,
            j_m*fa.diff(x) + j_a*fm.diff(x) + j_m*j_a*f_jj,
            j_a*fa.diff(x) + j_a**2*f_jj/2)])
    jacobian = sp.Matrix(gradients)
    assert reduce(jacobian[1:4, :].det()) == 741424968*x + 5246585298
    data = sp.Matrix(corrections)
    minors = [reduce(jacobian[1:5, :].row_join(data[1:5, i]).det()) for i in range(4)]
    assert minors == [-54787933567872*x - 387994915467450, 0, 0, 0]
    assert sp.gcd(minors[0], quadratic) == sp.gcd(reduce(jacobian[1:4, :].det()), quadratic) == 1


def verify_fibre(rows, singular):
    j, k = sp.symbols("j k")
    first_three = []
    for row in rows[1:4]:
        values = {}
        for (a, b, _), coefficient in row.to_dict().items():
            assert coefficient.denominator == 1
            values[a, b] = values.get((a, b), 0) + sp.Integer(int(coefficient))
        first_three.append(sp.Poly.from_dict(values, (j, k)).as_expr())
    basis = sp.groebner(first_three, k, j, order="grevlex", domain=sp.QQ)
    assert list(basis) == [1]

    # Verify both inclusions over the rationals, retaining b as an indeterminate.
    polynomials = ",".join(str(row) for row in rows[1:])
    script = f"""
ring R=0,(j,k,b),dp;
ideal rows={polynomials};
ideal target=b,k,j^2+2*j-36;
ideal actualGB=std(rows);
ideal targetGB=std(target);
if (size(reduce(rows,targetGB))==0 && size(reduce(target,actualGB))==0)
{{print("FIBRE_IDEAL_VERIFIED");}}
quit;
"""
    result = subprocess.run([singular, "-q"], input=script, text=True, capture_output=True, check=True)
    if "FIBRE_IDEAL_VERIFIED" not in result.stdout.splitlines():
        raise ArithmeticError(result.stdout[-1200:] + result.stderr[-600:])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--singular", default="Singular", help="Singular executable for the rational ideal equality")
    args = parser.parse_args()
    mixed, lower = mixed_drift()
    angular_coefficients(mixed)
    principal_drift(mixed, lower)
    rows = fibre_rows()
    verify_fibre(rows, args.singular)
    exceptional_shear_chart(rows)
    second_order_obstruction()
    print("Verified the projected equation, the exact fibre ideal, both complex shear charts and both finite second-order obstructions.")
