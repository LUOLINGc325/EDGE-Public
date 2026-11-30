"""Fourth transverse curl at a bounded-torsion, finite nonzero curvature shear pole."""

from math import inf

from flint import fmpq, fmpq_mpoly_ctx
import sympy as sp

from orthogonal_axis_certificate import physical_curl_slots
from rankone_drift_certificate import Disk


names = ('a ia A m k k2 P2 h30 h12 h03 h40 h22 h13 h04 '
         'h50 h41 h32 h23 h14 h05 T0 T1 T2 T3 T4 T5 a2 a3 a4 a5').split()
ring = fmpq_mpoly_ctx.get(tuple(names))
(a, ia, A, m, k, k2, P2, h30, h12, h03, h40, h22, h13, h04,
 h50, h41, h32, h23, h14, h05, T0, T1, T2, T3, T4, T5, a2, a3, a4, a5) = ring.gens()
zero = ring.constant(0)
relation = a*ia-1


class Laurent:
    """Exact known coefficients below an absolute power, with O(y^precision) retained."""

    ring = ring
    zero = zero
    reduce_coefficient = staticmethod(lambda value: value % relation)

    def __init__(self, terms=None, precision=inf):
        self.precision = precision
        self.terms = {}
        for exponent, value in (terms or {}).items():
            if exponent < precision:
                if isinstance(value, (int, fmpq)):
                    value = self.ring.constant(value)
                value = self.reduce_coefficient(value)
                if value:
                    self.terms[exponent] = value

    @classmethod
    def scalar(cls, value):
        return value if isinstance(value, cls) else cls({0: value})

    def __bool__(self):
        # An unknown remainder must survive the transverse Disk's sparse arithmetic.
        return bool(self.terms) or self.precision != inf

    def valuation(self):
        return min(self.terms, default=self.precision)

    def __add__(self, other):
        if isinstance(other, Disk):
            return NotImplemented
        other = self.scalar(other)
        keys = self.terms.keys() | other.terms.keys()
        precision = min(self.precision, other.precision)
        result = {n: self.terms.get(n, self.zero) + other.terms.get(n, self.zero) for n in keys if n < precision}
        return type(self)(result, precision)

    __radd__ = __add__

    def __neg__(self):
        return type(self)({n: -v for n, v in self.terms.items()}, self.precision)

    def __sub__(self, other):
        if isinstance(other, Disk):
            return NotImplemented
        return self + (-self.scalar(other))

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        if isinstance(other, Disk):
            return NotImplemented
        other = self.scalar(other)
        if not self or not other:
            return type(self)()
        precision = min(self.precision + other.valuation(), other.precision + self.valuation())
        terms = {}
        for n, value in self.terms.items():
            for j, coefficient in other.terms.items():
                if n+j < precision:
                    terms[n+j] = terms.get(n+j, self.zero) + value*coefficient
        return type(self)(terms, precision)

    __rmul__ = __mul__

    def __truediv__(self, value):
        return type(self)({n: v/fmpq(value) for n, v in self.terms.items()}, self.precision)

    def derivative(self):
        return type(self)({n-1: n*v for n, v in self.terms.items() if n}, self.precision-1)

    def at(self, n):
        assert n < self.precision, (n, self.precision)
        return self.terms.get(n, self.zero)


def physical_curl_series(width, height, w, torsion, speed, profile, fifth):
    """Evaluate the physical transverse equations on an arclength Laurent germ."""
    series = type(width)
    class Section(Disk):
        degree_limit = 5
        coefficient_zero = series()
        simplify = staticmethod(lambda value: value)
        coefficient = staticmethod(series.scalar)

        def axis(self):
            return type(self)({key: speed*value.derivative() for key, value in self.items()})

    return physical_curl_slots(
        Section, profile, (height/2, series(), torsion), (width, series(), height), width*width,
        first_height=w*height, fifth_flux=fifth)


def pole_slots():
    unit = [ring.constant(1), zero, a2, a3, a4, a5]
    inverse = [ring.constant(1)]
    for n in range(1, len(unit)):
        inverse.append(-sum((unit[j]*inverse[n-j] for j in range(1, n+1)), zero))
    width = Laurent({j: a*v for j, v in enumerate(unit)}, 6)
    height = Laurent({j: ia*v for j, v in enumerate(inverse)}, 6)
    z = width*width
    w = Laurent({-1: a*a})
    torsion = Laurent(dict(enumerate((T0, T1, T2, T3, T4, T5))), 6)
    # y=Z/w, Z=a^2. Substitute the true shear equation into Xy.
    speed = -Laurent.scalar(a*a) - (z*z + 2*z*(Laurent.scalar(m)-torsion) + A)*Laurent({2: ia*ia})

    profile = tuple(map(Laurent.scalar, (A, 0, 1, m, k, k2, P2, h30, 0, h12, h03,
                                         h40, 0, h22, h13, h04)))
    fifth = {(5-j, j): Laurent.scalar(v) for j, v in enumerate((h50, h41, h32, h23, h14, h05))}
    base, second, third, fourth = physical_curl_series(
        width, height, w, torsion, speed, profile, fifth)
    assert all(not value.terms for value in base.values())
    for n, row in ((2, second), (3, third), (4, fourth)):
        assert not row.get((n-2, 1), Laurent()).terms
    v2 = second[1, 0].at(-2)
    v3 = third[0, 2].at(-4)
    v4 = fourth[3, 0].at(-10)
    center = 14*T0 - 51*a*a - 27*m
    assert v3-a*a*v2 == 16*a**8*center
    assert v4 == 92160*a**20 + 2016*a**18*center
    assert v4-126*a**10*(v3-a*a*v2) == 92160*a**20
    print('Physical curl coefficients at y^-2, y^-4, y^-10 give 92160*a^20.')


def circle():
    """Actual circular Grad-Shafranov field in the physical field-strength chart."""
    x, u = sp.symbols('x u')
    energy = 16*u**2 + (1-4*u**2)/(1+u)
    field = sp.Poly(sp.series(energy-1, u, 0, 6).removeO(), u)
    transformed = sp.Integer(0)
    for n in range(1, 5):
        residual = sp.Poly(field.as_expr().subs(u, transformed)-x, x).nth(n)
        transformed += residual*x**n  # field'(0) = -1
    pure = sp.Poly(transformed**2, x)
    vpart = sp.Poly(sp.series(4*sp.diff(energy, u)**2, u, 0, 4).removeO().subs(u, transformed), x)
    assert (pure.nth(2),pure.nth(3),pure.nth(4),vpart.nth(0),vpart.nth(1)) == (1,-26,851,4,208)
    to_q = lambda value: fmpq(int(value.p), int(value.q))

    class Section(Disk):
        degree_limit = 5
        coefficient_zero = fmpq(0)
        coefficient = staticmethod(fmpq)
        simplify = staticmethod(lambda v: v)

        def axis(self):
            return type(self)()

    profile = tuple(map(fmpq, (2,0,8,-5,-2,-4,0,-26,0,208,0,851,0,-72,0,0)))
    assert to_q(vpart.nth(2)) == -72
    fifth = {(5,0): to_q(pure.nth(5)), (3,2): to_q(vpart.nth(3))}
    rows = physical_curl_slots(Section, profile, (1,0,0), (fmpq(1,2),0,2),
                               fmpq(1,32), fifth_flux=fifth)
    assert all(not row for row in rows), rows
    print('All four raw orders vanish on the exact circular equilibrium.')


if __name__ == '__main__':
    circle()
    pole_slots()
