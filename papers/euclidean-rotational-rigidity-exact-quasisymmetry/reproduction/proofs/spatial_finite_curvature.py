"""Full-profile boundary and compactness obstructions on a finite curvature interval."""

from flint import fmpq, fmpq_mpoly_ctx

from planar_axis_certificate import names
import spatial_homogeneous_certificate as homogeneous
from spatial_contact_certificate import grading, physical_strain_rows, torsion_index
from spatial_ordinary_exclusion import exclude_torsion_chart
from spatial_phase_poles import verify_large_slope_angular_limit
from spatial_torsion_escape import physical_center
from spatial_uniform_curvature import polar_terms


def physical_boundary(rows, field):
    """Compute the coefficient of xi before the last division by xi, at arbitrary j=1/z."""
    ctx = fmpq_mpoly_ctx.get(("W", "L", "M", "r", "o", "c", "d", "e", "f", "j")
                             +tuple(names[9:torsion_index]))
    w, l, m, r, o, c, d, e, f, j, *profile = ctx.gens()
    zero = ctx.constant(0)
    first = (l, r*l-o*m, c*l-d*m, e*l-f*m)
    second = (m, r*m+o*l, c*m+d*l, e*m+f*l)

    def coefficient(row, height, order, lower_weight):
        total = zero
        for ex, value in row.to_dict().items():
            defect = height-grading(ex)[2]//2
            power = defect+(int(ex[0])-int(ex[1]))//2
            if bool(defect) != lower_weight or power != order:
                continue
            term = value*j**defect*w**int(ex[2])
            for k, parameter in zip(ex[9:torsion_index], profile):
                term *= parameter**int(k)
            for k in range(4):
                term *= first[k]**int(ex[3+k])*second[k]**int(ex[torsion_index+k])
            total += term
        return total

    D, F, T = rows
    d0 = coefficient(D, 4, 0, False)
    correction_d = coefficient(D, 4, 2, True)
    pole_f = coefficient(F, 5, -1, False)
    correction_f = coefficient(F, 5, 1, True)
    pole_t = coefficient(T, 7, -1, False)
    t0 = coefficient(T, 7, 0, False)
    correction_t = coefficient(T, 7, 1, True)
    velocity = (w*w, first[1], second[1], c-r*r+o*o, d-2*r*o, e-r*c+o*d,
                f-o*c-r*d, zero, zero, -2*j*(w-l))

    def derivative(poly):
        return sum((poly.derivative(k)*rate for k, rate in enumerate(velocity) if rate), zero)

    pivot = 16*(l*l+m*m)
    radial_third = (derivative(correction_d)+4*(w-l)*correction_d
                    +profile[0]*j*j*d0.derivative(0))*pivot+derivative(d0).derivative(5)*correction_d
    angular_third = -(correction_f*pivot+pole_f.derivative(5)*correction_d)
    numerator = (correction_t*pivot**2+pole_t.derivative(5)*correction_d*pivot
                 +pole_t.derivative(7)*radial_third+t0.derivative(8)*angular_third)
    assert [len(poly.to_dict()) for poly in (correction_d, radial_third, angular_third, numerator)] == [
        13, 70, 42, 216]

    h = homogeneous
    radial = field[4]+h.r*h.r-h.o*h.o
    angular = field[5]+2*h.r*h.o
    third_r = h.diff(radial, field)+h.r*radial-h.o*angular
    third_a = h.diff(angular, field)+h.o*radial+h.r*angular
    # Use the free target slot d for the translated coordinate Y during the substitution.
    boundary = (zero, w, l, m, r, o, d, zero, zero, zero, zero)
    solved = [pol.compose(*boundary) for pol in (radial, angular, third_r, third_a)]
    assert not numerator.compose(w, l, m, r, o, *solved, j, *profile)


def constant_amplitude(field, constraint):
    h = homogeneous
    at_boundary = {"Z": h.zero, "W": h.zero}
    assert h.specialize(field[4], at_boundary) == 2*h.r*(h.l-h.r)
    at_boundary["r"] = h.zero
    g = h.o+2*h.m
    rate = h.y+8*h.l*h.m+5*h.l*h.o/2
    assert h.specialize(h.diff(g, field), at_boundary) == rate
    assert not h.specialize(h.diff(rate, field), at_boundary)
    at_boundary["Y"] = h.y-rate
    assert h.specialize(constraint, at_boundary) == (g*g-2*h.strain_norm)*(4*h.l*h.l+h.m*h.o)


def amplitude_maximum():
    ctx = fmpq_mpoly_ctx.get(("W", "L", "r"))
    w, l, r = ctx.gens()
    o2 = 21*w*w/8+5*w*l/2+13*w*r/4-4*l*l+7*l*r-8*r*r
    field = (-18*w*r/5, -o2, -3*w*w/4+w*l/2-29*w*r/20+2*l*r-3*r*r)
    cubic = w*(395*w*w-330*w*l+1517*w*r-1040*l*r+1456*r*r)/20
    quartic = sum((cubic.derivative(i)*rate for i, rate in enumerate(field)), ctx.constant(0))
    direction = (1, fmpq(79, 66), 0)
    assert cubic(*direction) == 0 and quartic(*direction) == -fmpq(68561, 17424)
    zero = ctx.constant(0)
    assert [rate.compose(zero, l, zero) for rate in field] == [zero, 4*l*l, zero]


if __name__ == "__main__":
    raw_rows = physical_strain_rows()
    polar_terms(raw_rows)
    physical_center(raw_rows)
    field, constraints = homogeneous.build_system(4)
    physical_boundary(raw_rows, field)
    verify_large_slope_angular_limit(constraints)
    exclude_torsion_chart(field, constraints)
    constant_amplitude(field, constraints[0])
    amplitude_maximum()
    print("Verified the full finite-curvature boundary, the constant-amplitude flow and the second scaling.")
