"""Fourth physical curl at each isotropic, joint shear/torsion pole."""

from flint import fmpq, fmpq_mpoly_ctx

from spatial_curve_fourth_finite_shear import Laurent, physical_curl_series


names = ('sigma a ia A m k k2 P2 h30 h40 h22 h13 h04 h50 h41 h32 h23 h14 h05 '
         'u1 u2 u3 u4 u5 u6 u7 n1 n2 n3 n4 n5 n6').split()
ring = fmpq_mpoly_ctx.get(tuple(names))
(sigma, a, ia, A, m, k, k2, P2, h30, h40, h22, h13, h04,
 h50, h41, h32, h23, h14, h05, *jets) = ring.gens()
one = ring.constant(1)
zero = ring.constant(0)


def reduce_coefficient(value):
    return (value % (a*ia-1)) % (sigma*sigma+1)


class Series(Laurent):
    ring = ring
    zero = zero
    reduce_coefficient = staticmethod(reduce_coefficient)


def joint_pole(eta_z, h_star, residue, obstruction):
    # y=1/(w-sigma*z), a^2=Z. The unknown part of every input is retained.
    width_coefficients = [one, *jets[:7]]
    inverse = [one]
    for j in range(1, len(width_coefficients)):
        inverse.append(reduce_coefficient(-sum((width_coefficients[v]*inverse[j-v]
                                                for v in range(1, j+1)), zero)))
    width = Series({j: a*v for j, v in enumerate(width_coefficients)}, 8)
    height = Series({j: ia*v for j, v in enumerate(inverse)}, 8)
    null = Series({j+1: u for j, u in enumerate([residue*ia**2, *jets[7:]])}, 8)
    y = Series({1: one})
    z = width*width
    w = Series({-1: one}) + sigma*z
    speed = -Series.scalar(1) - (A + 2*sigma*z*null)*y*y
    p = speed*width.derivative()*height
    twist = m + Series({-1: sigma}) - sigma*(p+null)

    h12 = h_star + A*k-2*A*m
    h03 = -sigma*(eta_z*ia**2-m*m)/3
    profile = tuple(map(Series.scalar, (A, 0, 1, m, k, k2, P2, h30, 0, h12,
                                        h03, h40, 0, h22, h13, h04)))
    fifth = {(5-j, j): Series.scalar(v) for j, v in enumerate((h50, h41, h32, h23, h14, h05))}
    base, second, third, fourth = physical_curl_series(
        width, height, w, twist, speed, profile, fifth)
    assert all(not value.terms for value in base.values())
    for j, row in enumerate((second, third, fourth), 2):
        assert not row.get((j-2, 1), Series()).terms
    lower = second[1, 0].at(-1)
    upper = fourth[3, 0].at(-8)
    multiplier = (1268*sigma*ia**2 + 620*ia**4*jets[0])/9
    assert reduce_coefficient(upper-multiplier*lower) == obstruction*ia**2
    print(f"z*eta={eta_z}: R4 - multiplier*R2 = {obstruction}/Z.", flush=True)


def verify():
    joint_pole(fmpq(1, 16), fmpq(5, 4), fmpq(0), fmpq(200))
    joint_pole(fmpq(185, 912), fmpq(151, 76), fmpq(-5, 228), fmpq(-36960, 19))


if __name__ == "__main__":
    verify()
