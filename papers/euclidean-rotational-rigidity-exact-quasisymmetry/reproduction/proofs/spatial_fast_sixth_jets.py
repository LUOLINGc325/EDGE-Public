"""Full six-order physical fast jets in the nondegenerate characteristic chart."""
from collections import defaultdict
from functools import lru_cache
from math import comb
from flint import fmpq_mpoly_ctx
import spatial_fast_full_jets as fifth
from spatial_contact_certificate import physical_strain_rows, grading, torsion_index
from spatial_null_first_correction import equivalent_rows, framed
from planar_axis_certificate import names, relation, ring as physical
R = fmpq_mpoly_ctx.get(fifth.R.names() + ('h22',))
Frame = fmpq_mpoly_ctx.get(fifth.WideFrame.names() + ('h22',))
W, L, iL, r, B, d, P, iP, s, e, c, j, f, *prof = R.gens()
A, m, k1, h12, H03, h04, h30, h13, k2, P2, sigma, h22 = prof
zero, one = (R.constant(0), R.constant(1))
params = fifth.PARAM_NAMES + ('h30', 'h13', 'k2', 'P2', 'sigma', 'h22')

def red(poly, degree):
    terms = defaultdict(int)
    for a, val in poly.to_dict().items():
        if a[9] > degree:
            continue
        a = list(a)
        for n in (1, 6):
            z = min(a[n], a[n + 1])
            a[n] -= z
            a[n + 1] -= z
        if a[23] // 2 % 2:
            val = -val
        a[23] %= 2
        terms[tuple(a)] += val
    return R.from_dict(terms)

def norm_terms(dist, gap, depth):
    """Expand the pure value and the regular quotient by N(2L−N), to the required order."""
    if dist >= 2 and gap + dist - 3 <= depth:
        yield (0, dist - 2, 1, 0, 0)
    for n in range((depth - gap - dist) // 3 + 1):
        if dist < 2:
            yield (n, dist, 0, n, 0)
        else:
            for j in range(1, n + 2):
                yield (j, dist, 0, n, n + 2 - j)

@lru_cache(None)
def frames(depth):
    """Read every physical curvature band, including terms with two normal factors."""
    ans = []
    for raw, height, phase, maximum in zip(equivalent_rows(physical_strain_rows()), (4, 5, 7), (0, 1, 1), (2, 3, 4)):
        bands = defaultdict(lambda: defaultdict(dict))
        for a, val in (raw % relation).to_dict().items():
            d = height - grading(a)[2] // 2
            prof = a[9:torsion_index]
            key = list(a)
            key[9:torsion_index] = [0] * len(prof)
            bands[d][prof][tuple(key)] = val
        terms = defaultdict(int)
        for dist, groups in bands.items():
            for profile, group in groups.items():
                fac = dict(zip(names[9:torsion_index], profile))
                n, pad = framed(physical.from_dict(group), dist < 2)
                for a, value in n.to_dict().items():
                    gap = maximum - a[4] - a[5] - 2 * (a[7] + a[8]) - 3 * (a[9] + a[10])
                    for j, ep, hp, np, inv in norm_terms(dist, gap, depth):
                        if a[3] < j:
                            continue
                        power = -a[0] + pad + a[3] - a[5] - a[8] - a[10] + phase + ep + fac['h03']
                        pars = tuple((fac.get(k, 0) if k != 'sigma' else power % 2 for k in params))
                        assert all((not p or k in params for k, p in fac.items())), (dist, gap, fac)
                        key = (a[1], a[2] + a[3] - j, inv, np, a[4], a[5], a[8], a[7], a[9], a[10], hp, ep) + pars
                        terms[key] += value * comb(int(a[3]), int(j)) * (-1) ** ((power // 2 + j) % 2) / 2 ** int(inv)
        ans.append(Frame.from_dict(terms))
    return ans

def raw_rows(depth):
    eta = m * m + 3 * H03
    sigma_e = eta * e * s * iP
    disc = eta ** 3 * e ** 3 * s ** 2 * iP ** 3
    N = -disc * iL / 2
    if depth >= 6:
        N += disc ** 2 * iL ** 3 / 8
    base = (W, L, iL, N, r, B, d, c, j, f, one, one)
    full = (*base, *prof)
    ref = (*base, zero, one, *[zero] * (len(prof) - 2))
    rows = []
    for frame, hi in zip(frames(depth), (2, 3, 4)):
        groups = defaultdict(dict)
        for a, val in frame.to_dict().items():
            gap = hi - a[4] - a[5] - 2 * (a[6] + a[7]) - 3 * (a[8] + a[9])
            groups[a[10], a[11], gap][a] = val
        raw = zero
        for (forcing, n, gap), terms in groups.items():
            coeff = frame.context().from_dict(terms)
            pref = (P * e ** (gap - 1) if n == 0 else s * sigma_e ** (n - 1) * e ** gap) if forcing else sigma_e ** n * e ** gap
            band = coeff.compose(*(ref if forcing and n == 0 else full))
            if forcing and n == 0:
                assert not red(coeff.compose(*full) - eta * band, depth)
            raw += red(pref * band, depth)
        rows.append(red(raw, depth))
    return (rows, N, sigma_e)

def system(depth=6, order=3):
    """Compute R0 and its three divided differential consequences before fixing r=1."""
    assert 0 <= depth <= 6
    (D, F, T), N, eg = raw_rows(depth)
    dx = 2 * e * (W - L)
    dL = L * (r - B - dx) + B * N
    vf = [e * (W * W + 1 + 2 * (L - N) - A * eg ** 2) - W * dx, dL, -iL ** 2 * dL, zero, d - 2 * r * B - dx * B, zero, -2 * r * P, 2 * r * iP, (-2 * r - dx) * s]
    clip = lambda q: red(q, depth)

    def along(q):
        return sum((clip(q.derivative(i) * a) for i, a in enumerate(vf) if a), zero)

    def subst(q, images):
        return clip(q.compose(*(images.get(i, v) for i, v in enumerate(R.gens()))))
    assert D.derivative(10) == -16 and F.derivative(12) == 16
    radial = (D + 16 * c) / 16
    vf[3] = clip(radial - r * r - B * B - r * dx)
    third = clip(along(radial) + (2 * dx + r) * radial + B * d)
    jets = {10: radial, 11: third, 12: zero}
    angular = -subst(F, jets) / 16
    vf[5] = clip(angular - B * radial - r * d - 2 * dx * d)
    jets[12] = angular
    R0 = -subst(T, jets) / 32
    out = [R0]
    run = R0
    for k in range(order):
        nxt = along(run)
        H, rem = divmod(nxt + (8 + 2 * k) * r * run, e)
        assert not rem
        run = nxt
        out.append(H)
    return (out, vf)

def fifth_order_rows(sixth):
    """Forget the extra profile variable after projecting each physical row to order five."""
    projected = []
    for i, row in enumerate(sixth):
        terms = red(row, 5 if i == 0 else 4).to_dict()
        assert all((exponents[-1] == 0 for exponents in terms))
        projected.append(fifth.R.from_dict({exp[:-1]: val for exp, val in terms.items()}))
    return projected
