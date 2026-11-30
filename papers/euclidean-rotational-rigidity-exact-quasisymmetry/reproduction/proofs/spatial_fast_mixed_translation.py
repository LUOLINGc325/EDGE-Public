"""Exact full-profile obstructions for both nondegenerate fast translations, including beta=1."""
from functools import lru_cache
from math import factorial
from flint import fmpq, fmpq_mpoly_ctx
from spatial_fast_full_jets import wide_system
K = fmpq_mpoly_ctx.get(('u', 'v', 'L', 'U', 'iU', 'iL', 's', 'A', 'm', 'k1', 'h12', 'H03', 'h04', 'h30', 'h13', 'k2', 'P2', 'sigma'))
u, v, L, U, iU, iL, s, *profile = K.gens()
zero, one = (K.constant(0), K.constant(1))

def red(q):
    out = {}
    for ex, c in q.to_dict().items():
        a = list(ex)
        for l, r in ((3, 4), (2, 5)):
            j = min(a[l], a[r])
            a[l] -= j
            a[r] -= j
        key = tuple(a)
        out[key] = out.get(key, 0) + c
    return K.from_dict(out)

def generic_tangents(rows, order=2, center=4, start=2):
    """Solve R0 for d and extract the H coefficients at B=-1+eu, P=center/U+ev."""
    W = U - 1
    d = [zero] * (order + 1)

    def mult(a, b):
        return [red(sum((a[j] * b[n - j] for j in range(n + 1)), zero)) for n in range(order + 1)]

    @lru_cache(None)
    def binom(i, j):
        z = one
        for n in range(j):
            z *= i - n
        return z / factorial(j)

    def pow_p(k):
        return (center * iU) ** k if k >= 0 else (U / center) ** (-k)

    @lru_cache(None)
    def bp(b, p):
        bser = [binom(b, j) * (-1) ** ((b - j) % 2) * u ** j for j in range(order + 1)]
        pser = [red(binom(p, j) * pow_p(p - j) * v ** j) for j in range(order + 1)]
        return mult(bser, pser)

    @lru_cache(None)
    def const(w, l, ss, params):
        z = (L ** l if l >= 0 else iL ** (-l)) * W ** w * s ** ss
        for j, n in enumerate(params):
            if n:
                z *= profile[j] ** n
        return red(z)

    def coef(row, n):
        dp = [[one] + [zero] * order]
        for i in range(1, n + 1):
            dp.append(mult(dp[-1], d))
        out = zero
        for a, c in row.to_dict().items():
            m = n - a[9]
            if m < a[5]:
                continue
            assert not any((a[k] for k in (10, 11, 12)))
            b = bp(a[4], a[6] - a[7])
            dd = dp[a[5]]
            head = sum((dd[i] * b[m - i] for i in range(a[5], m + 1)), zero)
            out += c * const(a[0], a[1] - a[2], a[8], tuple(a[13:])) * head
        return red(out)
    for n in range(1, order + 1):
        d[n] = coef(rows[0], n) / 4
        assert not coef(rows[0], n)
    for row in rows[1:]:
        assert not coef(row, 0) and (start == 1 or not coef(row, 1))
    return [[coef(row, n) for row in rows[1:]] for n in range(start, order + 1)]

def coeff(f, var, k):
    return K.from_dict({tuple((0 if j == var else n for j, n in enumerate(a))): c for a, c in f.to_dict().items() if a[var] == k})

def repl(f, values):
    return red(f.compose(*(values.get(i, g) for i, g in enumerate(K.gens()))))

def divide(g, p, var):
    n = p.degrees()[var]
    lead = coeff(p, var, n)
    (key, scale), = lead.to_dict().items()
    assert all((not n or i in (2, 3, 4, 5) for i, n in enumerate(key)))
    inv = iL ** key[2] * iU ** key[3] * U ** key[4] * L ** key[5] / scale
    q = zero
    while g and g.degrees()[var] >= n:
        deg = g.degrees()[var]
        v = red(coeff(g, var, deg) * inv * K.gens()[var] ** (deg - n))
        q += v
        g = red(g - v * p)
    return (red(q), g)


def simple_translation(rows):
    """Eliminate the first correction and test the remaining three-by-three determinant."""
    first, second = generic_tangents(rows, 2, center=fmpq(-4, 15), start=1)
    a = [row.derivative(0) for row in first]
    assert a[0] == fmpq(2048, 15)*L
    u0 = red(-(first[0] - a[0]*u)*15*iL/2048)
    assert all(not repl(row, {0:u0}) for row in first)
    second = [repl(row, {0:u0}) for row in second]
    b = [row.derivative(1) for row in second]
    c = [row - column*v for row, column in zip(second, b)]
    assert all(not row.derivative(1) for row in b+c)
    determinant = red(a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0])
                      + a[2]*(b[0]*c[1]-b[1]*c[0]))
    assert determinant == fmpq(262144,1125)*L**5*U*(345*L*s+371712*L-153192*U+623984)


def double_translation(rows):
    """Remove every lower-order tangent contribution without dividing by the cubic discriminant."""
    rows = rows[:3]+[rows[3]+4*rows[2]]
    second, third, fourth = generic_tangents(rows, 4)
    q0, q1, q2 = second
    assert not q2
    a, b = coeff(q0, 1, 1), coeff(q0, 1, 0)
    c, d = coeff(q1, 1, 1), coeff(q1, 1, 0)
    assert q0 == a*v+b and q1 == c*v+d
    # These are the two tangent determinants at infinity in the (a,z,e) blow-up.
    assert red(coeff(q0, 0, 2)*coeff(c, 0, 1)-coeff(q1, 0, 2)*coeff(a, 0, 1)) == 4096*U*L**2
    assert red(coeff(a, 0, 1)*coeff(c, 0, 0)-coeff(a, 0, 0)*coeff(c, 0, 1)) == 6144*U**2*L**3
    p = red(a*d-c*b)
    assert coeff(p, 0, 3) == -4096*L**2*U
    alpha, gamma = coeff(third[2],1,1), coeff(third[2],1,0)
    assert third[2] == alpha*v+gamma
    g, remainder = divide(red(a*gamma-alpha*b), p, 0)
    assert not remainder
    obstruction = red(a*fourth[2] - (alpha-g*c)*third[0] - a*g*third[1])
    degree = obstruction.degrees()[1]
    substituted = red(sum((coeff(obstruction,1,i)*(-b)**i*a**(degree-i)
                           for i in range(degree+1)), zero))
    _, obstruction = divide(substituted, p, 0)
    # Shift u by the universal affine-in-L part and set s=C/L.
    shift = {0:u+2*L+2, 6:s*iL}
    assert repl(a, shift) == L*U*(-96*L-32*u+41*U+fmpq(11,8)*s-54)
    p = red(repl(p,shift)*iL**2)
    obstruction = repl(obstruction,shift)
    obstruction = red(obstruction*L**max(0,obstruction.degrees()[5]))
    assert obstruction.degrees()[2] == 7
    assert all(not coeff(obstruction,2,i) for i in (0,1,2))
    return p, obstruction


def longitudinal_polynomials(p, obstruction):
    """Split the fixed-profile equations in L, then in U after the constant-field test."""
    mini = fmpq_mpoly_ctx.get(('Y','S','theta','U'))
    yy, ss, theta, uu = mini.gens()
    A, m, k1, h12 = K.gens()[7:11]
    rows = [p]+[coeff(obstruction,2,j) for j in (7,6,5,4,3)]
    groups = []
    for row in rows:
        row = repl(row,{10:h12+A*k1-2*A*m})
        assert all(n<=0 or i in (0,3,6,10) for i,n in enumerate(row.degrees()))
        images = [mini.constant(0) for _ in K.gens()]
        images[0],images[3],images[6],images[10] = yy*uu,uu,ss*uu,theta
        q = row.compose(*images)
        parts = []
        for n in range(q.degrees()[3]+1):
            a = mini.from_dict({(i,j,k,0):v for (i,j,k,l),v in q.to_dict().items() if l==n})
            if a:
                parts.append((n,a))
        groups.append(parts)
    assert [[n for n,_ in row] for row in groups] == [[4],[7],[7,8],[7,8,9],[7,8,9,10],[7,8,9,10,11]]
    pc,qc = groups[0][0][1],groups[1][0][1]
    test = pc.resultant(qc,0).compose(yy,mini.constant(0),theta,uu)
    assert test == -7946665545316605535405184385024000
    return groups


def profile_exception(groups):
    """Eliminate the two absolute constants and isolate real values of the fixed transverse profile."""
    import sympy as sp
    from functools import reduce
    P,Q = groups[0][0][1],groups[1][0][1]
    R = P.context()
    _, ss, _, _ = R.gens()
    rows = [Q]+[q for group in groups[2:] for _,q in group]
    conditions = []
    for q in rows:
        candidate = P.resultant(q,2)
        while not candidate % ss:
            candidate //= ss
        conditions.append(candidate/candidate.leading_coefficient())
    common_resultants = []
    for q in conditions[1:]:
        if conditions[0].gcd(q).degrees()[0] > 0:
            continue
        result = conditions[0].resultant(q,0)
        common_resultants.append(result/result.leading_coefficient())
    common = reduce(lambda a,b:a.gcd(b),common_resultants)
    assert common.degrees() == (0,15,0,0)
    Y,S,T,H = symbols = sp.symbols('Y S T H')
    def sympy_polynomial(f):
        data = {k:sp.Rational(int(q.p),int(q.q)) for k,q in f.to_dict().items()}
        return sp.Poly.from_dict(data,symbols).as_expr()
    a,b = [sp.primitive(sympy_polynomial(z))[1] for z in (conditions[0],conditions[2])]
    s_poly = sp.Poly(sp.resultant(a,b,Y),S).primitive()[1]
    assert s_poly.degree()==15 and s_poly.is_irreducible
    assert sp.Poly(sympy_polynomial(common),S).monic() == s_poly.monic()
    linear = next(f for f in sp.subresultants(a,b,Y) if sp.degree(f,Y)==1)
    da,db = sp.diff(linear,Y),linear.subs(Y,0)
    modulus = s_poly.as_expr()
    assert sp.degree(sp.gcd(da,modulus),S)==0
    pc = sp.primitive(sympy_polynomial(P))[1]
    coefficient = pc.diff(T)
    eq = sp.Poly(pc.subs(T,0),Y)
    numerator = sum(z*(-db)**j*da**(eq.degree()-j) for (j,),z in eq.terms())
    denominator = coefficient*da**eq.degree()
    numerator,denominator = [sp.rem(q,modulus,S) for q in (numerator,denominator)]
    assert sp.degree(sp.gcd(denominator,modulus),S)==0
    exception = sp.Poly(sp.resultant(modulus,numerator+T*denominator,S),T).primitive()[1]
    assert exception.degree()==15 and exception.is_irreducible
    intervals = [((sp.Rational(261,131),sp.Integer(2)),1),
                 ((sp.Rational(56,23),sp.Rational(39,16)),1),
                 ((sp.Rational(21,8),sp.Rational(134,51)),1)]
    assert sp.polys.polytools.intervals(exception,eps=sp.Rational(1,100))==intervals
    print('The simple root and all nondegenerate fast poles of order below one are excluded.')
    print('At order one the double root requires a degree-15 profile equation with three real roots.')
    print('Real isolating intervals:',intervals)
    print('Primitive polynomial in theta:',exception.as_expr())


if __name__=='__main__':
    physical_rows = wide_system(5)
    simple_translation(physical_rows)
    cubic, fourth = double_translation(physical_rows)
    profile_exception(longitudinal_polynomials(cubic,fourth))
