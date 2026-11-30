"""Physical necessary rows and their evaluation on a real rational quartic."""
from collections import defaultdict
from functools import lru_cache
from flint import fmpq, fmpq_mpoly_ctx
from spatial_curve_zero_norm import sources, profile_names
from spatial_contact_certificate import torsion_index


@lru_cache(None)
def shear_rows():
    labels = ['z', 'w', *('p%d' % j for j in range(4)), *('M%d' % j for j in range(4)), *profile_names]
    ring = fmpq_mpoly_ctx.get(tuple(labels))
    gens = ring.gens()
    z, w = gens[:2]
    p, M, profile = gens[2:6], gens[6:10], gens[10:]
    zero = ring.constant(0)
    flow = [2*z*p[0], w*w+profile[0]-z*z+2*z*M[0], *p[1:], zero, *M[1:], zero]
    strain = [w-p[0]]
    for order in range(3):
        strain.append(sum((strain[-1].derivative(i)*flow[i] for i in range(10)), zero))
    images = list(gens)
    images[2:6] = strain
    result = []
    for source_index in (0, 2, 3):
        grouped = sources()[source_index][1]
        terms = defaultdict(fmpq)
        for (ze, we, le, me, order), group in grouped.items():
            for exponent, coefficient in group.items():
                e = tuple(map(int, exponent))
                terms[ze, we, *e[3:7], *e[torsion_index:torsion_index+4], *e[9:torsion_index]] += coefficient
        zmin = min(e[0] for e, coefficient in terms.items() if coefficient)
        row = ring.from_dict({(e[0]-zmin, *e[1:]): c for e, c in terms.items() if c})
        result.append(row.compose(*images))
    return ring, labels, result


@lru_cache(None)
def quartic_rows(branch, include_third=False):
    _, labels, original = shear_rows()
    ring = fmpq_mpoly_ctx.get(tuple(['y', 'x', 'ix', 'b', 'r', 'j', 'q', *labels[10:]]))
    gens = ring.gens()
    y, x, ix, b, r, j, q = gens[:7]
    zero, one = ring.constant(0), ring.constant(1)
    if branch == 'strong quadratic':
        j, q, u = r/2, one, 1
    elif branch == 'strong linear':
        u = 0
    elif branch == 'weak quadratic':
        j, q, u = zero, one, 1
    elif branch == 'weak linear':
        j, u = zero, 0
    else:
        raise ValueError(branch)
    rel_y, rel_ix = y*y-r+(x-1)**2, x*ix-1
    def reduce(poly):
        return poly % rel_y % rel_ix
    def derive(poly):
        angular = -y*poly.derivative(1)+y*ix**2*poly.derivative(2)+(x-1)*poly.derivative(0)
        return reduce(b*(j+q*x+u*x*x)*angular)
    p = [-b*(j*ix+q+u*x)*y]
    M = [b*((1-u)*x*x+(u-q)*x+(u*r+2*q-2*j-2-r)/2)]
    if branch.startswith('weak'):
        M[0] += b*r*(q-2)*ix/2
    for order in range(3):
        p.append(derive(p[-1]))
        M.append(derive(M[-1]))
    images = [b*x*x, -b*(x+1)*y, *p, *M, *gens[7:]]
    images[10] = b*b*(1-r+j*r)
    @lru_cache(None)
    def monomial(factors):
        if not factors:
            return one
        i, power = factors[-1]
        return reduce(monomial(factors[:-1])*reduce(images[i]**power))
    def evaluate(row):
        return reduce(sum((c*monomial(tuple((i,int(n)) for i,n in enumerate(e) if n))
                           for e,c in row.to_dict().items()), zero))
    return ring, tuple(evaluate(row) for row in original[:3 if include_third else 2])


def coefficient(poly, parity, power):
    ring = poly.context()
    return ring.from_dict({(0, 0, 0, *e[3:]): c for e,c in poly.to_dict().items()
                           if (e[0], e[1], e[2]) == (parity, max(power,0), max(-power,0))})
