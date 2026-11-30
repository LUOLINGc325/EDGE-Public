"""Full original-equation jets through fifth fast-time order on the nondegenerate null chart."""
from collections import defaultdict
from functools import lru_cache
from flint import fmpq, fmpq_mpoly_ctx
from spatial_null_contact_jets import physical_row, frame as Frame, PARAM_NAMES, weights_at_null
from spatial_null_first_correction import framed
from spatial_null_valuation_certificate import weight_part
from planar_axis_certificate import names, relation, ring as physical
from spatial_contact_certificate import grading, torsion_index
from spatial_contact_certificate import physical_strain_rows
from spatial_null_first_correction import equivalent_rows
R = fmpq_mpoly_ctx.get(('W', 'L', 'iL', 'r', 'B', 'd', 'P', 'iP', 's', 'e', 'c', 'j', 'f', 'A', 'm', 'k1', 'h12', 'H03', 'h04', 'h30', 'h13', 'k2', 'P2', 'sigma'))
W, L, iL, r, B, d, P, iP, s, e, c, j, f, A, m, k1, h12, H03, h04, h30, h13, k2, P2, sigma = R.gens()
zero, one = (R.constant(0), R.constant(1))

def red(q, degree):
    """Truncate e and reduce L/iL and P/iP as reciprocal pairs."""
    out = {}
    for exp, value in q.to_dict().items():
        if exp[9] > degree:
            continue
        a = list(exp)
        for l, k in ((1, 2), (6, 7)):
            common = min(a[l], a[k])
            a[l] -= common
            a[k] -= common
        key = tuple(a)
        out[key] = out.get(key, 0) + value
    return R.from_dict(out)
WideFrame = fmpq_mpoly_ctx.get(tuple(Frame.names()) + ('h30', 'h13', 'k2', 'P2', 'sigma'))

def higher_pure(raw, height, phase, dist, degree):
    """The pure deficit-five band lies outside the original ordinary normal filtration."""
    groups = defaultdict(dict)
    for ex, c0 in weight_part(raw % relation, height - dist).to_dict().items():
        p = list(ex)
        prof = tuple(p[9:torsion_index])
        p[9:torsion_index] = [0] * len(prof)
        groups[prof][tuple(p)] = c0
    real, imag = ({}, {})
    for prof, terms in groups.items():
        factors = dict(zip(names[9:torsion_index], prof))
        pex = tuple((factors[k] for k in PARAM_NAMES))
        num, pad = framed(physical.from_dict(terms), False)
        for a, c0 in num.to_dict().items():
            gap = {4: 2, 5: 3, 7: 4}[height] - a[4] - a[5] - 2 * (a[7] + a[8]) - 3 * (a[9] + a[10])
            if gap + dist - 3 > degree:
                continue
            extra = [k for k, v in factors.items() if v and k not in PARAM_NAMES]
            assert set(extra) <= set(('h30', 'h13', 'k2', 'P2'))
            ep = dist - 2
            power = -a[0] + pad + a[3] - a[5] - a[8] - a[10] + phase + ep + factors['h03']
            key = (a[1], a[2] + a[3], 0, 0, a[4], a[5], a[8], a[7], a[9], a[10], 1, ep) + pex + tuple((factors[key] for key in ('h30', 'h13', 'k2', 'P2'))) + (power % 2,)
            part = real
            part[key] = part.get(key, 0) + (-1) ** (power // 2 % 2) * c0
    assert not WideFrame.from_dict(imag)
    return WideFrame.from_dict(real)

def audit_orders(raw, height, degree):
    """Audit every omitted curvature band and every N denominator expansion against the new e-order."""
    high = {4: 2, 5: 3, 7: 4}[height]
    for a in raw.to_dict():
        dist = height - grading(a)[2] // 2
        gap = high - sum((j * (a[3 + j] + a[torsion_index + j]) for j in range(4)))
        old = set(weights_at_null(dist))
        if dist >= 2 and gap + dist - 3 <= degree:
            assert (0, dist - 2, 1, 0, 0) in old or dist == 5
        for n in range(2):
            if dist + gap + 3 * n > degree:
                continue
            if dist < 2:
                assert (n, dist, 0, n, 0) in old
            else:
                assert all(((j, dist, 0, n, n + 2 - j) in old for j in range(1, n + 2)))
        assert dist + gap + 6 > degree

@lru_cache(None)
def frames(degree):
    rows = []
    for raw, h, ph in zip(equivalent_rows(physical_strain_rows()), (4, 5, 7), (0, 1, 1)):
        audit_orders(raw, h, degree)
        wide = WideFrame.from_dict({a + (0,) * 5: c for a, c in physical_row(raw, h, ph).to_dict().items()})
        if degree >= 4:
            wide += higher_pure(raw, h, ph, 5, degree)
        rows.append(wide)
    return rows

def wide_system(degree):
    """Compute R0,H0,H1,H2 before normalizing the instantaneous radial speed to one."""
    assert degree <= 5
    coef = [A, m, k1, h12, H03, h04, h30, h13, k2, P2, sigma]
    a, mass, _, _, H, *_ = coef
    eta = mass ** 2 + 3 * H
    eg = eta * e * s * iP
    N = -eta ** 3 * e ** 3 * s ** 2 * iP ** 3 * iL / 2
    base = (W, L, iL, N, r, B, d, c, j, f, one, one)
    full = (*base, *coef)
    ref = (*base, zero, one, *[zero] * 9)
    rows = []
    for frame, hi in zip(frames(degree), (2, 3, 4)):
        groups = defaultdict(dict)
        for p, val in frame.to_dict().items():
            forced, eg_exp = p[10:12]
            gap = hi - p[4] - p[5] - 2 * (p[6] + p[7]) - 3 * (p[8] + p[9])
            ord_ = gap + eg_exp - forced + 3 * p[3]
            if ord_ <= degree:
                groups[forced, eg_exp, gap][p] = val
        raw = zero
        for (forced, n, gap), terms in groups.items():
            pref = P * e ** (gap - 1) if forced and n == 0 else s * eg ** (n - 1) * e ** gap if forced else eg ** n * e ** gap
            part = frame.context().from_dict(terms)
            band = part.compose(*(ref if forced and n == 0 else full))
            if forced and n == 0:
                assert not red(part.compose(*full) - eta * band, degree)
            raw += red(pref * band, degree)
        rows.append(red(raw, degree))
    dx = 2 * e * (W - L)
    dL = L * (r - B - dx) + B * N
    rates = [e * (W * W + 1 + 2 * (L - N) - a * eg ** 2) - W * dx, dL, -iL ** 2 * dL, zero, d - 2 * r * B - dx * B, zero, -2 * r * P, 2 * r * iP, (-2 * r - dx) * s]

    def clip(q):
        return red(q, degree)

    def along(q):
        return clip(sum((q.derivative(i) * a for i, a in enumerate(rates) if a), zero))

    def subst(q, images):
        return clip(q.compose(*(images.get(i, v) for i, v in enumerate(R.gens()))))
    D, F, T = rows
    assert D.derivative(10) == -16 and F.derivative(12) == 16
    radial = (D + 16 * c) / 16
    rates[3] = clip(radial - r * r - B * B - r * dx)
    third = clip(along(radial) + (2 * dx + r) * radial + B * d)
    jets = {10: radial, 11: third, 12: zero}
    angular = -subst(F, jets) / 16
    rates[5] = clip(angular - B * radial - r * d - 2 * dx * d)
    jets[12] = angular
    result = [-subst(T, jets) / 32]
    out = [result[0]]
    for k in range(3):
        result.append(along(result[-1]))
        h, mod = divmod(result[-1] + (8 + 2 * k) * r * result[-2], e)
        assert not mod
        out.append(h)
    return out
