"""Exact near-axis obstruction in physical field-strength coordinates (python-flint and SymPy)."""
from math import factorial

from flint import fmpq, fmpq_mpoly_ctx
import sympy as sp

from rankone_drift_certificate import Disk, cross, dot, partial


names = ("r ir S invS p p1 p2 p3 p4 p5 A J m k1 k2 P2 "
         "h30 h21 h12 h03 h40 h31 h22 h13 h04").split()
ring = fmpq_mpoly_ctx.get(tuple(names))
r, ir, S, invS, *other = ring.gens()
p, p1, p2, p3, p4, p5, A, J, m, k1, k2, P2, h30, h21, h12, h03, h40, h31, h22, h13, h04 = other
one, zero = ring.constant(1), ring.constant(0)
radius_relation, hessian_relation = r*ir-1, S*invS-1
max_weights = (4, 5, 7)
jet_symbols = sp.symbols("Y Z W U V K")


def reduce_axis(value):
    return (value % radius_relation) % hessian_relation


def arclength(value):
    indices = (0, 1, 4, 5, 6, 7, 8)
    directions = (-p*r, p*ir, p1, p2, p3, p4, p5)
    return reduce_axis(sum((value.derivative(i)*d for i, d in zip(indices, directions)), zero))


class Section(Disk):
    degree_limit = 4
    coefficient_zero = zero
    simplify = staticmethod(reduce_axis)

    @staticmethod
    def coefficient(value):
        return ring.constant(value) if isinstance(value, (int, fmpq)) else value

    def axis(self):
        return type(self)({key: deriv for key, value in self.items() if (deriv := arclength(value))})


def physical_curl_slots(section, profiles, connection, transverse, inverse_response, *,
                        first_height=0, fifth_flux=None):
    """Recover all transverse curl slots through embedding order three or four."""
    A, J, S, m, k1, k2, P2, h30, h21, h12, h03, h40, h31, h22, h13, h04 = profiles
    first_curvature, second_curvature, twist = connection
    width, offset, height = transverse
    unit, nil = section.coefficient(1), section.coefficient_zero
    xi, v = section({(1, 0): unit}), section({(0, 1): unit})
    xx, xv, vv = xi*xi, xi*v, v*v
    phi = (A*xx+S*vv)*fmpq(1, 2)+J*xv
    phi += h30*xx*xi+h21*xx*v+h12*xi*vv+h03*vv*v
    phi += h40*xx*xx+h31*xx*xv+h22*xx*vv+h13*xv*vv+h04*vv*vv
    if fifth_flux is not None:
        assert section.degree_limit >= 5 and all(sum(key) == 5 for key in fifth_flux)
        phi += section(fifth_flux)
    k = 1+k1*phi+(k2*fmpq(1, 2))*(phi*phi)
    kprime, pressure_prime = k1+k2*phi, 2*m-k1+P2*phi
    inverse_k = 1-(k-1)+(k-1)*(k-1)
    lam = (-(1+xi)*kprime*inverse_k*inverse_k-pressure_prime*inverse_k).primitive(1)
    h, q = phi.partial(1), phi.partial(0)
    c = (1+xi)*inverse_k-lam*h
    target = kprime*c+pressure_prime
    F = (section(), width*xi+offset*v, first_height*xi+height*v)

    def axis_tangent():
        tang, normal, binormal = F
        return (1+tang.axis()-first_curvature*normal-second_curvature*binormal,
                normal.axis()+first_curvature*tang-twist*binormal,
                binormal.axis()+twist*normal+second_curvature*tang)

    def field():
        axis = axis_tangent()
        B = tuple(c*fs+h*fx-q*fv for fs, fx, fv in zip(axis, partial(F, 0), partial(F, 1)))
        return B, axis

    def curl_error(order):
        B, _ = field()
        return (dot(partial(B, 0), partial(F, 1))-dot(partial(B, 1), partial(F, 0))
                -target).homogeneous(order-1)

    errors = [curl_error(1)]
    for order in range(2, 4 if fifth_flux is None else 5):
        B, _ = field()
        radial = tuple(xi*wx+v*wv for wx, wv in zip(partial(F, 0), partial(F, 1)))
        correction = (k*lam*xi-dot(B, radial)).homogeneous(order)*fmpq(1, order)
        F = F[0]+correction, F[1], F[2]
        B, axis = field()
        F = F[0], F[1]+width*(dot(B, axis)-k).homogeneous(order), F[2]
        jac = dot(axis_tangent(), cross(partial(F, 0), partial(F, 1)))
        volume = -jac.homogeneous(order-1).primitive(1)
        F = F[0], F[1]+offset*volume, F[2]+height*volume
        mixed = (order-2, 1)
        free = section.simplify(-curl_error(order).get(mixed, nil)*inverse_response/(order*(order-1)))
        value = section({(order, 0): free})
        F = F[0], F[1]+offset*value, F[2]+height*value
        errors.append(curl_error(order))
    return errors


def physical_curl_rows(section, profiles, connection, transverse, inverse_response, *, first_height=0):
    """Return the three independent curl equations from embedding orders two and three."""
    base, lower, upper = physical_curl_slots(section, profiles, connection, transverse, inverse_response,
                                            first_height=first_height)
    assert not base and (0, 1) not in lower and (1, 1) not in upper
    return lower[1, 0], upper[0, 2], upper[2, 0]


def curl_rows():
    profiles = (A, J, S, m, k1, k2, P2, h30, h21, h12, h03, h40, h31, h22, h13, h04)
    connection = (ir, zero, m+2*A*ir**2+S*r**2/8)
    rows = physical_curl_rows(Section, profiles, connection, (r/2, zero, 2*ir), r*r*invS/4)
    assert reduce_axis(rows[0].derivative(6)-16*(J-p)*invS) == zero
    return rows


def radial_weight(key):
    return key[0]-key[1]+sum(2*(j+1)*n for j, n in enumerate(key[4:10]))


def top_equations(rows, strength):
    tops = []
    for row, weight, dimension in zip(rows, max_weights, (3, 5, 5)):
        terms = []
        for key, coeff in row.to_dict().items():
            assert sum(j*n for j, n in enumerate(key[4:10])) <= 4
            w = radial_weight(key)
            assert w % 2 == 0 and w <= 2*weight
            if w != 2*weight:
                continue
            assert not any(key[10:])
            assert key[2]-key[3]+sum((j+1)*e for j, e in enumerate(key[4:10])) == dimension
            monomial = sp.prod(a**e for a, e in zip(jet_symbols, key[4:10]))
            terms.append(sp.Rational(str(coeff))*strength**(key[2]-key[3])*monomial)
        tops.append(sum(terms))
    return tops


def algebraic_dependence(rows):
    y, z, w, u, v, _ = jet_symbols
    lower, upper_v, upper_x = top_equations(rows, sp.Integer(8))
    w0 = sp.cancel(-lower.subs(w, 0)/lower.diff(w))

    def flow(value):
        return sp.cancel((2*y*y+z)*value.diff(y)+(4*y*z+w0)*value.diff(z))

    u0 = sp.cancel(flow(w0)-6*y*w0)
    v0 = sp.cancel(flow(u0)-8*y*u0)
    sub = {w: w0, u: u0, v: v0}
    cubic, quartic = [sp.cancel(a.subs(sub, simultaneous=True).subs(y, 1)) for a in (upper_v, upper_x)]
    assert sp.expand(cubic+16*(3*z**3-8*z**2-36*z-40)) == 0
    assert sp.expand(quartic-(-4*z**4-2*z**3-61*z**2+173*z-1556)) == 0
    assert sp.degree(quartic, z) == 4 and sp.gcd(cubic, quartic) == 1


def circular_equilibrium(rows):
    # With axis radius one, Phi=(R**2-1)**2+z**2, I**2=1-4*Phi, and P'=-8.
    # Set u=R**2-1. Physical Z=-2*(dE/du)*v, so Phi=u(xi)**2+4*E_u**2*v**2.
    values = dict.fromkeys(names, 0)
    values.update(r=1, ir=1, S=8, invS=fmpq(1, 8), A=2, m=-5, k1=-2, k2=-4,
                  h30=-26, h40=851, h12=208, h22=-72)
    assert all(not row.subs(values) for row in rows)


def newton_polygon(rows):
    strength, exponent, h, c = sp.symbols("S n h c", nonzero=True)
    raw = rows[0].to_dict()
    # A monomial has order a+b*n when p is asymptotic to c*r**n.
    extremes = {(8, 0), (0, 4)}
    powers = {(e[0]-e[1], sum((j+1)*k for j, k in enumerate(e[4:10]))) for e in raw}
    assert extremes <= powers and all(a <= 8 and b <= 4 and a+2*b <= 8 for a, b in powers)
    assert [e for e in raw if e[0]-e[1] == 8] == [next(e for e in raw if e[0] == 8)]
    pure = 0
    for key, coeff in raw.items():
        a, b = key[0]-key[1], sum((j+1)*k for j, k in enumerate(key[4:10]))
        if (a, b) == (0, 4):
            assert not any(key[10:])
            pure += sp.Rational(str(coeff))*strength**(key[2]-key[3])*sp.prod(
                ((-exponent)**j*factorial(j)*c**(j+1))**k for j, k in enumerate(key[4:10]))
    assert sp.expand(pure+16*exponent*(2+3*exponent)*c**4/strength) == 0
    tops = top_equations(rows, strength)
    base = [(-2)**j*factorial(j) for j in range(len(jet_symbols))]
    at = dict(zip(jet_symbols, [val*c**(j+1) for j, val in enumerate(base)]))
    balances = [sp.factor(e.subs(at)) for e in tops]
    assert sp.simplify(balances[0]+(64*c*c+strength**2)*(1024*c*c+strength**2)/(256*strength)) == 0
    assert sp.simplify(balances[1].subs(c, sp.I*strength/32)) != 0
    assert all(sp.simplify(a.subs(c, sp.I*strength/8)) == 0 for a in balances)
    variation = [sp.Integer(1)]
    for j in range(len(base)-1):
        variation.append((h-2*(j+1))*variation[-1]-2*(j+1)*base[j])
    indicial = []
    for equation in tops[:2]:
        linear = sum(equation.diff(a).subs(at)*val*c**j for j, (a, val) in enumerate(zip(jet_symbols, variation)))
        indicial.append(sp.factor(linear.subs(c, sp.I*strength/8)))
    assert sp.simplify(indicial[0]-sp.I*strength**2*(h-10)*(h-3)/32) == 0
    assert sp.simplify(indicial[1]+sp.I*strength**4*(h**4-37*h**3+334*h**2-844*h-1032)/1536) == 0
    assert sp.gcd(indicial[0], indicial[1]) == 1 or sp.degree(sp.gcd(indicial[0], indicial[1]), h) == 0


def branch_obstruction(rows):
    coeff_ring = fmpq_mpoly_ctx.get(tuple(["i", "S", "invS", *names[10:]]))
    i, strength, reciprocal, *profiles = coeff_ring.gens()
    a, j, mean, k, _, _, _, _, h12_, h03_ = profiles[:10]
    unit, nil = coeff_ring.constant(1), coeff_ring.constant(0)
    relations = [i*i+1, strength*reciprocal-1]

    def reduce(value):
        for relation in relations:
            value = value % relation
        return value

    terms = []
    for row, weight in zip(rows, max_weights):
        converted = []
        for key, value in row.to_dict().items():
            coeff = value*strength**key[2]*reciprocal**key[3]
            for gen, power in zip(profiles, key[10:]):
                coeff *= gen**power
            converted.append((weight-radial_weight(key)//2, key[4:10], coeff))
        terms.append(converted)

    def evaluate(series):
        n = len(series)-1

        def multiply(left, right):
            return [reduce(sum((left[t]*right[k-t] for t in range(k+1)), nil)) for k in range(n+1)]

        jets = [series]
        for l in range(5):
            jets.append(multiply(series, [2*(k-l-1)*val for k, val in enumerate(jets[-1])]))
        cache = {(0,)*6: [unit]+[nil]*n}

        def monomial(powers):
            if powers not in cache:
                index = next(t for t, power in enumerate(powers) if power)
                prev = list(powers)
                prev[index] -= 1
                cache[powers] = multiply(jets[index], monomial(tuple(prev)))
            return cache[powers]

        return [reduce(sum((coef*monomial(exps)[n-delay] for delay, exps, coef in row if delay <= n), nil))
                for row in terms]

    series = [i*strength/8]
    for n in (1, 2, 3):
        series.append(nil)
        first = evaluate(series)[0]
        series[-1] = reduce(first*i*reciprocal**2/fmpq((2*n-10)*(2*n-3), 32))
        lower, upper_v, upper_x = evaluate(series)
        assert not lower
        if n == 1:
            assert series[-1] == j and not upper_v and not upper_x
        if n == 2:
            assert not reduce(upper_v+7*strength**3*mean**2/6+7*i*strength**2*h03_/2)
            assert not reduce(upper_x-upper_v/4)
            relations.extend([mean, h03_])
            series[-1] = reduce(series[-1])
            assert not reduce(series[-1]+2*i*a)
        if n == 3:
            expected = strength**2*((strength*a-j*j)*k-h12_)+59*strength**3/32
            assert not reduce(upper_v-expected)
            assert not reduce(upper_x-upper_v/6-23*strength**3/1536)


if __name__ == "__main__":
    equations = curl_rows()
    circular_equilibrium(equations)
    algebraic_dependence(equations)
    newton_polygon(equations)
    branch_obstruction(equations)
    print("Algebraic dependence, both exceptional exponents and the nonzero 23*S^3/1536 obstruction verified.")
