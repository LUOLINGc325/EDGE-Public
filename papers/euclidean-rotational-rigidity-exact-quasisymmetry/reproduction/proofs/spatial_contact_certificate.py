"""Full-profile forcing and exclusion of real weak-curvature strain contacts."""

from flint import fmpq_mpoly_ctx

from planar_axis_certificate import (
    A, a, h12, ia, k1, m, names, one, p, p1, p2, p3, p4, p5,
    relation, ring, torsions, w, zero,
)
from spatial_arclength_certificate import reduced_rows


slope_jets = (p, p1, p2, p3, p4, p5)
torsion_index = names.index("tau")


def strain_derivative(poly, forced_limit=False):
    """The p and tau jet slots here stand for the two free strain jet sequences."""
    base_slope = w if forced_limit else w-p
    shear_rate = w*w-a**4
    if not forced_limit:
        shear_rate += A+2*a*a*torsions[0]
    velocities = [(0, a*base_slope), (1, -ia*base_slope), (2, shear_rate)]
    velocities.extend((3+j, value) for j, value in enumerate(slope_jets[1:]))
    velocities.extend((torsion_index+j, value) for j, value in enumerate(torsions[1:]))
    return sum((poly.derivative(i)*v for i, v in velocities), zero) % relation


def physical_strain_rows():
    images = list(ring.gens())
    for start, jet in ((3, w-p), (torsion_index, m+a*a-torsions[0])):
        for order in range(4):
            images[start+order] = jet
            jet = strain_derivative(jet)
    rows = []
    for raw in reduced_rows():
        assert not any(raw.degrees()[7:9]) and not any(raw.degrees()[torsion_index+4:])
        rows.append(raw.compose(*images) % relation)
    assert [len(q.to_dict()) for q in rows] == [47, 245, 1083]
    return rows


def grading(exponents):
    jets = (exponents[3:9], exponents[torsion_index:])
    strain_degree = sum(map(sum, jets))
    jet_weight = sum((j+1)*int(n) for group in jets for j, n in enumerate(group))
    double_weight = int(exponents[0]-exponents[1]+2*(exponents[2]+jet_weight))
    return strain_degree, jet_weight, double_weight


def forcing(rows):
    chi = 2*h12-2*A*k1+4*A*m-4
    invariant = a*a+w*w*ia*ia
    quadratics = []
    bounds = ((1, 2, 4), (2, 3, 5), (3, 5, 7))
    sources = (chi*invariant, -5*chi*invariant**2/3, zero)
    for row, height, maxima, source in zip(rows, (4, 5, 7), bounds, sources):
        terms = row.to_dict()
        degrees = {k: grading(k) for k in terms}
        assert max(value[2] for value in degrees.values()) == 2*height
        assert [
            max(weight for count, _, weight in degrees.values() if count == j)
            for j in range(3)
        ] == [2*n for n in maxima]
        quadratic = ring.from_dict({
            k: v for k, v in terms.items() if degrees[k][0] == 2 and degrees[k][2] == 2*height
        })
        constant = ring.from_dict({
            k: v for k, v in terms.items() if degrees[k][0] == 0 and degrees[k][2] == 2*(height-3)
        })
        assert (constant-source) % relation == 0
        rotation = sum((
            slope_jets[j]*quadratic.derivative(torsion_index+j) -
            torsions[j]*quadratic.derivative(3+j) for j in range(4)
        ), zero)
        assert not rotation
        quadratics.append(quadratic)
    assert [len(q.to_dict()) for q in quadratics] == [10, 26, 50]
    return quadratics


def contact_structure(rows):
    """Verify that the exact contact equations determine the next jets linearly."""
    D, F, _ = rows
    contact = list(ring.gens())
    contact[3] = contact[torsion_index] = zero
    fixed_d = D.compose(*contact)
    first_jet = (4, torsion_index+1)
    for i, a in enumerate(first_jet):
        for j, b in enumerate(first_jet):
            assert fixed_d.derivative(a).derivative(b) == (-32 if i == j else 0)
    assert not any(fixed_d.degrees()[5:9]) and not any(fixed_d.degrees()[torsion_index+2:])
    drow = strain_derivative(D)
    frow = F
    for order in (2, 3, 4):
        indices = (3+order, torsion_index+order)
        for q in (drow, frow):
            at_zero = q.compose(*contact)
            assert not any(at_zero.degrees()[4+order:9])
            assert not any(at_zero.degrees()[torsion_index+order+1:])
            assert all(not at_zero.derivative(i).derivative(j) for i in indices for j in indices)
        drow = strain_derivative(drow)
        frow = strain_derivative(frow)


def verify_contact_obstruction(quadratics):
    D, F, T = quadratics
    coeffs = fmpq_mpoly_ctx.get(("W",))
    W, = coeffs.gens()
    unit = coeffs.constant(1)
    images = [coeffs.constant(0)]*len(names)
    images[:3] = [unit, unit, W]
    images[4] = unit

    # Take derivatives before fixing B=0, Z=1 and the direction and size of B'.
    drow = strain_derivative(D, forced_limit=True)
    frow = F
    for order in (2, 3, 4):
        i, j = 3+order, torsion_index+order
        radial = drow.compose(*images)
        angular = frow.compose(*images)
        if order == 2:
            angular -= 80*(1+W*W)/3
        jacobian = [[row.derivative(idx).compose(*images) for idx in (i, j)]
                    for row in (drow, frow)]
        assert jacobian == [[-16*(order+1), 0], [0, 16*(order-1)]]
        images[i] = -radial/jacobian[0][0]
        images[j] = -angular/jacobian[1][1]
        drow = strain_derivative(drow, forced_limit=True)
        frow = strain_derivative(frow, forced_limit=True)

    residual = T.compose(*images)
    next_residual = strain_derivative(T, forced_limit=True).compose(*images)
    assert residual == 4*(175*W*W-18)/9
    assert next_residual == 1400*W**3/3-1124*W/5
    assert residual.gcd(next_residual) == 1


if __name__ == "__main__":
    original = physical_strain_rows()
    contact_structure(original)
    verify_contact_obstruction(forcing(original))
    print("Full physical contact equations and coprime obstructions at every finite ratio verified.")
