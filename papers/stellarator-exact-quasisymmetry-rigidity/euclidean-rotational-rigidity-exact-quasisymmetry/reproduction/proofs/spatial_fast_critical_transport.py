"""Exact sixth-order transverse-profile incompatibility for the critical translation."""
from collections import defaultdict
from functools import lru_cache
from flint import fmpq, fmpq_poly
from spatial_fast_critical_sections import physical_constraints
from spatial_fast_sixth_jets import system, fifth_order_rows
from spatial_fast_mixed_translation import double_translation, longitudinal_polynomials
import sympy as sp
F = fmpq_poly
Z, C = (F([]), F([1]))
NAMES = ('A', 'm', 'k1', 'H', 'h04', 'h30', 'h13', 'k2', 'P2', 'sigma', 'h22')
SK = NAMES.index('sigma')
E0 = tuple([0] * len(NAMES))

def add(a, b):
    d = a.copy()
    for key, c in b.items():
        d[key] = d.get(key, Z) + c
    return dict(((k, v) for k, v in d.items() if v))

def scale(a, x):
    return {k: prod(p, x) for k, p in a.items() if p and x}

def times(a, b):
    d = {}
    for k, p in a.items():
        for l, q in b.items():
            v = [i + j for i, j in zip(k, l)]
            sign = (-1) ** (v[SK] // 2)
            v[SK] %= 2
            v = tuple(v)
            d[v] = d.get(v, Z) + sign * prod(p, q)
    return {k: p for k, p in d.items() if p}

def scalar(a):
    assert all((k == E0 for k in a)), list(a)
    return a.get(E0, Z)

def diff(a, b):
    return add(a, {k: -p for k, p in b.items()})

def prod(a, b):
    return a * b % MOD

def inv(a):
    assert a
    g, n, d = a.xgcd(MOD)
    assert g == C
    return n

def NFpoly(p):
    return F([fmpq(int(q.p), int(q.q)) for q in reversed(p.all_coeffs())])

def number_field(five):
    """Parameterize every surviving five-order residue by its irreducible degree-15 constant."""
    gg = longitudinal_polynomials(*double_translation(five))
    y, s, theta = sp.symbols('y s theta')

    def conv(p):
        return sp.Poly.from_dict({e[:3]: sp.Rational(int(v.p), int(v.q)) for e, v in p.to_dict().items()}, (y, s, theta)).as_expr()
    p, q, r = map(conv, (gg[0][0][1], gg[1][0][1], gg[2][1][1]))
    elim = []
    for term in (q, r):
        h = sp.Poly(sp.resultant(p, term, theta), y, s).primitive()[1].as_expr()
        while not h.subs(s, 0):
            h = sp.cancel(h / s)
        elim.append(h)
    mod = sp.Poly(sp.resultant(*elim, y), s).primitive()[1]
    assert mod.degree() == 15 and mod.is_irreducible
    m = NFpoly(mod.monic())
    root = F([0, 1])
    h = next((f for f in sp.subresultants(*elim, y) if sp.degree(f, y) == 1))

    def quotient(a, b):
        am, bm = [NFpoly(sp.Poly(z, s)) for z in (a, b)]
        g, v, _ = bm.xgcd(m)
        assert g == C
        return am * v % m
    yy = quotient(-h.subs(y, 0), h.diff(y))
    den = NFpoly(sp.Poly(p.diff(theta), s))
    numer = F([])
    for (j,), term in sp.Poly(-p.subs(theta, 0), y).terms():
        numer += yy ** j % m * NFpoly(sp.Poly(term, s))
    g, v, _ = den.xgcd(m)
    assert g == C
    th = numer * v % m
    return (m, root, yy, th)

def evaluations(forms, ell, U0):
    """Return the transport first integral at one geometry, retaining all free profiles."""
    a, b, q0, q1, F0, t0, t1, F1 = forms
    up = Y * U0 + 2 * ell + 2
    spoint = S * fmpq(U0, ell)

    @lru_cache(None)
    def basic(ie, je, ke):
        return prod(prod(up ** ie % MOD, spoint ** je % MOD), T ** ke % MOD)
    vp = Z

    @lru_cache(None)
    def mon(i, j, k, l):
        return prod(basic(i, k, l), vp ** j % MOD)

    def evaluate(p):
        out = {}
        for a, val in p.to_dict().items():
            ap = tuple(map(int, a))
            key = tuple((e for i, e in enumerate(ap[3:]) if i != 3))
            v = mon(ap[0], ap[1], ap[2], ap[6])
            out[key] = out.get(key, Z) + v * val
        return {k: v for k, v in out.items() if v}
    vp = prod(-scalar(evaluate(b)), inv(scalar(evaluate(a))))
    mon.cache_clear()
    assert not evaluate(q0) and (not evaluate(q1)) and (not evaluate(F0))
    (a, b, c), (d, e, f) = [[scalar(evaluate(q.derivative(i))) for i in (0, 1, 2)] for q in (q0, q1)]
    di = inv(prod(a, e) - prod(b, d))
    U_s = prod(prod(b, f) - prod(e, c), di)
    V_s = prod(prod(d, c) - prod(a, f), di)
    A, B, FS = [evaluate(F0.derivative(i)) for i in (0, 1, 2)]
    af = add(FS, add(scale(A, U_s), scale(B, V_s)))
    force = scalar(af)
    assert force
    t0, t1, gt = map(evaluate, (t0, t1, F1))
    U_e = scale(diff(scale(t1, b), scale(t0, e)), di)
    V_e = scale(diff(scale(t0, d), scale(t1, a)), di)
    total = add(gt, add(times(A, U_e), times(B, V_e)))
    out = scale(total, -inv(force) * fmpq(ell, U0))
    src = prod(S * U0, Y + 3) * fmpq(1, 2)
    return scale(add(out, {E0: src}), F([ell]))

def audit():
    global MOD, S, Y, T
    six, _ = system()
    MOD, S, Y, T = number_field(fifth_order_rows(six))

    def section(ell, upper):
        return evaluations(physical_constraints(six, ell, upper), ell, upper)
    d, e = [diff(section(2, U), section(1, U)) for U in (3, 4)]
    keys = (d.keys() | e.keys()) - {E0}
    alpha = next((k for k in sorted(keys) if d.get(k)))
    assert len(keys) == 15
    assert alpha == tuple((int(name in ('H', 'h04')) for name in NAMES))
    for k in keys:
        assert prod(d.get(k, Z), e.get(alpha, Z)) == prod(e.get(k, Z), d[alpha]), k
    nr = prod(e[E0], d[alpha]) - prod(d[E0], e[alpha])
    assert nr

    def reducep(q, p=1009, sval=576):
        return sum((int(v.p) * pow(int(v.q), -1, p) * pow(sval, i, p) for i, v in enumerate(q))) % p
    assert (reducep(MOD), reducep(Y), reducep(T)) == (0, 207, 478)
    assert (reducep(d[alpha]), reducep(nr)) == (936, 220)
    print('Sixth-order transport excludes every order-one nondegenerate fast pole.')
if __name__ == '__main__':
    audit()
