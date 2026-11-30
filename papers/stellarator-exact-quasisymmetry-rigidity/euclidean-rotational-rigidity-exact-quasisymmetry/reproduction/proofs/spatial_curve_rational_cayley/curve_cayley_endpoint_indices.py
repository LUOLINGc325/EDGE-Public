"""Check all angular indices below a=sqrt(z) in the strong fixed-point charts."""
from math import prod
import sympy as sy
import spatial_curve_finite0_strongM_indices as source


def check():
    q, b, chi, n = source.r, source.b, source.u, source.a
    H40 = source.pr[8]
    R = sy.symbols('R')
    matrix = sy.Matrix(source.matrix())
    row = source.eval0(source.rows[2])
    real_profile = {source.pr[7]: 0, source.pr[10]: 0}
    for c, N in [(sy.Integer(1), None), (sy.Rational(2, 3), sy.I/2),
                 (sy.Rational(7, 16), sy.sqrt(2)/16)]:
        substitution = dict(real_profile, **{})
        substitution[chi] = c
        if N is not None:
            substitution[n] = N
        bracket = sy.factor(row.subs(substitution, simultaneous=True))
        height = sy.solve(bracket, H40)[0]
        m = matrix.subs(substitution, simultaneous=True).subs(H40, height)
        p01 = sy.factor(m.extract([0, 1], [0, 1]).det())
        p02 = sy.factor(m.extract([0, 2], [0, 1]).det())
        if N is None:
            first = sy.factor(p01/(b**3*(q-3))).subs(n**2, R)
            second = sy.factor(p02/(131072*n**5*b**3*(q-3))).subs(n**2, R)
            result = sy.factor(sy.resultant(first, second, R))
            target = -49152*(q-4)**2*(q-2)*(2*q-3)**2*(5*q-3)*(4*q**2-8*q+7)
            assert sy.factor(result - target) == 0
            tiny = sy.factor(sy.gcd(first.subs(q, sy.Rational(3,5)), second.subs(q, sy.Rational(3,5))))
            assert sy.degree(tiny, R) == 1 and tiny.subs(R, -sy.Rational(1,4)) == 0
            print('chi=1: the only low positive root is q=3/5 at n^2=-1/4.', flush=True)
        else:
            p01 = sy.Poly(p01, q).monic().as_expr()
            p02 = sy.Poly(p02, q).monic().as_expr()
            gcd = sy.factor(sy.gcd(p01, p02))
            print('chi', c, 'angular-minor gcd', gcd, flush=True)
            roots = sy.roots(gcd, q)
            assert sum(roots.values()) == sy.degree(gcd, q)
            for root in roots:
                assert root.is_real is False or root <= 0 or root >= 1
        assert 2/c-1 >= 1


if __name__ == '__main__':
    check()
