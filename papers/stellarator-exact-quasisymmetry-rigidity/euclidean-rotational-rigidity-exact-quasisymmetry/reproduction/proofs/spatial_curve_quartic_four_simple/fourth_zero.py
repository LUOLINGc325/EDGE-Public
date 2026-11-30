"""Fourth transverse curl at a bounded curvature-parameter zero with nonzero shear."""
from math import gcd, lcm, inf
from flint import fmpq, fmpq_mpoly_ctx, fmpz_poly
from orthogonal_axis_certificate import physical_curl_slots
from rankone_drift_certificate import Disk
from spatial_curve_fourth_finite_shear import Laurent

names = ('a c t m k k2 P2 h30 h12 h03 h40 h22 h13 h04 h50 h41 h32 h23 '
         'h14 h05 h21 h31 p1 p2 p3 p4 p5 p6 p7 w2 w3 w4 w5 w6 w7 w8').split()
ring = fmpq_mpoly_ctx.get(tuple(names))
(a, c, t, m, k, k2, P2, h30, h12, h03, h40, h22, h13, h04, h50, h41,
 h32, h23, h14, h05, h21, h31, *jets) = ring.gens()
zero, one = ring.constant(0), ring.constant(1)


class Series(Laurent):
    ring = ring
    zero = zero
    reduce_coefficient = staticmethod(lambda value: value)

    def __init__(self, terms=None, precision=inf):
        # Keep an absolute precision, including every coefficient discarded for speed.
        if terms:
            lowest = min((j for j, val in terms.items() if val), default=precision)
            precision = min(precision, lowest + 9)
        super().__init__(terms, precision)


def equations():
    width, height = Series({1: one}), Series({-1: one})
    z = width * width
    w = Series(dict(enumerate([a, t, *jets[7:]])), 9)
    p = Series(dict(enumerate([c, *jets[:7]])), 8)
    speed = width * p
    M = (speed*w.derivative()-w*w+a*a+z*z)*height*height/2
    torsion = z + Series.scalar(m) - M

    class Section(Disk):
        degree_limit = 5
        coefficient_zero = Series()
        simplify = staticmethod(lambda value: value)
        coefficient = staticmethod(Series.scalar)

        def axis(self):
            return type(self)({key: speed*value.derivative() for key, value in self.items()})

    # Original v becomes v_tilde-a*xi.  An O(xi^2) shift of s sets lambda(xi,0)=0.
    profiles = tuple(map(Series.scalar, (0, -a, 1, m, k, k2, P2, h30, h21, h12, h03,
                                         h40, h31, h22, h13, h04)))
    fifth = {(5-j, j): Series.scalar(co) for j, co in enumerate((h50,h41,h32,h23,h14,h05))}
    base, lower, upper, fourth = physical_curl_slots(
        Section, profiles, (height/2, Series(), torsion), (width, Series(), height),
        z, first_height=(w-a)*height, fifth_flux=fifth)
    assert all(not value.terms for value in base.values())
    return [lower[1,0].at(-2), lower[1,0].at(-1), upper[0,2].at(-3),
            upper[2,0].at(-2), fourth[0,3].at(-4)]


def primitive(f):
    if not f:
        return f
    cs = f.coeffs()
    return f/fmpq(gcd(*(int(v.p) for v in cs)), lcm(*(int(v.q) for v in cs)))


def units(f):
    if f:
        for unit in (a, t, 3*a-c):
            while not f % unit:
                f = f/unit
    return primitive(f)


def substitute(f, idx, num, den):
    if not f or not f.degrees()[idx]:
        return f
    degree = int(f.degrees()[idx])
    groups = {}
    for exponent, coeff in f.to_dict().items():
        e = list(exponent)
        power, e[idx] = int(e[idx]), 0
        groups.setdefault(power, {})[tuple(e)] = coeff
    return units(sum((ring.from_dict(values)*num**j*den**(degree-j)
                      for j, values in groups.items()), zero))


def main():
    fs = equations()
    for n, name in ((0, 'h30'), (1, 'k'), (3, 'h40')):
        var = names.index(name)
        pivot = units(fs[n])
        assert pivot.degrees()[var] == 1
        den = pivot.derivative(var)
        assert not any(units(den).degrees())
        num = ring.gen(var)*den-pivot
        fs = [substitute(f, var, num, den) for f in fs]

    F = (a-c)*(2*a-c)*(2*a*t*t*(c-2*a)**2-4*a+9*c)
    H = ((880*a**6-3048*a**5*c+3908*a**4*c**2-2390*a**3*c**3+708*a**2*c**4-82*a*c**5)*t**4
         +(-616*a**4+2682*a**3*c-3931*a*a*c*c+2238*a*c**3-433*c**4)*t*t
         +4*a*a-12*a*c+8*c*c)
    assert units(fs[2]) in (F, -F, primitive(F), -primitive(F))
    assert units(fs[4]) in (primitive((a-c)*H), -primitive((a-c)*H))
    q = fmpz_poly([0, 1])
    N, D = 4-9*q, 2*(q-2)**2
    result = ((880-3048*q+3908*q**2-2390*q**3+708*q**4-82*q**5)*N**2
              +(-616+2682*q-3931*q**2+2238*q**3-433*q**4)*N*D
              +(4-12*q+8*q**2)*D**2)
    assert result == 24*(q-1)*(q-2)**4*(3*q-2)*(16*q-7)
    print('Bounded zero with q outside 1, 2, 3 requires q=2/3 or 7/16.')


if __name__ == '__main__':
    main()
