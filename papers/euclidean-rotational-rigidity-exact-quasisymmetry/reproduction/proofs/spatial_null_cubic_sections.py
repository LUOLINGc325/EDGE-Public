"""Projective degree bound for cubic-contact endpoints at a nonconstant forcing."""

from functools import lru_cache

from flint import fmpq, nmod_mpoly_ctx

from spatial_null_cubic_endpoint import L, S, W, beta, chi, d, endpoint, r, zero
from spatial_null_endpoint_sections import hilbert_data


PRIME = 1009


def frozen_system():
    """Undo x=1 before taking a projective section. S,chi have geometric weight zero."""
    flow, residual = endpoint()
    weights = (1,1,1,1,2,0)
    frozen = [f + n*2*(W-L)*v for f,n,v in zip(flow, weights, (W,L,r,beta,d,S))]

    def homogeneous(poly, degree):
        terms = {}
        for e,c in poly.to_dict().items():
            weight = sum(e[:4]) + 2*e[4]
            assert weight <= degree and not any(e[7:])
            terms[(degree-weight, *e[:7])] = c
        return terms

    dx = {(1,1,0,0,0,0,0,0): 2, (1,0,1,0,0,0,0,0): -2}
    rates = [dx, *(homogeneous(f, n+1) for f,n in zip(frozen, weights))]
    equation = homogeneous(residual, 4)
    def at_base(poly):
        return sum((c*r**e[3]*beta**e[4]*d**e[5]*S**e[6]*chi**e[7]
                    for e,c in poly.items() if not any(e[:3])), zero)

    base_rates = [at_base(poly) for poly in rates]
    assert not any(base_rates[:3])
    conics = (2*r*r-2*r*beta+d, 2*r*r+2*r*beta-d)
    assert at_base(equation) == conics[0]*conics[1]
    for conic in conics:
        velocity = sum((conic.derivative(i)*base_rates[i+1] for i in (2,3,4)),zero)
        assert not velocity % conic
    return rates, equation


def section_forms(system, chi, scale, order=8):
    """Taylor-expand the actual field and residual, with only the initial state on the slice."""
    ring = nmod_mpoly_ctx.get(("W","L","r","b","u"), PRIME)
    W, L, r, b, u = ring.gens()
    zero, one = ring.constant(0), ring.constant(1)
    x = 792*W + 120*L + 72*r + 975*b + 329*u
    values = [[z] + [zero]*order for z in (x,W,L,r,b,u*u,scale*one)]

    def coefficients(terms):
        result = []
        for e,c in terms.items():
            c = fmpq(c)
            residue = int(c.p)*pow(int(c.q),-1,PRIME)*pow(chi,int(e[7]),PRIME) % PRIME
            if residue:
                result.append((tuple(map(int,e[:7])), residue))
        return result

    field, residual = system
    speeds, equation = list(map(coefficients, field)), coefficients(residual)
    rows = []
    for n in range(order+1):
        @lru_cache(None)
        def monomial(exponents, degree):
            if not any(exponents):
                return one if degree == 0 else zero
            i = next(j for j,p in enumerate(exponents) if p)
            lower = list(exponents)
            lower[i] -= 1
            return sum((v*monomial(tuple(lower), degree-k)
                        for k,v in enumerate(values[i][:degree+1]) if v), zero)

        def coefficient(poly):
            return sum((c*monomial(e,n) for e,c in poly),zero)

        rows.append(coefficient(equation))
        assert all(sum(e) == 4+n for e in rows[-1].to_dict())
        if n < order:
            corrections = [coefficient(f)*pow(n+1,-1,PRIME) for f in speeds]
            for series, v in zip(values, corrections):
                series[n+1] = v
        monomial.cache_clear()
    return rows


if __name__ == "__main__":
    system = frozen_system()
    prefix = (1,4,10,20,34,51,69,85,95,95,81,50,0,-68,-150,-239)
    for parameter, tail in ((5,-36), (pow(2,-1,PRIME),-36), (9*pow(8,-1,PRIME) % PRIME,-36), (0,-34)):
        rows = section_forms(system, parameter, 2)
        dimension, numerator = hilbert_data(("W","L","r","b","u"), rows)
        assert dimension == 1 and numerator == (*prefix,tail,0)
        assert sum(numerator) == (104 if parameter == 0 else 102)
    print("The generic hyperplane section bounds are 102 for generic chi and chi=1/2,9/8,5, "
          "and 104 for chi=0.")
