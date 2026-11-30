"""Higher physical lift obstructions when the order-one real strain source vanishes."""

from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx

from planar_axis_certificate import A, a, h04, h12, h30, ia, k1, names, relation, ring, w as shear
from spatial_contact_certificate import grading, physical_strain_rows, strain_derivative, torsion_index
from spatial_forced_layer_certificate import (
    base_field, differentiate, forced, in_frame, iz, omega, physical_first_correction,
    reduce_frame, rho, solve_field, substitute, t, u, v, w, z, zero,
)
from spatial_real_boundary_certificate import det


def terms_at(row, height, order, count=None):
    """Specialize m=h03=0 and extract the indicated power of sqrt(epsilon)."""
    terms = {}
    for ex, coeff in row.to_dict().items():
        if ex[names.index("m")] or ex[names.index("h03")]:
            continue
        degree, _, double_weight = grading(ex)
        if 2*(height-3)-double_weight+3*degree == order and (count is None or count == degree):
            terms[ex] = coeff
    return ring.from_dict(terms)


def exact_sources(rows):
    D, F, T = rows
    equivalent = (D, (F+k1*D) % relation, (T+k1*shear*strain_derivative(D)) % relation)
    invariant = a*a+ia*ia*shear*shear
    second_f = 2*A*k1*k1-4*k1*h12+25*k1/6-12*h04
    assert [terms_at(row, h, 2) for row, h in zip(equivalent, (4, 5, 7))] == [
        -k1, second_f*invariant, ring.constant(0)]
    # The unused h30 slot temporarily represents chi. All remaining profile symbols cancel.
    chi = names.index("h30")
    images = list(ring.gens())
    images[names.index("h12")] = (h30+4)/2+A*k1
    at_zero = list(ring.gens())
    at_zero[chi] = ring.constant(0)
    sources = []
    for row, height in zip(equivalent, (4, 5, 7)):
        linear = terms_at(row, height, 3, 1)
        cubic = terms_at(row, height, 3, 3)
        assert linear+cubic == terms_at(row, height, 3)
        assert linear.degrees()[chi] == 0 and cubic.degrees()[chi] == 0
        linear, cubic = linear.compose(*images), cubic.compose(*images)
        assert 0 <= linear.degrees()[chi] <= 1
        assert all(linear.degrees()[j] == 0 for j in range(9, torsion_index) if j != chi)
        assert not any(cubic.degrees()[9:torsion_index])
        constant = in_frame(linear.compose(*at_zero), True)
        coefficient = in_frame(linear.derivative(chi), True)
        quotient = in_frame(cubic, True)/(u*u+v*v)
        sources.append((constant, coefficient, quotient))
    return sources


point = (1, 1, 0, 0, fmpq(3, 2), 0, fmpq(5, 4), 0, 0, 0, 0, 0, 0, 0)


def jet_matrix(equations, field, order, angular):
    field, first = solve_field(equations, field)
    rows = [first]
    for _ in range(order):
        rows.append(differentiate(rows[-1], field))
    assert all(not row(*point) for row in rows)
    matrix = []
    for row in rows:
        shifts = [row.derivative(i)(*point) for i in (3, 4, 5, 6)]
        source = row.derivative(13)
        shifts.extend([source.derivative(i)(*point) for i in (11, 12)] if angular else [source(*point)])
        matrix.append(shifts)
    return matrix


def cubic_matrix(base, sources, alpha):
    # Here (u,v) represents B itself and t represents the cubic-order perturbation.
    # The unperturbed value of Q is one on the orbit through the section point.
    equations = [reduce_frame(row+t*(quotient+16*forced*(alpha*constant+coefficient)))
                 for row, (constant, coefficient, quotient) in zip(base, sources)]
    field = base_field()
    field[0] -= 2*t*z*u
    field[1] += 2*t*iz*u
    field[2] += 2*t*z*v
    field[6] += 2*t*forced*((w*w*iz-z)*u+2*w*v)
    field[11], field[12] = rho*u-omega*v, omega*u+rho*v
    return jet_matrix(equations, field, 7, angular=True)


def verify():
    physical = physical_strain_rows()
    sources = exact_sources(physical)
    base = [substitute(row, {13: zero}) for row in physical_first_correction(physical)]
    D, F, T = base
    second = jet_matrix([D, F+16*t*forced, T], base_field(), 4, angular=False)
    assert fmpq_mat(second).det() == fmpq(-7376898375, 2097152)

    # First variations over the dual numbers depend affinely on alpha=1/chi.
    first, second = (cubic_matrix(base, sources, a0) for a0 in (0, 1))
    line = fmpq_mpoly_ctx.get(("alpha",))
    alpha, = line.gens()
    matrix = [[a0+alpha*(a1-a0) for a0, a1 in zip(row0, row1)]
              for row0, row1 in zip(first, second)]
    indices = ((0, 1, 2, 3, 4, 5), (0, 1, 2, 3, 4, 7), (0, 1, 2, 3, 5, 6))
    minors = [det([matrix[i] for i in subset], line.constant(1)) for subset in indices]
    assert minors[0].gcd(minors[1]).gcd(minors[2]) == 1
    print("The quadratic and cubic physical corrections exclude every exceptional profile with chi nonzero at x=0.")


if __name__ == "__main__":
    verify()
