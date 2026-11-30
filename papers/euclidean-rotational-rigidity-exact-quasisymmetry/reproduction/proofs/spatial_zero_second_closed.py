"""Original curl coefficients at every large/small curvature pole on M=0."""
import sympy as s
from spatial_zero_second_strain import physical_strain_rows, transfer, params

def as_sym(poly, img):
    result = 0
    for a, c in poly.to_dict().items():
        coef = s.Rational(str(c))
        for i, k in enumerate(a):
            if k:
                coef *= img[i] ** k
        result += coef
    return result

def eval_band(poly, weight, substitutions):
    terms = poly.to_dict()
    height = max((weight(a) for a in terms))
    chosen = {a: c for a, c in terms.items() if weight(a) == height}
    assert all((not any(a[7:]) for a in chosen))
    band = poly.context().from_dict(chosen)
    return (height, s.factor(as_sym(band, substitutions)))

def test():
    D, F, T = [transfer(row) for row in physical_strain_rows()]
    c, h, d = s.symbols('c h d', nonzero=True)
    jet = lambda a: a[2] + sum(((j + 1) * a[3 + j] for j in range(4)))
    assert max((a[1] for a in D.to_dict())) == 1
    assert all((jet(a) <= 2 for a in D.to_dict() if a[1]))
    assert max((jet(a) for a in D.to_dict())) == 4
    bare_weight = lambda a: jet(a)

    def jetimgs(W, L, U, Y):
        return [1, 1, W, L, U, Y, 0] + [0] * len(params)
    n, b0 = eval_band(D, bare_weight, jetimgs(0, -1, -h, -2 * h * h))
    assert n == 4 and s.factor(b0 + 16 * h * (3 * h + 2)) == 0
    n, b1 = eval_band(D, bare_weight, jetimgs(h, h - 1, h * (h - 1), 2 * h * h * (h - 1)))
    assert s.factor(b1 + 40 * h * (h - 1) ** 2) == 0
    n, b2 = eval_band(D, bare_weight, jetimgs(1, d, d, 2 * d))
    assert s.factor(b2 - 40 * d * d * (d - 1)) == 0
    assert all((a[0] - a[1] + jet(a) <= 4 for a in D.to_dict()))
    slope = (c * c - 1) / (2 * c)
    left = (c * c + 1) / (2 * c)
    imgs = jetimgs(c, left, 2 * slope * left, 8 * slope ** 2 * left)
    imgs[6] = 48 * slope ** 3 * left
    co = []
    for row, weight in [(D, 4), (F, 5), (T, 7)]:
        n, val = eval_band(row, lambda a: a[0] - a[1] + jet(a), imgs)
        assert n == weight
        co.append(s.fraction(val)[0])
        print('balanced', weight, s.factor(co[-1]))
    g = s.Poly(s.gcd_list(co), c).monic().as_expr()
    assert s.Poly(g, c).sqf_part().as_expr() == c * c + 1
    ZZ, RR, LL, VV, YY = s.symbols('ZZ RR LL VV YY', nonzero=True)
    xs = s.symbols(' '.join(params))
    q = s.expand(as_sym(D, [ZZ, 1 / ZZ, s.I * ZZ + RR, LL, ZZ * LL * VV, ZZ ** 2 * LL * YY, 0, *xs]))
    primary = 0
    for term in s.Add.make_args(q):
        e = term.as_powers_dict()
        ex = lambda d0: e.get(ZZ, 0) + d0 * e.get(LL, 0) + max(d0, 0) * e.get(RR, 0)
        assert all((ex(j) <= 2 + 2 * j for j in (-1, 0, 1)))
        if ex(0) == 2:
            assert ex(-1) == 0 and ex(1) == 4
            primary += term / (ZZ ** 2 * LL ** 2)
    assert s.simplify(primary / 16 - (-1 + s.I * VV / 2 - VV ** 2 - YY)) == 0
    indicial = s.expand(primary.subs({VV: 2 * s.I * d, YY: -4 * d * (d + 1)}) / 16)
    assert indicial == 8 * d * d + 3 * d - 1 and s.discriminant(indicial, d) == 41
    print('High-p and high-w poles, balanced branches, and the irrational residual exponents verified.')
if __name__ == '__main__':
    test()
