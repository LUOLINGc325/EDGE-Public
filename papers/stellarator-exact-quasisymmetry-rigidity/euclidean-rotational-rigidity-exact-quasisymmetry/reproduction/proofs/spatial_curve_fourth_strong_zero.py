"""Two fourth-order identities at bounded-shear, strong-p zeros of z."""

from flint import fmpq, fmpq_mpoly_ctx

from spatial_curve_fourth_finite_shear import Laurent, physical_curl_series


order = 11
names = ('i b A m k k2 P2 h30 h12 h03 h40 h22 h13 h04 h50 h41 h32 h23 h14 h05'.split()
         + [f'q{j}' for j in range(1, order+1)] + [f'v{j}' for j in range(order+1)])
ring = fmpq_mpoly_ctx.get(tuple(names))
generators = list(ring.gens())
(i, b, A, m, k, k2, P2, h30, h12, h03, h40, h22, h13, h04,
 h50, h41, h32, h23, h14, h05, *jets) = generators
one = ring.constant(1)
zero = ring.constant(0)


def reduce_coefficient(value):
    return value % (i*i+1)


class Series(Laurent):
    ring = ring
    zero = zero
    reduce_coefficient = staticmethod(reduce_coefficient)


def raw_coefficients():
    # a=sqrt(z), Xa=q(a), q(0)=i/4. Reconstruct w from its physical Riccati equation.
    q = [i/4, *jets[:order]]
    second_strain = jets[order:]
    w = [b]
    for j in range(order):
        rhs = sum((w[v]*w[j-v] for v in range(j+1)), zero)
        if j == 0:
            rhs += A
        if j == 4:
            rhs -= 1
        if j >= 2:
            rhs += 2*second_strain[j-2]
        known = sum((q[v]*(j+1-v)*w[j+1-v] for v in range(1, j+1)), zero)
        w.append(reduce_coefficient(-4*i*(rhs-known)/(j+1)))
    speed = Series(dict(enumerate(q)), order+1)
    shear = Series(dict(enumerate(w)), order+1)
    strain = Series(dict(enumerate(second_strain)), order+1)
    width, height = Series({1: one}), Series({-1: one})
    z = width*width
    assert not (speed*shear.derivative()-A-shear*shear+z*z-2*z*strain).terms
    profile = tuple(map(Series.scalar, (A, 0, 1, m, k, k2, P2, h30, 0, h12, h03,
                                        h40, 0, h22, h13, h04)))
    fifth = {(5-j, j): Series.scalar(v) for j, v in enumerate((h50, h41, h32, h23, h14, h05))}
    base, second, third, fourth = physical_curl_series(width, height, shear, z+m-strain, speed, profile, fifth)
    assert all(not v.terms for v in base.values())
    return second[1, 0], third[0, 2], third[2, 0], fourth[0, 3]


def verify():
    d, v, t, u = raw_coefficients()
    substitutions = []

    def substitute(poly, j, value):
        if not poly.derivative(j):
            return poly
        images = generators[:]
        images[j] = value
        return reduce_coefficient(poly.compose(*images))

    def current(poly):
        for slot, val in substitutions:
            poly = substitute(poly, slot, val)
        return poly

    def fix(poly, name):
        slot = names.index(name)
        poly = current(poly)
        slope = poly.derivative(slot)
        (power, co), = slope.to_dict().items()
        assert not any(power[1:])
        inv = (-i)**power[0]/co
        assert reduce_coefficient(slope*inv) == one
        value = reduce_coefficient(-inv*substitute(poly, slot, zero))
        assert not substitute(poly, slot, value)
        substitutions.append((slot, value))

    for j, name in ((-2, 'h30'), (-1, 'q3'), (0, 'q4'), (1, 'q5')):
        fix(d.at(j), name)
    fix(v.at(-3), 'v1')
    fix(d.at(2), 'q6')
    fix(v.at(-2), 'h22')
    assert current(u.at(-6)) == -fmpq(5, 16)*jets[0]
    print("The fourth physical curl forces [a](Xa)=0.", flush=True)
    fix(jets[0], 'q1')
    fix(d.at(3), 'q7')
    fix(t.at(-2), 'h40')
    assert current(u.at(-5)-b*v.at(-1)/24) == i*(A+2*b*b)/4
    print("The next fourth-minus-third coefficient equals i*(A+2*b^2)/4.", flush=True)
    # All remaining terms in the original leading D are even in b once q1=0 and A=-2b^2.
    d0 = d.at(-2)
    d0 = substitute(substitute(d0, names.index('q1'), zero), names.index('A'), -2*b*b)
    odd = (d0-substitute(d0, names.index('b'), -b))/2
    assert odd == -24*b**3*h03
    print("For real profiles and A>0 the conjugate shear values force h03=0.", flush=True)


def verify_real_profile():
    import spatial_curve_strong_zero_series as series
    from spatial_curve_strong_zero_contact import profile_constraints

    first, _, third, last = profile_constraints()
    shear = series.W0
    profile = dict(zip(series.pro, series.pars))
    images = list(series.G)
    for variable, value in ((series.U[0], series.zero), (profile['A'], -2*shear**2),
                            (profile['h03'], series.zero)):
        images[series.G.index(variable)] = value
    row = series.red((last-136*first).compose(*images))
    for idx, variable in enumerate(series.G):
        if variable != shear and variable not in series.pars:
            assert not row.derivative(idx)
    reflection = list(series.G)
    reflection[series.G.index(shear)] = -shear
    assert series.red((row-row.compose(*reflection))/2) == 10752*shear**3*profile['h13']
    print("The remaining real-profile odd part forces h13=0.", flush=True)
    images[series.G.index(profile['h13'])] = series.zero
    center_slope = third.derivative(series.G.index(series.M0))
    assert series.red((center_slope-2*first).compose(*images)) == 4*shear**2
    print("The leading second strain at a nonzero shear centre is uniquely fixed.", flush=True)


if __name__ == "__main__":
    verify()
    verify_real_profile()
