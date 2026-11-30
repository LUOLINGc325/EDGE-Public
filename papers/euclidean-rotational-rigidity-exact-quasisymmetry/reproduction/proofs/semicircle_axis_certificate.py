"""Exact Euclidean obstruction for the remaining semicircles of transverse Gram matrices."""
from math import comb, factorial

from flint import fmpq, fmpq_mpoly_ctx
import sympy as sp

from orthogonal_axis_certificate import Disk, physical_curl_rows


names = ("ir r K S iS p p1 p2 p3 p4 p5 A J m k1 k2 P2 "
         "h30 h21 h12 h03 h40 h31 h22 h13 h04").split()
ring = fmpq_mpoly_ctx.get(tuple(names))
ir, r, kernel, S, iS, p, p1, p2, p3, p4, p5, A, J, m, k1, k2, P2, *high = ring.gens()
zero = ring.constant(0)
relations = (ir*r-1, ir*kernel-ir/16+r**3*kernel/16, r**4*kernel+16*kernel-1)
hessian_relation = S*iS-1


def reduce_axis(value):
    value = value % hessian_relation
    while True:
        result = value
        for relation in relations:
            result = result % relation
        if result == value:
            return result
        value = result


def arclength(value):
    directions = ((0, p*ir), (1, -p*r), (2, 4*p*kernel*(1-16*kernel)),
                  (5, p1), (6, p2), (7, p3), (8, p4), (9, p5))
    return reduce_axis(sum((value.derivative(i)*v for i, v in directions), zero))


class Section(Disk):
    degree_limit = 4
    coefficient_zero = zero
    simplify = staticmethod(reduce_axis)

    @staticmethod
    def coefficient(value):
        return ring.constant(value) if isinstance(value, (int, fmpq)) else value

    def axis(self):
        return type(self)({key: deriv for key, value in self.items() if (deriv := arclength(value))})


def curl_rows():
    profiles = (A, J, S, m, k1, k2, P2, *high)
    connection = (ir, r/4, m+2*A*ir**2+(S+2*J+A)*r**2/8)
    return physical_curl_rows(Section, profiles, connection, (r/2, -r/2, 2*ir), 4*r*r*kernel*iS)


def jet_degree(key):
    return sum(j*n for j, n in enumerate(key[5:11]))


def radius_degree(key):
    return key[1]-key[0]-4*key[2]


def growth_degree(key):
    return sum((j+1)*n for j, n in enumerate(key[5:11]))


def highest_jet_terms(rows):
    lower = rows[0]
    gap = p-A-J
    assert not reduce_axis(lower.derivative(7)+16*gap*iS)
    assert not reduce_axis(lower.derivative(6).derivative(6)/2+16*iS)
    # The z**j coefficient of p^(j) has numerator (-1)**(j-1)*(2*j-3)!!.
    numerators = (1, -1, 3, -15, 105)
    for row, degree in zip(rows[1:], (4, 5)):
        total = zero
        for key, coeff in row.to_dict().items():
            assert jet_degree(key) <= degree
            if jet_degree(key) != degree:
                continue
            powers = key[6:11]
            for num, exp in zip(numerators, powers):
                coeff *= num**exp
            remaining = key[:6]+(0,)*5+key[11:]
            total += ring.from_dict({remaining: coeff})*gap**sum(powers)
        assert not reduce_axis(total)


def newton_polygon(rows):
    c, n, curvature, s, j = sp.symbols("c n C S J", nonzero=True)
    others = sp.symbols(names[13:])
    substitution = (curvature-2*j-s, j, *others)

    def coefficient(key, value):
        return (sp.Rational(str(value))*s**(key[3]-key[4])
                *sp.prod(a**b for a, b in zip(substitution, key[11:])))

    lower = rows[0].to_dict()
    balances = [0, 0, 0]
    for key, val in lower.items():
        a, b = radius_degree(key), growth_degree(key)
        assert a <= 4 and a+2*b <= 8 and b <= 4
        for index, include in enumerate(((a,b)==(4,2), (a,b)==(0,4), a+2*b==8)):
            if not include:
                continue
            exponent = 2 if index == 2 else n
            jets = [(-exponent)**l*factorial(l)*c**(l+1) for l in range(6)]
            balances[index] += coefficient(key, val)*sp.prod(x**k for x,k in zip(jets, key[5:11]))
    expected = (-c*c*curvature**2*(n+2)/(2*s), -16*n*(3*n-2)*c**4/s,
                -2*c**2*(curvature**2+64*c**2)/s)
    assert all(sp.expand(actual-wanted) == 0 for actual,wanted in zip(balances,expected))

    k, P = j+s, curvature*s
    first = 4*P-3*k*k-22*k*c+16*c*c
    second = (-56*P**2+45*P*k**2+336*P*k*c-112*P*c**2-12*k**3*c
              -136*k**2*c**2-288*k*c**3+256*c**4)
    for row, degree, wanted in zip(rows[:2], (4,6), (-curvature**2*first/(16*s),-curvature**2*second/(192*s))):
        total = 0
        for key, val in row.to_dict().items():
            assert radius_degree(key) <= degree
            if radius_degree(key) == degree and not any(key[6:11]):
                total += coefficient(key,val)*c**key[5]
        assert sp.expand(total-wanted) == 0
    resultant = 147456*P**2*(64*P**2-24*P*k**2+129*k**4)
    assert sp.expand(sp.resultant(first,second,c)-resultant) == 0


def circular_control(rows):
    # Dilate the circular rotating equilibrium with Phi=(R**2-1)**2+Z**2 by sqrt(2),
    # then shear the physical v coordinate. Its diagonal normal basis has r=2.
    xi,v = sp.symbols("xi v")
    a = sp.sqrt(2)
    flux = sp.Poly(a*(xi**2-26*xi**3+851*xi**4+(4+208*xi-72*xi**2)*(v-xi/2)**2/4),xi,v)
    values = [sp.Rational(1,2),2,sp.Rational(1,32),2*flux.coeff_monomial(v**2),
              1/(2*flux.coeff_monomial(v**2)),0,0,0,0,0,0,2*flux.coeff_monomial(xi**2),
              flux.coeff_monomial(xi*v), -5/a,-2/a,-2,0]
    values.extend(flux.coeff_monomial(xi**(degree-k)*v**k) for degree in (3,4) for k in range(degree+1))
    for row in rows:
        total = sum(sp.Rational(str(c))*sp.prod(val**exp for val, exp in zip(values,key))
                    for key,c in row.to_dict().items() if not any(key[5:11]))
        assert sp.simplify(total) == 0


def reduced_boundary(rows):
    # The exponent of x is truncated at three. Orders zero and one cancel identically.
    order = 3
    variables = ["y","iy","z","i","C","iC","S","iS",*names[12:]]
    ctx = fmpq_mpoly_ctx.get(tuple(variables))
    y, iy, z, ii, C, iC, s, inverse_s, j, *tail = ctx.gens()
    profiles = (C-2*j-s, j, *tail)
    nil, unit = ctx.constant(0), ctx.constant(1)
    divisors = (y*iy-1, ii*ii+1, C*iC-1, s*inverse_s-1)

    def reduce(value):
        for divisor in divisors:
            value = value % divisor
        return value

    def multiply(left, right, n):
        return [reduce(sum((left[t]*right[k-t] for t in range(k+1)), nil)) for k in range(n+1)]

    tables = []
    for row, maximum in zip(rows,(8,14,16)):
        terms = {}
        for key, val in row.to_dict().items():
            weight = radius_degree(key)+2*growth_degree(key)
            assert weight <= maximum and (maximum-weight)%2 == 0
            start = (maximum-weight)//2
            if start > order:
                continue
            coeff = val*s**key[3]*inverse_s**key[4]
            for variable, exponent in zip(profiles,key[11:]):
                if exponent:
                    coeff *= variable**exponent
            max_k = (order-start)//2 if key[2] else 0
            for k in range(max_k+1):
                index = (start+2*k, key[5:11])
                scale = (-16)**k*comb(key[2]+k-1,k) if k else 1
                terms[index] = terms.get(index,nil)+coeff*scale
        tables.append([(d,exps,reduce(v)) for (d,exps),v in terms.items() if v])

    def evaluate(terms, jets, n):
        cache = {(0,)*6: [unit]+[nil]*n}

        def jet_monomial(powers):
            if powers not in cache:
                k = next(j for j,t in enumerate(powers) if t)
                prev = list(powers)
                prev[k] -= 1
                cache[powers] = multiply(jets[k],jet_monomial(tuple(prev)),n)
            return cache[powers]

        return reduce(sum((coeff*jet_monomial(exps)[n-d] for d,exps,coeff in terms if d <= n),nil))

    y_series, z_series = [y]+[nil]*order, [z]+[nil]*order
    w = [nil]*(order+1)
    jets = [y_series, z_series, w]
    for k in range(order+1):
        w[k] = reduce(evaluate(tables[0],jets,k)*s*iy/16)
        assert not evaluate(tables[0],jets,k)
    for l in range(2,5):
        prev = jets[-1]
        derived = []
        for k, val in enumerate(prev):
            dy = val.derivative(0)-iy**2*val.derivative(1)
            base = 2*(k-l-1)*y*val+(2*y*y+z)*dy+4*y*z*val.derivative(2)
            derived.append(reduce(base+sum((w[t]*prev[k-t].derivative(2) for t in range(k+1)),nil)))
        jets.append(derived)

    vrow, urow = [[evaluate(table,jets,k) for k in range(order+1)] for table in tables[1:]]
    assert vrow[:2] == urow[:2] == [nil,nil]

    def at(poly, yvalue, iyvalue, zvalue):
        total = nil
        for key, coeff in poly.to_dict().items():
            scalar = ctx.from_dict({(0,0,0)+key[3:]:coeff})
            total += scalar*yvalue**key[0]*iyvalue**key[1]*zvalue**key[2]
        return reduce(total)

    ordinary = (C/8, 8*iC, C*C*z/64)
    f = (z-2)**2*(3*z+10)
    g = 15*z**4-20*z**3+16*z**2-176*z-48
    assert not reduce(at(vrow[2],*ordinary)+C**5*f/2048)
    assert not reduce(at(urow[2],*ordinary)-C**6*inverse_s*g/16384)
    assert g.subs({"z":2}) and g.subs({"z":fmpq(-10,3)})

    pole = (ii*C/8,-8*ii*iC,C**2/32)
    derivatives = []
    for row in (vrow,urow):
        value = row[2]
        assert not at(value,*pole)
        derivatives.append((at(value.derivative(0)-iy**2*value.derivative(1),*pole),
                            at(value.derivative(2),*pole)))
    first, second = derivatives
    assert not reduce(first[0]*second[1]-first[1]*second[0]+C**8*inverse_s/16)
    dy = C-j-s+ii*iC/64
    dz = -ii*C*(C-j-s)/4-fmpq(1,128)
    for row, grad in zip((vrow,urow),derivatives):
        assert not reduce(grad[0]*dy+grad[1]*dz+at(row[3],*pole))
    assert not reduce(dz+2*pole[0]*dy+fmpq(3,256))


if __name__ == "__main__":
    equations = curl_rows()
    highest_jet_terms(equations)
    newton_polygon(equations)
    circular_control(equations)
    reduced_boundary(equations)
    print("Both residuals, their resultant and the universal -3/256 incompatibility verified.")
