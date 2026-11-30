"""Fast real strain rotation at finite curvature, including a vanishing strain radius."""

from flint import fmpq_mpoly_ctx

from planar_axis_certificate import a as physical_a, names, p, p1, p2, torsions, w as physical_w
from spatial_contact_certificate import physical_strain_rows, ring as raw_ring, torsion_index


def powers(ex):
    jets = list(ex[3:7]+ex[torsion_index:torsion_index+4])
    return jets, sum(jets), sum((k % 4)*n for k, n in enumerate(jets))


def radial_row(row):
    left, right = p, torsions[0]
    first_l, first_m, second_m = p1, torsions[1], torsions[2]
    norm_rate = 2*(left*first_l+right*first_m)
    norm_second = 2*(left*p2+right*second_m+first_l**2+first_m**2)
    area = left*first_m-right*first_l
    corrected = row+8*norm_second-(4*physical_w+16*left)*norm_rate-8*physical_a**2*area
    derivative_terms = raw_ring.from_dict({ex: c for ex, c in corrected.to_dict().items()
                                           if any(ex[4:7]) or any(ex[torsion_index+1:torsion_index+4])})
    inverse_a = raw_ring.gens()[1]
    assert derivative_terms == -inverse_a**2*first_l


def rotor_coefficient(rows):
    ctx = fmpq_mpoly_ctx.get(("u", "z", "iz", "w", "b", "l", "m", "o", "c", "e", "f")
                             +tuple(names[9:torsion_index]))
    u, z, iz, w, b, l, m, o, c, e, f, *profile = ctx.gens()
    zero, one = ctx.constant(0), ctx.constant(1)
    jets = (l, -o*m, c*l, e*l-f*m, m, o*l, c*m, e*m+f*l)
    def reduce(poly):
        return ((poly % (u*u)) % (z*iz-1)) % (l*l+m*m-1)

    def evaluate(row, height, differentiate=False):
        total = zero
        for ex, value in row.to_dict().items():
            jet_powers, count, order = powers(ex)
            amplitude_power = count-order+height-2
            assert order <= height and amplitude_power >= 0
            if height-order > 1:
                continue
            z_power = (int(ex[0])-int(ex[1]))//2
            coeff = value*(z if z_power >= 0 else iz)**abs(z_power)
            coeff *= u**(height-order)*b**amplitude_power
            for power, parameter in zip(ex[9:torsion_index], profile):
                coeff *= parameter**power
            product = one
            for power, jet in zip(jet_powers, jets):
                product *= jet**power
            shear_power = int(ex[2])
            if not differentiate:
                total += reduce(coeff*w**shear_power*product)
                continue
            rate = 2*b*u*z_power*(w-b*l)*w**shear_power
            if shear_power:
                rate += b*u*shear_power*w**(shear_power-1)*(profile[0]+w*w-z*z+2*z*b*m)
            term = rate*product
            for k, power in enumerate(jet_powers):
                if not power:
                    continue
                assert k not in (3, 7)
                jet_term = power*jets[k+1]*w**shear_power
                for i, degree in enumerate(jet_powers):
                    jet_term *= jets[i]**(degree-int(i == k))
                term += jet_term
            total += reduce(coeff*term)
        return reduce(total)

    D, F, T = rows
    physical = [evaluate(D, 2), evaluate(D, 2, True), evaluate(F, 3), evaluate(T, 4)]
    state = list(ctx.gens())
    for k, row, pivot in zip((8, 9, 10), physical, (-16, -16, 16)):
        assert row.derivative(k) == pivot
        state[k] = zero
        state[k] = reduce(-row.compose(*state)/pivot)
    assert reduce(-iz*physical[3].compose(*state)/32) == u*(b*b*m-2*b*z)*o**3


def contact_rows(rows):
    left, right = p, torsions[0]
    v, t, h = torsions[1:4]
    raw = raw_ring.gens()
    third_l, inverse_a = raw[6], raw[1]
    expected = (
        (-16*(left*p2+right*t+p1*p1+v*v), -inverse_a**2*p1),
        (16*(left*h+p1*t-p2*v-third_l*right), inverse_a**2*t),
        (-32*physical_a**2*(p1*third_l+p2*p2+v*h+t*t), raw_ring.constant(0)),
    )
    for row, height, pair in zip(rows, (2, 3, 4), expected):
        parts = [dict() for _ in range(height+1)]
        for ex, value in row.to_dict().items():
            _, count, order = powers(ex)
            if count-order+height-2 == 0:
                parts[height-order][ex] = value
        actual = [raw_ring.from_dict(part) for part in parts]
        assert tuple(actual[:2]) == pair
        if height == 2:
            assert all(not sum(powers(ex)[0]) for ex in actual[2].to_dict())
        else:
            assert not any(actual[2:])


def contact_variations():
    ctx = fmpq_mpoly_ctx.get(("u", "l", "m", "r", "o", "y", "a", "k"))
    u, l, m, r, o, y, a, k = ctx.gens()
    zero = ctx.constant(0)
    d = y+2*r*o
    c = -(r*r+o*o)-u*a*(r*l-o*m)+u*u*k
    e = -3*(r*c+o*d)-u*a*(c*l-d*m)
    f = -r*d+o*c-u*a*(c*m+d*l)
    radial_rate = c-r*r+o*o
    velocity = (zero, r*l-o*m, r*m+o*l, radial_rate, y,
                f-o*c-r*d-2*radial_rate*o-2*r*y, -2*r*a, -2*r*k)
    def derivative(poly):
        return sum((poly.derivative(i)*rate for i, rate in enumerate(velocity)), zero)
    row = c*c+d*d+r*e+o*f
    assert row % u == y*y+4*r**4
    assert row.compose(u,l,m,u*r,o,u*a*l*o,a,k) % (u**3) == -u*u*o*o*k
    expected = [(-m*o**2*y*a, u*l*m*o**3*a*a), (-l*o**3*y*a, u*l*l*o**4*a*a)]
    for i, (linear, constant) in enumerate(expected):
        next_row = derivative(row)
        combination = (next_row+(8+2*i)*r*row)/u
        first = ctx.from_dict({ex: v for ex, v in combination.to_dict().items()
                               if ex[0] == 0 and ex[3]+ex[5] <= 1})
        second = ctx.from_dict({ex: v for ex, v in combination.to_dict().items()
                                if ex[0] == 1 and ex[3]+ex[5] == 0})
        assert (first, second) == (linear, constant)
        row = next_row


if __name__ == "__main__":
    physical = physical_strain_rows()
    radial_row(physical[0])
    rotor_coefficient(physical)
    contact_rows(physical)
    contact_variations()
    print("Verified the finite-curvature fast rotation, contact variations and radial identity.")
