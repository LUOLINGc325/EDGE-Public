"""Exact local coefficients on rational geometry sections before the residue field specialization."""
from collections import defaultdict
from functools import lru_cache
from math import comb
from flint import fmpq, fmpq_mpoly_ctx
K = fmpq_mpoly_ctx.get(('u', 'v', 's', 'A', 'm', 'k1', 'theta', 'H', 'h04', 'h30', 'h13', 'k2', 'P2', 'sigma', 'h22'))
u, v, s, A, m, k1, theta, H, h04, h30, h13, k2, P2, sigma, h22 = K.gens()
one, zero = (K.constant(1), K.constant(0))
N = 5

def terms_at(row, l, U0):
    """Substitute the two affine fast variables, keeping the angular second jet free."""
    r = defaultdict(fmpq)
    for a, v in row.to_dict().items():
        a = tuple(map(int, a))
        if a[9] + a[5] > N:
            continue
        key = (a[4], a[5], a[6] - a[7], a[8], a[9], a[13:])
        r[key] += v * fmpq(U0 - 1) ** a[0] * fmpq(l) ** (a[1] - a[2])
    blocks = defaultdict(lambda: defaultdict(fmpq))

    @lru_cache(None)
    def expand_b(b, p, depth):
        vals = []
        for i in range(min(b, depth) + 1):
            c = fmpq(comb(b, i) * (-1) ** (b - i))
            bp = fmpq(1)
            for j in range(depth - i + 1):
                vals.append((i, j, c * bp * fmpq(4, U0) ** (p - j)))
                bp = bp * (p - j) / (j + 1)
        return vals
    for (b, d, p, s0, e, prof), value in r.items():
        if not value:
            continue
        for i, j, binom in expand_b(b, p, N - d - e):
            blocks[e + i + j, d][i, j, s0, *prof] += value * binom
    return {k: K.from_dict(cols) for k, cols in blocks.items()}

def composed(raw, dcoeff, n):

    @lru_cache(None)
    def power(k, h):
        if k == 0:
            return one if h == 0 else zero
        if h < k:
            return zero
        if k == 1:
            return dcoeff[h]
        return sum((dcoeff[i] * power(k - 1, h - i) for i in range(1, h - k + 2)), zero)
    return sum((q * power(k, n - j) for (j, k), q in raw.items() if k + j <= n), zero)

def physical_constraints(raw, l, U):
    """Eliminate the second angular jet, then form the three regular implicit equations."""
    parts = [terms_at(row, l, U) for row in raw]
    d = [zero] * (N + 1)
    for j in range(1, N + 1):
        d[j] = composed(parts[0], d, j) / 4
        assert not composed(parts[0], d, j)
    pol = [[composed(q, d, j) for q in parts[1:]] for j in range(2, N + 1)]
    args = list(K.gens())
    args[6] = theta + A * k1 - 2 * A * m
    for row in pol:
        row[2] += 4 * row[1]
        for j, q in enumerate(row):
            row[j] = q.compose(*args) % (sigma * sigma + 1)
    Q, T, M, Nj = pol
    a = Q[0].derivative(1)
    b = Q[0] - a * v
    c = Q[1].derivative(1)
    d = Q[1] - c * v
    assert not Q[2] and (not a.derivative(1)) and (not c.derivative(1))
    pp = a * d - b * c
    alpha = T[2].derivative(1)
    gam = T[2] - alpha * v
    assert not alpha.derivative(1)
    g, rem = divmod(a * gam - alpha * b, pp)
    assert not rem
    t = alpha - g * c
    j = a * g
    f0 = a * M[2] - t * T[0] - j * T[1]
    f1 = a * Nj[2] - t * M[0] - j * M[1]
    return (a, b, Q[0], Q[1], f0, T[0], T[1], f1)
