"""Certified slopes for finite-depth *ideal* three-material laminates.

Run with Python 3.10+ and no additional packages. This uses the antisymmetric
entry h itself, not h/b. For (alpha,beta)=(1,2), add b J to every local
tensor and to the effective tensor. More generally use local longitudinal
resistivities (beta-alpha)*r and Hall slopes alpha+(beta-alpha)*u for
(r,u)=(T^2,0),(1/T,0),(1/T,1), so H'(1)=alpha+(beta-alpha)*h'(1).

No finite spatial period, experimental realization or optimal cost is certified.
"""
from decimal import Context, Decimal, ROUND_FLOOR, ROUND_CEILING

lo = Context(prec=140, rounding=ROUND_FLOOR)
hi = Context(prec=140, rounding=ROUND_CEILING)


class I:
    """Closed interval with outward rounding. All divisors are positive."""

    def __init__(self, a, b=None):
        self.l, self.r = Decimal(a), Decimal(a if b is None else b)
        assert self.l.is_finite() and self.r.is_finite() and self.l <= self.r

    def __neg__(self):
        return I(self.r.copy_negate(), self.l.copy_negate())

    def __add__(self, y):
        return I(lo.add(self.l, y.l), hi.add(self.r, y.r))

    def __mul__(self, y):
        pairs = [(a, b) for a in (self.l, self.r) for b in (y.l, y.r)]
        return I(min(lo.multiply(*p) for p in pairs),
                 max(hi.multiply(*p) for p in pairs))

    def inv(self):
        assert self.l > 0
        return I(lo.divide(1, self.r), hi.divide(1, self.l))

    def box(self):
        q = Decimal("0.00000001")
        return f"[{lo.quantize(self.l, q)}, {hi.quantize(self.r, q)}]"


class Jet:
    def __init__(self, value, derivative=I(0)):
        self.v = value if isinstance(value, I) else I(value)
        self.d = derivative

    def __add__(self, y):
        return Jet(self.v+y.v, self.d+y.d)

    def __sub__(self, y):
        return Jet(self.v+(-y.v), self.d+(-y.d))

    def __mul__(self, y):
        return Jet(self.v*y.v, self.d*y.v+self.v*y.d)

    def __truediv__(self, y):
        z = y.v.inv()
        return self * Jet(z, -(z*z*y.d))


one, half, field = Jet(1), Jet("0.5"), Jet(1, I(1))


def lam(P, Q, t, vertical=False):
    # t is the share of Q. vertical=True means normal e_2.
    x, y, h = P
    X, Y, H = Q
    if vertical:
        x, y, X, Y = y, x, Y, X
    s = one-t
    assert s.v.l > 0 and t.v.l > 0
    u, v = s/x, t/X
    a = one/(u+v)
    c = (u*h+v*H)*a
    d = s*y+t*Y+s*t*(h-H)*(h-H)/(s*X+t*x)
    return (d, a, c) if vertical else (a, d, c)


def solve(n, q):
    assert n % 2 == 1 and q >= 3
    T = Jet(q**(n+1))
    r, R = one/T, T*T
    A, L, U = (R, R, Jet(0)), (r, r, Jet(0)), (r, r, field)
    D = lam(lam(L, U, half, True), A, half)
    # row[k] has k previous first-branch choices. Subtrees with the same
    # number have exactly identical constitutive functions.
    row = [U if 2*k > n else L for k in range(n+1)]
    for j in range(1, n+1):
        K = Jet(q**j)
        p, s = Jet(2)*K/T, K/R
        row = [lam(lam(row[k+1], D, p, True),
                   lam(row[k], A, s, True), half) for k in range(n-j+1)]
    return row[0][2]


if __name__ == "__main__":
    for n, q, gap_den in ((17, 10, 1), (65, 10, 2), (99, 10, 3)):
        h = solve(n, q)
        slope = I(1)+h.d*I(gap_den).inv()
        print(f"n={n}, q={q}, T=q^(n+1), b=1, alpha=1, beta=1+1/{gap_den}")
        print(f"h(1) in {h.v.box()}, h'(1) in {h.d.box()}, H'(1) in {slope.box()}")
        assert 0 < h.v.l <= h.v.r < 1 and slope.r < 0
