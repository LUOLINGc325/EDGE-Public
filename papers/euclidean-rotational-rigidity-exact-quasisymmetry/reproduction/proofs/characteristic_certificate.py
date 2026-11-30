"""Exact transverse compatibility on an axis with vanishing strain of B/|B|².

Run with SymPy and python-flint. No files, network or numerical tolerances are used.
"""
from collections import defaultdict
from math import prod

import sympy as sym
from flint import fmpq, fmpq_mpoly_ctx


names = 'A inverse_A n inverse_n C p a b d e f g k w a4 b4 c4 d4 e4 h2'.split()
ring = fmpq_mpoly_ctx.get(tuple(names))
generators = ring.gens()
A, inverse_A, n, inverse_n, C, p, a, b, d, e, f, g, k, w, *quartic = generators
zero = ring.constant(0)
one = ring.constant(1)
variables = sym.symbols(' '.join(names))
As, _, ns, _, Cs, ps, a_s, b_s, d_s, e_s, f_s, g_s, ks, ws, *quartic_symbols = variables


def reduced(coefficient):
    return (coefficient % (A*inverse_A-1)) % (n*inverse_n-1)


class Series(dict):
    """Terms u^i v^j z^l b^q, with q=0,1 and b²=2Az−z²−1."""
    order = 5
    cross_square = (-one, 2*A, -one)

    def __add__(self, other):
        result = Series(self)
        for key, value in scalar(other).items():
            total = result.get(key, zero) + value
            if total:
                result[key] = total
            else:
                result.pop(key, None)
        return result

    __radd__ = __add__

    def __neg__(self):
        return Series({key: -value for key, value in self.items()})

    def __sub__(self, other):
        return self + (-scalar(other))

    def __rsub__(self, other):
        return scalar(other) + (-self)

    def __mul__(self, other):
        terms = defaultdict(lambda: zero)
        for (i, j, l, q), left in self.items():
            for (i2, j2, l2, q2), right in scalar(other).items():
                u_degree, v_degree = i+i2, j+j2
                if u_degree+v_degree > self.order:
                    continue
                power, parity, value = l+l2, q+q2, left*right
                if parity < 2:
                    terms[u_degree, v_degree, power, parity] += value
                else:
                    for shift, multiplier in enumerate(self.cross_square):
                        terms[u_degree, v_degree, power+shift, 0] += multiplier*value
        return Series({key: value for key, x in terms.items() if (value := reduced(x))})

    __rmul__ = __mul__

    def __truediv__(self, integer):
        return self * fmpq(1, integer)

    def degree(self, order):
        return Series({key: x for key, x in self.items() if key[0]+key[1] == order})

    def extract(self, i, j):
        return Series({(0, 0, l, q): x for (u, v, l, q), x in self.items() if (u, v) == (i, j)})

    def derivative(self, index):
        terms = {}
        for (i, j, l, q), value in self.items():
            power = (i, j)[index]
            if power:
                terms[i-(index == 0), j-(index == 1), l, q] = power*value
        return Series(terms)

    def integral_v(self):
        return Series({(i, j+1, l, q): value/(j+1) for (i, j, l, q), value in self.items()})

    def arclength(self):
        result = Series()
        for (i, j, l, q), value in self.items():
            if l:
                result += monomial(i, j, l-1, q, 2*n*l*value) * cross_term
            if q:
                result += monomial(i, j, l, 0, 2*n*value) * (scalar(A)-z)
        return result


def monomial(i, j, l, q, value=one):
    return Series({(i, j, l, q): value}) if value else Series()


def scalar(value):
    if isinstance(value, Series):
        return value
    if isinstance(value, (int, fmpq)):
        value = ring.constant(value)
    return monomial(0, 0, 0, 0, value)


u, v, z, cross_term, inverse_z = [monomial(*key) for key in (
    (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (0, 0, -1, 0))]
rho = (u*u+v*v)/2
unit_tangent = (scalar(1), scalar(0), scalar(0))
g11 = scalar(2*A)-z


def dot(x, y):
    return x[0]*y[0] + x[1]*(g11*y[1]+cross_term*y[2]) + x[2]*(cross_term*y[1]+z*y[2])


def arclength(x):
    t, first, second = x
    return (t.arclength()-first,
            first.arclength()+z*t+(-cross_term*first-z*second)*C/2+second*n,
            second.arclength()-cross_term*t+(g11*first+cross_term*second)*C/2-first*n)


def derivative(x, coordinate):
    return tuple(component.derivative(coordinate) for component in x)


def cross(x, y):
    return tuple(x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3))


class CharacteristicFrame:
    arclength = staticmethod(arclength)
    dot = staticmethod(dot)
    inverse_z = inverse_z


def field(embedding, speed, spin, frame=CharacteristicFrame):
    fs = tuple(t+dx for t, dx in zip(unit_tangent, frame.arclength(embedding)))
    angular = (u*x.derivative(1)-v*x.derivative(0) for x in embedding)
    return tuple((dx+spin*dy)*speed for dx, dy in zip(fs, angular)), fs


def jacobian(embedding, frame=CharacteristicFrame):
    fs = (t+dx for t, dx in zip(unit_tangent, frame.arclength(embedding)))
    normal = cross(derivative(embedding, 0), derivative(embedding, 1))
    return sum((x*y for x, y in zip(fs, normal)), Series())  # Moving frame has determinant one.


def disk_curl(embedding, speed, spin, frame=CharacteristicFrame):
    velocity, _ = field(embedding, speed, spin, frame)
    return (frame.dot(derivative(velocity, 0), derivative(embedding, 1))
            - frame.dot(derivative(velocity, 1), derivative(embedding, 0)))


def homogeneous(coefficients):
    order = len(coefficients)-1
    return sum((monomial(order-j, j, 0, 0)*co for j, co in enumerate(coefficients)), Series())


def advance(embedding, speed, spin, flux, target, order, frame=CharacteristicFrame):
    F = list(embedding)
    velocity, _ = field(F, speed, spin, frame)
    radial = tuple(u*x.derivative(0)+v*x.derivative(1) for x in F)
    F[0] -= frame.dot(velocity, radial).degree(order)/order
    velocity, fs = field(F, speed, spin, frame)
    F[1] += (frame.dot(velocity, fs)-flux).degree(order)/2
    F[2] -= (speed*jacobian(F, frame)).degree(order-1).integral_v()
    residual = (disk_curl(F, speed, spin, frame)-target).degree(order-1)
    free = residual.extract(order-2, 1)*frame.inverse_z*inverse_n/(order*(order-1))
    F[2] += monomial(order, 0, 0, 0)*free
    residual = (disk_curl(F, speed, spin, frame)-target).degree(order-1)
    assert not residual.extract(order-2, 1)
    return F, residual


def residuals(order, pressure, c2, c3, slope, omega, c4=None, h2=zero, c5=None, spin2=zero, omega2=zero, frame=CharacteristicFrame):
    Series.order = order
    c4, c5 = scalar(0) if c4 is None else c4, scalar(0) if c5 is None else c5
    speed = 1+2*u+c2+c3+c4+c5
    spin = scalar(n)+rho*slope+rho*rho*spin2
    flux = 1+rho*(-pressure-n*C)+rho*rho*h2
    p2 = reduced((-n*omega-2*h2-C*slope)/2)
    first = 2*u*pressure*inverse_n
    second = (c2-4*u*u)*pressure*inverse_n+rho*omega
    third = ((c3-4*u*c2+8*u*u*u)*pressure+4*u*rho*p2-rho*slope*first)*inverse_n
    fourth = ((c4-4*u*c3-c2*c2+12*u*u*c2-16*u*u*u*u)*pressure
              -2*rho*p2*(4*u*u-c2)-rho*slope*second)*inverse_n+rho*rho*omega2
    F, target, out = (scalar(0), u, v), scalar(C), {}
    for degree, increment in enumerate((first, second, third, fourth)[:order-1], 2):
        target += increment
        F, out[degree] = advance(F, speed, spin, flux, target, degree, frame)
    return out


def expression(poly):
    terms = {tuple(map(int, powers)): sym.Rational(str(value)) for powers, value in poly.to_dict().items()}
    return sym.Poly.from_dict(terms, variables).as_expr().subs({variables[1]: 1/As, variables[3]: 1/ns})


def encode(expr):
    result = zero
    for term in sym.expand(expr).as_ordered_terms():
        powers = term.as_powers_dict()
        i, j, k = (int(powers.get(x, 0)) for x in (As, ns, Cs))
        coefficient = sym.cancel(term/(As**i*ns**j*Cs**k))
        result += fmpq(str(coefficient)) * (A if i>=0 else inverse_A)**abs(i) * (n if j>=0 else inverse_n)**abs(j) * C**k
    return result


def fit(rows, unknowns, keys):
    matrix, rhs = sym.linear_eq_to_matrix([rows[key] for key in keys], unknowns)
    pivot = sym.factor(matrix.det())
    coefficient, factors = sym.factor_list(sym.cancel(pivot).as_numer_denom()[0])
    assert coefficient and all(x in (As, ns) for x, exponent in factors)
    values = [sym.factor(x) for x in matrix.inv()*rhs]
    sub = dict(zip(unknowns, values))
    return sub, {key: sym.factor(value.subs(sub, simultaneous=True)) for key, value in rows.items()}


def primitive(expr, allowed=()):
    num, den = sym.cancel(expr).as_numer_denom()
    assert all(f in (As, ns) for f, _ in sym.factor_list(den)[1])
    factors = [f for f, exponent in sym.factor_list(num)[1] if f not in (As, ns, *allowed)]
    assert len(factors) == 1
    return factors[0]


class ConstantAxisVariation:
    """First-order perturbation of the unit Gram matrix at angular exponent lambda."""
    def __init__(self, curvature_mode, tilt_mode, exponent):
        self.exponent = exponent
        epsilon = monomial(0, 0, 1, 0)
        self.z = 1 + epsilon*curvature_mode
        self.inverse_z = 1 - epsilon*curvature_mode
        self.w = epsilon*tilt_mode
        rotation = C-2*n
        self.m11 = epsilon*(-exponent*curvature_mode-rotation*tilt_mode)/2
        off_diagonal = epsilon*(exponent*tilt_mode-rotation*curvature_mode)/2
        self.m12 = off_diagonal-scalar(rotation)/2
        self.m21 = off_diagonal+scalar(rotation)/2

    @staticmethod
    def linear(value):
        return Series({key: coefficient for key, coefficient in value.items() if key[2] <= 1})

    def differentiate(self, value):
        return Series({key: coefficient*self.exponent for key, coefficient in value.items() if key[2] == 1})

    def dot(self, x, y):
        return self.linear(x[0]*y[0] + x[1]*(self.inverse_z*y[1]+self.w*y[2])
                           + x[2]*(self.w*y[1]+self.z*y[2]))

    def arclength(self, x):
        tangent, first, second = x
        return tuple(self.linear(value) for value in (
            self.differentiate(tangent)-first,
            self.differentiate(first)+self.z*tangent+self.m11*first+self.m12*second,
            self.differentiate(second)-self.w*tangent+self.m21*first-self.m11*second))


def constant_axis_symbol():
    exponent, exponent_symbol = quartic[0], quartic_symbols[0]
    columns = []
    for dz, dw in ((1, 0), (0, 1)):
        frame = ConstantAxisVariation(dz, dw, exponent)
        output = residuals(3, p, homogeneous([a,b,d]), homogeneous([e,f,g,zero]), k, w, frame=frame)
        columns.append([sym.Poly(expression(output[order][i,j,1,0]), exponent_symbol)
                        for order, i, j in ((2,1,0), (3,0,2))])
    fz, vz = columns[0]
    fw, vw = columns[1]
    K = Cs**2+8*a_s-4*d_s+2*ps-16
    for poly, degree, coefficient in ((fz,2,1/ns), (fw,1,-K/2),
                                      (vz,4,1/(6*ns)), (vw,3,-(K-6)/12)):
        assert poly.degree() == degree and sym.factor(poly.LC()-coefficient) == 0
    determinant = fz*vw-fw*vz
    assert determinant.degree() == 5 and sym.factor(determinant.LC()-1/(2*ns)) == 0
    print("isotropic magnetic-axis linear determinant has degree five and leading coefficient 1/(2*nu)")


def parameter_constraints():
    Series.order = 3
    first = residuals(3, p, homogeneous([a, b, d]), homogeneous([e, f, g, zero]), k, w)
    two = {key: expression(val) for key, val in first[2].items()}
    assert sym.expand(two[1, 0, 0, 1]+3*ns*b_s) == 0
    assert sym.expand(two[1, 0, 1, 0]-3*ns*(a_s-d_s-2)) == 0
    shear = {b_s: 0, a_s: d_s+2}
    three = {key: sym.factor(expression(val).subs(shear)) for key, val in first[3].items()}
    (lower, _) = fit({0: two[1, 0, 0, 0].subs(shear), 1: three[2, 0, -1, 0]}, (ps, d_s), (0, 1))
    pressure, c22 = map(encode, (lower[ps], lower[d_s]))
    three = {key: sym.factor(value.subs(lower, simultaneous=True)) for key, value in three.items()}
    keys3 = [(2, 0, 1, 0), (0, 2, 1, 0), (2, 0, 0, 1), (2, 0, 0, 0), (0, 2, 0, 0)]
    cubic, rem = fit(three, (e_s, f_s, g_s, ks, ws), keys3)
    assert not any(rem.values())
    ce, cf, cg, spin1, omega = (encode(cubic[x]) for x in (e_s, f_s, g_s, ks, ws))
    Series.order = 4
    c2, c3 = homogeneous([c22+2, 0, c22]), homogeneous([ce, cf, cg, 0])
    fourth = residuals(4, pressure, c2, c3, spin1, omega, homogeneous(quartic[:5]), quartic[5])
    assert not fourth[2] and not fourth[3]
    keys4 = [(0, 3, 0, 0), (0, 3, 0, 1), (0, 3, 1, 0), (1, 2, 0, 0), (1, 2, 1, 0), (3, 0, 1, 0)]
    fixed, rem = fit({key: expression(val) for key, val in fourth[4].items()}, quartic_symbols, keys4)
    first_condition = primitive(rem[3, 0, -2, 0], allowed=(Cs,))
    assert first_condition == primitive(rem[3, 0, -1, 0], allowed=(As*Cs**2-10,))
    assert sym.cancel(first_condition.subs(Cs, 0)/(ns*(8*(As**2-1)*ns**2+12*As))).is_number
    constraints = [first_condition, primitive(rem[3, 0, 0, 0])]
    coeff4 = [encode(fixed[x]) for x in quartic_symbols]
    Series.order = 5
    free5 = (a, b, d, e, f, g, k)
    fifth = residuals(5, pressure, c2, c3, spin1, omega, homogeneous(coeff4[:5]), coeff4[5],
                      homogeneous([*free5[:5], zero]), free5[5], free5[6])
    keys5 = [(0, 4, 0, 0), (0, 4, 0, 1), (0, 4, 1, 0), (1, 3, 0, 1),
             (1, 3, 1, 0), (2, 2, 1, 0), (4, 0, 1, 0)]
    unknown5 = (a_s, b_s, d_s, e_s, f_s, g_s, ks)
    _, rem = fit({key: expression(val) for key, val in fifth[5].items()}, unknown5, keys5)
    for key in ((2, 2, 0, 0), (4, 0, -2, 0), (4, 0, -1, 0), (4, 0, 0, 0)):
        constraints.append(primitive(rem[key]))
    return constraints


def exclude_common_root(constraints):
    # U=A*C², V=A*n/C, K=A². A, n, C are now nonzero.
    target = fmpq_mpoly_ctx.get(('U', 'V', 'K'))
    U, V, K = target.gens()
    equations = []
    for constraint in constraints:
        terms = sym.Poly(constraint, As, ns, Cs).terms()
        parity = (terms[0][0][1] + terms[0][0][2]) % 2
        transformed = []
        for (i, j, k), coefficient in terms:
            assert (j+k) % 2 == parity
            degree = (j+k-parity)//2
            transformed.append((degree, j, i-j-degree, int(coefficient)))
        m, j0, a0 = (min(row[i] for row in transformed) for i in range(3))
        assert all((i-a0) % 2 == 0 for _, _, i, _ in transformed)
        equations.append(target.from_dict({(deg-m, j-j0, (i-a0)//2): val for deg, j, i, val in transformed}))
    bivariate = []
    for equation in equations[1:]:
        result = equations[0].resultant(equation, 2)
        factors = [poly for poly, multiplicity in result.factor_squarefree()[1] if len(poly.to_dict()) > 1]
        bivariate.append(prod(factors, start=target.constant(1)))
    for coordinate, expected in ((0, V**27*(2*V+1)), (1, U**27*(U-2)**10)):
        common = target.constant(0)
        for equation in bivariate[1:]:
            common = common.gcd(bivariate[0].resultant(equation, coordinate))
        assert common and not divmod(expected, common)[1] and not divmod(common, expected)[1]
        print('univariate common factors', common.factor())
    last = equations[0].subs({'U': 2, 'V': fmpq(-1, 2)})
    assert not divmod(last, 4*K*K+5*K+2)[1] and last.degrees() == (0, 0, 2)
    print('remaining equation', last.factor())


if __name__ == '__main__':
    constant_axis_symbol()
    exclude_common_root(parameter_constraints())
