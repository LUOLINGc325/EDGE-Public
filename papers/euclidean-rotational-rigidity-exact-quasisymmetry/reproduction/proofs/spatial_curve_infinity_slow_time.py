"""Slowly growing time slopes at nonzero limiting strain norm."""
from collections import defaultdict
from spatial_curve_infinity_polar_time import (
    ring, x, H, sigma, pjets, kjets, parameters, profile_names, A, zero, reduce, rows,
    coefficient,
)
import sympy as sp


def lower_faces():
    # In this ring x now represents t=1/p, P0 represents q=p/z, and Pj for j>0 is (E^j q)/q.
    q = pjets[0]
    physical = []
    for row,divisor in zip(rows(),(1,2,3)):
        terms = defaultdict(int)
        for e,c in row.to_dict().items():
            power = list(e)
            power[3] += power[0]+sum(power[4:8])
            terms[tuple(power)] += c
        poly = ring.from_dict({e:c for e,c in terms.items() if c})
        assert min(e[3] for e in poly.to_dict()) == divisor
        normalized = poly // q**divisor
        assert all(e[0] or any(e[8:13]) for e in normalized.to_dict())
        physical.append(normalized)

    def q_coefficient(poly,j):
        return ring.from_dict({(*e[:3],0,*e[4:]):c for e,c in poly.to_dict().items() if e[3] == j})

    def truncate(poly):
        return reduce(poly % q**3)

    def evaluate(poly, rate):
        rates = [(1-pjets[1])*x,-x*(A+H**2+2*sigma*kjets[0])/2,zero,
                 q*pjets[1],*(pjets[j+1]-pjets[1]*pjets[j] for j in range(1,4)),zero,rate]
        def derivative(f):
            return truncate(sum((f.derivative(i)*v for i,v in enumerate(rates) if v), zero))

        jets = [rate,derivative(rate)]
        jets.append(derivative(jets[-1]))
        factors = defaultdict(dict)
        for e,c in poly.to_dict().items():
            if e[3] < 3:
                factors[e[9:12]][*e[:9],0,0,0,*e[12:]] = c
        total = zero
        for powers,terms in factors.items():
            value = ring.from_dict(terms)
            for power,jet in zip(powers,jets):
                for _ in range(power):
                    value = truncate(value*jet)
            total += value
        return truncate(total)

    first = q_coefficient(physical[0],0)
    assert first.derivative(9) == 96 and not first.derivative(10) and not first.derivative(11)
    rate = zero
    for j in range(3):
        rate = truncate(rate-q**j*q_coefficient(evaluate(physical[0],rate),j)/96)
    assert not evaluate(physical[0],rate)
    profile = dict(zip(profile_names,parameters))
    m,k1,h03,h12 = (profile[name] for name in ("m","k1","h03","h12"))
    K = kjets[0]
    transverse_rate = (16*H*K-8*sigma*H*m**2+24*H*h03-32*sigma*K*m
                       -16*A*m+8*A*k1-8*h12+15)
    assert 96*q_coefficient(rate,0) == -x*transverse_rate
    residuals = [evaluate(row,rate) for row in physical[1:]]
    contacts = []
    for row,power,degree in zip(residuals,(3,4),(4,5)):
        assert not q_coefficient(row,0)
        linear = q_coefficient(row,1)
        contact = coefficient(linear,power)
        assert linear == x**power*contact
        assert all(not any(e[3:8]) and not any(e[9:13]) for e in contact.to_dict())
        assert max(e[1]+e[8] for e in contact.to_dict()) == degree
        contacts.append(contact)
    assert not coefficient(q_coefficient(residuals[0],2),0)

    U = contacts[0]
    top = ring.from_dict({e:c for e,c in U.to_dict().items() if e[1]+2*e[8] >= 5})
    assert 3*top == 1472*H**3*K+2976*sigma*H*K**2
    cubic = ring.from_dict({(e[0],0,*e[2:]):c for e,c in U.to_dict().items() if e[1] == 3})
    assert 3*cubic == 64*(23*K+3*h03-sigma*m**2)
    zero_indices = (8, *[13+profile_names.index(name) for name in ("m","h03")])
    quadratic = ring.from_dict({(e[0],0,*e[2:]):c for e,c in U.to_dict().items()
                                if e[1] == 2 and not any(e[j] for j in zero_indices)})
    assert 3*quadratic == 64*A*k1-64*h12+141
    YU = reduce(48*(A+H**2+2*sigma*K)*U.derivative(1)+transverse_rate*U.derivative(8))
    assert max(e[1]+2*e[8] for e in YU.to_dict()) == 6
    for poly,bound in ((U,3),(YU,4)):
        assert max(e[1] for e in poly.to_dict() if not e[8]) <= bound

    eta = sp.Symbol("eta")
    replacements = {sp.Symbol(f"P{j}"):eta**j for j in range(1,5)}
    replacements[sp.Symbol("sigma")] = sp.I
    first_mixed = coefficient(q_coefficient(residuals[0],2),1)
    at_zero = ring.from_dict({e:c for e,c in first_mixed.to_dict().items() if not e[8]})
    rate_zero = ring.from_dict({e:c for e,c in transverse_rate.to_dict().items() if not e[8]})
    assert not reduce(3*at_zero+8*sigma*(pjets[1]**2-pjets[1]+pjets[2])*rate_zero)
    second = coefficient(q_coefficient(residuals[1],2),0)
    assert all(e[8] for e in second.to_dict())
    actual = sp.sympify(str(second).replace("^","**")).subs(replacements)
    norm = sp.Symbol("K0")
    assert not sp.expand(actual-512*norm*eta*(2*eta-1)*(3*eta-2)*(4*eta-3))
    next_face = coefficient(q_coefficient(residuals[1],2),1)
    at_zero = ring.from_dict({e:c for e,c in next_face.to_dict().items() if not e[8]})
    actual = sp.sympify(str(at_zero).replace("^","**")).subs(replacements)
    at_center = sp.sympify(str(rate_zero).replace("^","**")).subs(replacements)
    assert not sp.expand(3*actual+16*eta*(2*eta-1)*(3*eta-2)*(5*at_center+3))
    print("Verified both norm cases, the all-orders invariant ideal, contact polynomials and "
          "weighted leading terms used to bound all reciprocal slow exponents by 17.")


if __name__ == "__main__":
    lower_faces()
