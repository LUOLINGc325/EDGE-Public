"""Complete fast-circle compatibility for a rapidly rotating, vanishing strain."""

from math import factorial

from flint import fmpq_mpoly_ctx

from planar_axis_certificate import names
from spatial_contact_certificate import physical_strain_rows, torsion_index
from spatial_strain_speed import powers


def circle_projection(rows):
    ring = fmpq_mpoly_ctx.get(
        ("t", "u", "l", "n", "sigma", "z", "iz", "w", "h", "R")
        + tuple(names[9:torsion_index])
    )
    t, u, l, n, sigma, z, iz, w, h, radial, *profile = ring.gens()
    zero, one = ring.constant(0), ring.constant(1)

    def reduce(poly, time_degree=3):
        terms = {ex: a for ex, a in poly.to_dict().items()
                 if ex[0] <= time_degree and ex[1] <= 3}
        poly = ring.from_dict(terms)
        return ((poly % (l*l+n*n-1)) % (sigma*sigma-1)) % (z*iz-1)

    def time_coefficient(poly, degree):
        return ring.from_dict({(0,)+ex[1:]: a for ex, a in poly.to_dict().items()
                               if ex[0] == degree})

    def product(*factors, time_degree=3):
        result = one
        for factor in factors:
            result = reduce(result*factor, time_degree)
        return result

    # Integrate the physical z,w kinematics to order u^3 when b=h*u.
    int_l = l*(t-t**3/6)-sigma*n*t*t/2
    int_n = n*(t-t**3/6)+sigma*l*t*t/2
    z_t = z+2*h*u*u*z*w*t-2*h*h*u**3*z*int_l
    iz_t = iz-(z_t-z)*iz*iz
    w_t = w+h*u*u*(profile[0]+w*w-z*z)*t+2*h*h*u**3*z*int_n

    prepared_rows = []
    contact_value = zero
    for height, row in zip((2, 3, 4), rows):
        terms = []
        for ex, coeff in row.to_dict().items():
            jet_powers, count, order = powers(ex)
            amplitude_power = count-order+height-2
            speed_power = height-order+amplitude_power
            assert amplitude_power >= 0 and speed_power >= 0
            if speed_power > 3:
                continue
            raw_z_power = int(ex[0])-int(ex[1])
            assert raw_z_power % 2 == 0
            z_power = raw_z_power//2
            parameter = ring.constant(coeff)
            for k, variable in zip(ex[9:torsion_index], profile):
                parameter *= variable**int(k)
            shear_power = int(ex[2])
            if height == 2 and count == 0:
                contact_value += parameter*(z if z_power >= 0 else iz)**abs(z_power)*w**shear_power
            parameter *= u**speed_power*h**amplitude_power
            frozen = product(parameter, (z_t if z_power >= 0 else iz_t)**abs(z_power), w_t**shear_power)
            terms.append((frozen, jet_powers))
        prepared_rows.append(terms)

    fixed = dict(zip(names[9:torsion_index], profile))
    A, m, k1 = (fixed[key] for key in ("A", "m", "k1"))
    h12 = fixed["h12"]
    quadratic = 4*A*m-2*A*k1+2*h12-4
    constant = 4*A*A*m-2*A*A*k1-4*A*h12+5*A-6*fixed["h30"]
    conic = quadratic*(z*z+w*w)+12*A*fixed["h03"]*w+(4*A*m*m+4*m-k1)*z+constant
    assert reduce(z*contact_value-conic) == zero

    r = u*radial
    d = 2*r*sigma+u*iz*l*sigma/16
    jets = [[l, n], [r*l-sigma*n, r*n+sigma*l], [-d*n, d*l],
            [zero, zero], [zero, zero], [zero, zero]]

    def physical_row(index, degree):
        state = []
        for coordinate in range(2):
            for order in range(4):
                length = min(degree, 5-order)+1
                state.append(sum((t**i*jets[order+i][coordinate]/factorial(i)
                                  for i in range(length)), zero))
        cached_powers = {}
        total = zero
        for coeff, jet_powers in prepared_rows[index]:
            for i, power in enumerate(jet_powers):
                if power:
                    key = (i, power)
                    if key not in cached_powers:
                        cached_powers[key] = reduce(state[i]**power, degree)
                    coeff = product(coeff, cached_powers[key], time_degree=degree)
            total += coeff
        return reduce(total, degree)

    for order in range(2, 6):
        correction = time_coefficient(physical_row(0, order-2), order-2)*factorial(order-2)/16
        jets[order][0] = reduce(jets[order][0]+correction*l)
        jets[order][1] = reduce(jets[order][1]+correction*n)
        if order >= 3:
            correction = -time_coefficient(physical_row(1, order-3), order-3)*factorial(order-3)/16
            jets[order][0] = reduce(jets[order][0]-correction*n)
            jets[order][1] = reduce(jets[order][1]+correction*l)
    assert not physical_row(0, 3) and not physical_row(1, 2)

    vector = [sum((t**i*jets[i][coord]/factorial(i) for i in range(3)), zero) for coord in (0, 1)]
    norm = reduce(vector[0]**2+vector[1]**2, 2)
    inverse_norm = reduce(1-(norm-1)+(norm-1)**2, 2)
    constraint = product(-iz_t/32, inverse_norm, physical_row(2, 2), time_degree=2)
    c0, c1 = time_coefficient(constraint, 0), time_coefficient(constraint, 1)
    c2 = 2*time_coefficient(constraint, 2)
    projection = reduce(l*(c1+8*r*c0)-n*sigma*(c2+10*r*c1))
    # One u for the regularized rows P0,P1 and two more for their projection.
    angle_row = projection/u**3

    state = list(ring.gens())
    state[9] = radial-iz*l/16
    transported = reduce(angle_row.compose(*state))
    linear = radial*(-16*sigma*z*h-3*contact_value/8)
    harmonic = -9*sigma*h/8-5*iz*contact_value/128
    remainder = reduce(transported-linear*l-harmonic*n*n+iz*radial**2/8)
    assert not any(remainder.derivative(i) for i in (2, 3, 9))
    state = list(ring.gens())
    state[8] = zero
    assert reduce(remainder.compose(*state)-3*iz*contact_value/256) == zero
    state[8] = -sigma*iz*contact_value/32
    assert reduce(harmonic.compose(*state)+iz*contact_value/256) == zero


if __name__ == "__main__":
    circle_projection(physical_strain_rows())
    print("Verified the full-circle harmonic, contact determinant and radial square.")
