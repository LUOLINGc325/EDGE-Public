"""Exact phase-dimension certificate for the universal spatial-axis equations."""

from math import comb

from flint import fmpq_mpoly_ctx, nmod_mat, nmod_mpoly_ctx

from planar_axis_certificate import names
from spatial_arclength_certificate import reduced_rows
from spatial_phase_certificate import curvature_leading_form


variables = ("Z", "W", "L", "M", "r", "o", "Y", "c", "d", "e", "f")
ring = fmpq_mpoly_ctx.get(variables)
z, w, l, m, r, o, y, c, d, e, f = ring.gens()
zero = ring.constant(0)
strain_norm = l*l + m*m
free_field = (
    2*z*(w-l), w*w-z*z+2*z*m, r*l-o*m, r*m+o*l,
    c-r*r+o*o, d-2*r*o, zero, e-r*c+o*d, f-o*c-r*d, zero, zero,
)


def diff(poly, flow):
    return sum((poly.derivative(i)*value for i, value in enumerate(flow) if value), zero)


def specialize(poly, replacements):
    images = [replacements.get(name, gen) for name, gen in zip(variables, ring.gens())]
    return poly.compose(*images)


def physical_to_strain(poly):
    """Substitute P=W-L and Θ=Z-M and return the numerator and its Z denominator."""
    def jets(value):
        first = diff(value, free_field)
        second = diff(first, free_field)
        return value, first, second, diff(second, free_field)

    torsion_index = names.index("tau")
    jets_p, jets_t = jets(w-l), jets(z-m)
    terms = poly.to_dict()
    denominator_power = max([0] + [(int(key[1])-int(key[0]))//2 for key in terms])
    numerator = zero
    for key, coefficient in terms.items():
        z_power = int(key[0])-int(key[1])
        assert z_power % 2 == 0
        assert not any(key[7:torsion_index]) and not any(key[torsion_index+4:])
        term = coefficient * w**int(key[2]) * z**(z_power//2 + denominator_power)
        for i in range(4):
            term *= jets_p[i]**int(key[3+i]) * jets_t[i]**int(key[torsion_index+i])
        numerator += term
    return numerator, z**denominator_power


def build_system(order=7):
    rows = []
    for row, weight in zip(reduced_rows(), (4, 5, 7)):
        numerator, denominator = physical_to_strain(curvature_leading_form(row, weight))
        rows.append((numerator/strain_norm, denominator))
    (D, denominator_d), (F, denominator_f), (T, denominator_t) = rows
    D = D/denominator_d
    assert D.derivative(7) == -16
    c0 = specialize(D, {"c": zero})/16
    dD = diff(D, free_field)
    assert dD.derivative(9) == -16
    e0 = specialize(dD, {"c": c0, "e": zero})/16
    assert F.derivative(10) == 16*denominator_f
    f0 = -specialize(F, {"c": c0, "e": e0, "f": zero})/(16*denominator_f)
    quadratic = -specialize(T, {"c": c0, "e": e0, "f": f0})/(32*z*denominator_t)
    assert quadratic.derivative(8).derivative(8) == 2
    translation = -specialize(quadratic.derivative(8), {"d": zero})/2
    assert translation == 2*r*o+((w+l)*o+(3*w+16*l-7*r)*m+9*z*w-28*z*l)/2

    field = [specialize(value, {"c": c0, "e": e0, "f": f0}) for value in free_field]
    field[6] = field[8] - diff(translation, field)
    field = [specialize(value, {"d": y+translation}) for value in field[:7]] + [zero]*4
    assert field[4] == -2*r*r+(w/2+2*l)*r+z*o/2+w*l/2+3*z*m/2-z*z
    constraints = [specialize(quadratic, {"d": y+translation})]
    for _ in range(order):
        constraints.append(diff(constraints[-1], field))
    assert all(max(poly.degrees()[7:]) <= 0 for poly in field+constraints if poly)
    expected = [61, 147, 293, 527, 914, 1492, 2358, 3603]
    assert [len(row.to_dict()) for row in constraints[:8]] == expected[:order+1]
    for i, row in enumerate(constraints):
        assert all(sum(exponents)+exponents[6] == 4+i for exponents in row.to_dict())
    return field, constraints


def verify_null_components(field, constraint):
    """Work with x=σZ, b=σω and v=σY, for either square root σ of -1."""
    base = fmpq_mpoly_ctx.get(("x", "w", "l", "r"))
    x, w, l, r = base.gens()
    b = r+2*(l+x)
    v = (6*l*l+11*l*x+2*w*l-3*w*x-(4*l+x)*r-4*r*r)/2
    quadric = r*(4*l+w-x)+l*(w+x)

    def restrict(poly, extra_sigma=0):
        result = base.constant(0)
        for k, coefficient in poly.to_dict().items():
            phase = int(k[0]+k[3]+k[5]+k[6]+extra_sigma)
            assert phase % 2 == 0
            sign = (-1)**(phase//2 + int(k[0]+k[5]+k[6]))
            term = sign * coefficient * x**int(k[0]) * w**int(k[1])
            result += term * l**int(k[2]+k[3]) * r**int(k[4]) * b**int(k[5]) * v**int(k[6])
        return result

    vector = [restrict(field[i], int(i == 0)) for i in (0, 1, 2, 4)]
    assert vector[:3] == [2*x*(w-l), w*w+x*x+2*x*l, -2*l*(l+x)]
    def along_graph(poly):
        return sum((poly.derivative(i)*rate for i, rate in enumerate(vector)), base.constant(0))

    assert along_graph(quadric) % quadric == 0
    assert (along_graph(b)-restrict(field[5], 1)) % quadric == 0
    assert (along_graph(v)-restrict(field[6], 1)) % quadric == 0
    assert (restrict(field[3], 1)+vector[2]) % quadric == 0
    assert restrict(constraint) % quadric == 0


def monomials(degree, variable_count):
    if variable_count == 1:
        yield (degree,)
        return
    for first in range(degree+1):
        for tail in monomials(degree-first, variable_count-1):
            yield (first,)+tail


def verify_projective_section(constraints):
    """Bound the Hilbert function of a generic codimension-two section in degree 16."""
    prime, degree = 1009, 16
    ambient = nmod_mpoly_ctx.get(variables[:7], prime)
    section = nmod_mpoly_ctx.get(("a", "b", "c", "d", "e"), prime)
    coords = section.gens()
    coefficients = ((967, 499, 994, 662, 224), (976, 460, 678, 673, 390))
    linear = [sum(c*x for c, x in zip(row, coords)) for row in coefficients]
    images = linear + list(coords[:4]) + [coords[4]**2]
    forms = []
    for poly in constraints:
        terms = {
            k[:7]: (int(value.p)*pow(int(value.q), -1, prime)) % prime
            for k, value in poly.to_dict().items()
        }
        forms.append(ambient.from_dict(terms).compose(*images))
    assert [f.total_degree() for f in forms] == list(range(4, 12))

    basis = {v: i for i, v in enumerate(monomials(degree, 5))}
    columns = sum(comb(degree-int(f.total_degree())+4, 4) for f in forms)
    matrix = nmod_mat(len(basis), columns, prime)
    column = 0
    for form in forms:
        terms = [(tuple(map(int, k)), int(v)) for k, v in form.to_dict().items()]
        for multiple in monomials(degree-int(form.total_degree()), 5):
            for (a, b, c, d, e), value in terms:
                key = (a+multiple[0], b+multiple[1], c+multiple[2], d+multiple[3], e+multiple[4])
                matrix[basis[key], column] = value
            column += 1
    assert matrix.nrows() == 4845 and column == matrix.ncols() == 6062
    assert matrix.rank() == 4837


def verify():
    field, constraints = build_system()
    verify_null_components(field, constraints[0])
    verify_projective_section(constraints)
    print("Exact null strata and the degree-16 section rank 4837/4845 verified.")


if __name__ == "__main__":
    verify()
