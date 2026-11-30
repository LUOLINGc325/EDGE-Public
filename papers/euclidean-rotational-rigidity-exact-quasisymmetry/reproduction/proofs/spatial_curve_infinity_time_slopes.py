"""Two sextic obstructions at a bounded time slope over z=infinity."""
from collections import defaultdict
from math import prod

from flint import fmpq, fmpq_mpoly_ctx
import sympy as sp

from spatial_curve_infinity_time_chart import (
    A, H, coefficient, kjets, normalized_rows, pjets, profiles, reduce, ring, sigma, zero,
)


def substitute(poly, assignments):
    for variable, image in assignments:
        index = ring.gens().index(variable)
        if not poly.derivative(index):
            continue
        by_power = defaultdict(dict)
        for powers, c in poly.to_dict().items():
            e = list(powers)
            power, e[index] = int(e[index]), 0
            by_power[power][tuple(e)] = c
        poly = reduce(sum((ring.from_dict(terms)*reduce(image**power)
                           for power, terms in by_power.items()), zero))
    return poly


def necessary_polynomials():
    rate, second, third = normalized_rows()
    boundary = [(jet,zero) for jet in pjets[1:]]
    boundary.extend([(kjets[0], sigma*(A+H**2)/2), (profiles["P2"],zero)])
    for source, order, label, pivot in (
        (rate,0,"h12",fmpq(-1,6)), (second,1,"k2",fmpq(-1,2)), (third,1,"h22",-8),
    ):
        variable = profiles[label]
        equation = substitute(coefficient(source,order),boundary)
        assert equation.derivative(ring.gens().index(variable)) == pivot
        boundary.append((variable, reduce(variable-equation/pivot)))

    linear_rows = [[2*(H+pjets[0]), 2*sigma, zero]]
    for source, order in ((rate,0), (second,1), (third,1)):
        leading = coefficient(source,order)
        gradient = [substitute(leading.derivative(ring.gens().index(v)),boundary) for v in (H,kjets[0])]
        if order == 0:
            gradient[1] += 2*pjets[0]
        constant = substitute(coefficient(source,order+1),boundary)
        linear_rows.append([*gradient,constant])

    f, g = linear_rows[-2:]
    det = reduce(f[0]*g[1]-g[0]*f[1])
    first = reduce(f[1]*g[2]-g[1]*f[2])
    second = reduce(g[0]*f[2]-f[0]*g[2])
    sextics = [reduce(a*first+b*second+d*det) for a,b,d in linear_rows[:2]]
    assert not det.derivative(3)
    assert [f.degrees()[3] for f in sextics] == [6,6]
    return det, sextics, boundary


gaussian = fmpq_mpoly_ctx.get(("i","slope"))
ii, slope = gaussian.gens()


def evaluate(poly, images):
    powers = {}
    def power(i,k):
        if (i,k) not in powers:
            powers[i,k] = images[i]**k % (ii**2+1)
        return powers[i,k]
    return sum((c*prod(power(i,k) for i,k in enumerate(e) if k) for e,c in poly.to_dict().items()),
               gaussian.constant(0)) % (ii**2+1)


def as_univariate(poly):
    s = sp.Symbol("s")
    return sp.Poly(sum(sp.Rational(str(c))*sp.I**int(e[0])*s**int(e[1])
                       for e,c in poly.to_dict().items()),s,extension=sp.I)


def verify():
    det, sextics, assignments = necessary_polynomials()
    samples = [
        (1+ii, -1, fmpq(4681,24), fmpq(-185,12), -14846, fmpq(46405,64)),
        (ii, 0, 3, 0, -896, fmpq(-12907,64)),
    ]
    for center, h03, h30, h13, Q, h22 in samples:
        parameters = dict(A=2,m=3,k1=2,h12=fmpq(63,8),h03=h03,h30=h30,h13=h13,
                          h22=h22,h04=2,h40=1,k2=Q,P2=0)
        images = [gaussian.constant(0)]*len(ring.gens())
        images[1:4] = [center,ii,slope]
        for name,value in parameters.items():
            images[ring.gens().index(profiles[name])] = gaussian.constant(value)
        for variable,image in assignments[-3:]:
            assert evaluate(image,images) == images[ring.gens().index(variable)]
        assert evaluate(det,images)
        f,g = [as_univariate(evaluate(poly,images)) for poly in sextics]
        assert (f.degree(),g.degree()) == (6,6) and f.gcd(g).degree() == 0
        print("At H =",center,"the boundary determinant is nonzero. Both degree-six polynomials are coprime over Q(i).")


if __name__ == "__main__":
    verify()
