"""Exclude the fast zero-fiber shear pole from the original four transverse orders."""

from flint import fmpq, fmpq_mpoly_ctx

from spatial_curve_fourth_finite_shear import Laurent, physical_curl_series


order = 9
names = ('sigma a ia A m k k2 P2 h30 h03 h40 h22 h04 h50 h41 h32 h23 h14 h05'.split()
         + [f'u{j}' for j in range(1, order+1)] + [f'v{j}' for j in range(1, order+1)])
ring = fmpq_mpoly_ctx.get(tuple(names))
generators = list(ring.gens())
(sigma, a, ia, A, m, k, k2, P2, h30, h03, h40, h22, h04,
 h50, h41, h32, h23, h14, h05, *jets) = generators
one = ring.constant(1)
zero = ring.constant(0)


def reduce_coefficient(p):
    return (p % (a*ia-1)) % (sigma*sigma+1)


class Series(Laurent):
    ring = ring
    zero = zero
    reduce_coefficient = staticmethod(reduce_coefficient)


def raw_coefficients():
    # x^2=1/(w-sigma*z), a^2=lim(zw). The last term of each input is unknown.
    unit = [one, *jets[:order]]
    inverse = [one]
    for j in range(1, order+1):
        inverse.append(reduce_coefficient(-sum((unit[k]*inverse[j-k] for k in range(1, j+1)), zero)))
    width = Series({1+2*j: a*v for j, v in enumerate(unit)}, 2*order+3)
    height = Series({-1+2*j: ia*v for j, v in enumerate(inverse)}, 2*order+1)
    coeff = [fmpq(5, 192)*ia**2, *jets[order:]]
    null = Series({2*j: v for j, v in enumerate(coeff)}, 2*order+2)
    z = width*width
    w = Series({-2: one})+sigma*z
    speed = (-Series.scalar(1)-(A+2*sigma*z*null)*Series({4: one}))*Series({-1: one})/2
    twist = m+Series({-2: sigma})-sigma*(speed*width.derivative()*height+null)
    h12 = fmpq(-7, 16)+A*k-2*A*m
    h13 = h03*(A*k-2*A*m+3*h12)-18*a*a
    profile = tuple(map(Series.scalar, (A, 0, 1, m, k, k2, P2, h30, 0, h12, h03,
                                        h40, 0, h22, h13, h04)))
    fifth = {(5-j, j): Series.scalar(v) for j, v in enumerate((h50, h41, h32, h23, h14, h05))}
    base, second, third, fourth = physical_curl_series(width, height, w, twist, speed, profile, fifth)
    assert all(not v.terms for v in base.values())
    for j, row in enumerate((second, third, fourth), 2):
        assert not row.get((j-2, 1), Series()).terms
    d, f = second[1, 0], third[0, 2]
    pivots = [(d.at(-4), 'v1'), (d.at(-2), 'v2'), (d.at(0), 'v3'),
              (f.at(-6), 'u1'), (d.at(2), 'v4'), (f.at(-4), 'u2')]
    return pivots, [fourth[0, 3].at(-12), fourth[1, 2].at(-14), fourth[3, 0].at(-18)]


def substitute(p, slot, value):
    if not p.derivative(slot):
        return p
    image = generators[:]
    image[slot] = value
    return reduce_coefficient(p.compose(*image))


def verify():
    pivots, remaining = raw_coefficients()
    substitutions = []

    def reduced(p):
        for slot, value in substitutions:
            p = substitute(p, slot, value)
        return p

    for p, name in pivots:
        slot = names.index(name)
        p = reduced(p)
        slope = p.derivative(slot)
        (power, coeff), = slope.to_dict().items()
        assert not any(power[3:])
        inv = reduce_coefficient((-sigma)**power[0]*ia**power[1]*a**power[2]/coeff)
        assert reduce_coefficient(inv*slope) == one
        value = reduce_coefficient(-inv*substitute(p, slot, zero))
        assert not substitute(p, slot, value)
        substitutions.append((slot, value))
        print(f"{name} has physical pivot {slope}", flush=True)
    assert [reduced(p) for p in remaining] == [v*ia**2 for v in (-1458, -4374, 5832)]
    print("The three original fourth-order coefficients times lim(z*w) are -1458, -4374, 5832.", flush=True)


if __name__ == "__main__":
    verify()
