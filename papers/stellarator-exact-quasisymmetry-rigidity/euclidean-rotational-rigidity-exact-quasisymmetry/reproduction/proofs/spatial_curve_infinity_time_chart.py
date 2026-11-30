"""Normalized physical curl rows near z=infinity with bounded time slope."""
from collections import defaultdict
from functools import lru_cache
from math import comb

from flint import fmpq_mpoly_ctx
from spatial_vertical_transport import characteristic_rows, profile_names


ring = fmpq_mpoly_ctx.get(("x", "H", "sigma", *(f"p{j}" for j in range(5)),
                           *(f"K{j}" for j in range(5)), *profile_names))
x, H, sigma, *coordinates = ring.gens()
pjets, kjets = coordinates[:5], coordinates[5:10]
profiles = dict(zip(profile_names, coordinates[10:]))
A = profiles["A"]
zero, one = ring.constant(0), ring.constant(1)


def reduce(poly):
    return poly % (sigma**2 + 1)


def coefficient(poly, order):
    return ring.from_dict({(0, *e[1:]): c for e, c in poly.to_dict().items() if e[0] == order})


def flow_derivative(poly):
    rates = [-2*pjets[0]*x, A+H**2+2*sigma*kjets[0], zero,
             *pjets[1:], zero, *kjets[1:], zero]
    return reduce(sum((poly.derivative(j)*v for j, v in enumerate(rates) if v), zero))


def strain_jets(first, sign):
    jets = [first]
    for _ in range(3):
        jets.append(reduce(flow_derivative(jets[-1]) + sign*2*pjets[0]*jets[-1]))
    return jets


@lru_cache(None)
def physical_rows():
    """Substitute xM and (L-sigma M)/x into each complete physical row."""
    m = strain_jets(1 + sigma*x*(pjets[0]-H) + sigma*x**2*kjets[0], 1)
    n = strain_jets(kjets[0], -1)
    images = (*m, *n, sigma, *profiles.values())

    @lru_cache(None)
    def product(exponents):
        if not any(exponents):
            return one
        j = next(k for k, v in enumerate(exponents) if v)
        lower = (*exponents[:j], exponents[j]-1, *exponents[j+1:])
        return reduce(product(lower)*images[j])

    rows = []
    for raw, height, common in zip(characteristic_rows(), (4, 5, 7), (3, 4, 5)):
        groups = defaultdict(lambda: defaultdict(int))
        for e, scalar in raw.to_dict().items():
            zp = e[0]-e[1]
            wp = int(e[2])
            mjet, njet = e[3:7], e[7:11]
            for j in range(wp+1):
                power = height-zp-wp+j-sum(mjet)+sum(njet)
                phase = e[11]+wp-j
                groups[power, j][*mjet, *njet, phase%2, *e[12:]] += (
                    scalar*comb(wp,j)*(-1)**(phase//2)
                )
        row = zero
        for (power, j), terms in groups.items():
            assert power >= 0
            row += x**power*H**j*sum((c*product(e) for e, c in terms.items() if c), zero)
        row = reduce(row)
        assert min(e[0] for e in row.to_dict()) == common
        assert row.derivative(ring.gens().index(profiles["P2"])) == row.derivative(ring.gens().index(profiles["k2"]))
        rows.append(row // x**common)
    return rows


def normalized_rows(depth=2):
    """Eliminate X(K) with its unit pivot at x=0. All substitutions keep the requested Taylor order."""
    raw = physical_rows()
    cutoff = x**(depth+1)

    def truncate(poly):
        return reduce(poly % cutoff)

    def evaluate(poly, first_rate):
        rates = [-2*pjets[0]*x, A+H**2+2*sigma*kjets[0], zero, *pjets[1:], zero, first_rate]

        def differentiate(f):
            return truncate(sum((f.derivative(i)*v for i,v in enumerate(rates) if v), zero))

        derivatives = [first_rate, differentiate(first_rate)]
        derivatives.append(differentiate(derivatives[-1]))
        groups = defaultdict(dict)
        for e, c in poly.to_dict().items():
            if e[0] <= depth:
                groups[e[9:12]][*e[:9], 0, 0, 0, *e[12:]] = c
        total = zero
        for powers, data in groups.items():
            term = ring.from_dict(data)
            for power, jet in zip(powers, derivatives):
                for _ in range(power):
                    term = truncate(term*jet)
            total += term
        return truncate(total)

    first = coefficient(raw[0], 0)
    assert first.derivative(9) == -48 and not first.derivative(10) and not first.derivative(11)
    rate = zero
    for j in range(depth+1):
        rate = truncate(rate + x**j*coefficient(evaluate(raw[0],rate),j)/48)
    assert not evaluate(raw[0], rate)
    residuals = [evaluate(f, rate) for f in raw[1:]]
    for residual in residuals:
        assert not coefficient(residual, 0)
        boundary = coefficient(residual, 1)
        assert all(not boundary.derivative(i) for i in range(3, 8))
    return rate, *residuals
