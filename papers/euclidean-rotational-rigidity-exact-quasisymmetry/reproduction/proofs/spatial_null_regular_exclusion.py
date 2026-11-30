"""Exclude two independent shape ratios at the regular off-family null endpoint."""

from functools import reduce
from math import prod

import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx, nmod_mpoly_ctx

from spatial_contact_certificate import physical_strain_rows
from spatial_null_endpoint_sections import hilbert_data
from spatial_null_first_correction import resolved_endpoint_system

NAMES = ("x", "U", "L", "a", "b", "F", "G")
AMBIENT = fmpq_mpoly_ctx.get(NAMES)
PARAM = fmpq_mpoly_ctx.get(("s", "t"))


def endpoint_chart():
    original, residual = resolved_endpoint_system(physical_strain_rows(), {"m": 1}, leading_only=True)
    coords = sp.symbols(" ".join(NAMES))
    x, U, L, a, b, F, G = coords
    W = U-x
    H = L*U
    K = H+a*(4*L+W-x)-b*F
    theta = b+a+2*(L+x)
    y = b*G+(6*L**2+11*L*x+2*W*L-3*W*x-(4*L+x)*a-4*a**2-K)/2
    images = (-sp.I*x, sp.I/x, W, L, a, -sp.I*theta, -sp.I*y, K/H, 0, 0, 0, 0, 0, sp.I)

    def pull(poly):
        terms = (sp.Rational(int(c.p), int(c.q))*prod(v**int(n) for v,n in zip(images,e) if n)
                 for e,c in poly.to_dict().items())
        return sp.cancel(sum(terms))

    def along(expr, rates):
        return sp.cancel(sum(expr.diff(var)*rate for var,rate in zip(coords,rates)))

    dx = sp.I*pull(original[0])
    assert sp.cancel(pull(original[1])+sp.I*dx/x**2) == 0
    dU = dx+pull(original[2])
    dL, da = (pull(original[j]) for j in (3,4))
    db = sp.I*pull(original[5])-da-2*(dL+dx)
    rates = [dx, dU, dL, da, sp.cancel(db)]
    # K/H is the physical forcing. Its derivative fixes F' on b != 0.
    rates.append(sp.cancel((along(K,rates)-K*along(H,rates)/H-H*pull(original[7]))/b))
    rates.append(sp.cancel((sp.I*pull(original[6])-along(y,rates))/b))
    cubic = sp.cancel(pull(residual)/b)

    def homogeneous(expr, degree):
        terms = sp.Poly(expr, *coords, domain=sp.QQ).terms()
        assert all(sum(e) == degree for e,c in terms)
        return AMBIENT.from_dict({e:fmpq(int(c.p),int(c.q)) for e,c in terms})

    return [homogeneous(f,2) for f in rates], homogeneous(cubic,3)


def degree_bound(field, residual):
    prime = 1009
    modular = nmod_mpoly_ctx.get(NAMES, prime)
    section = nmod_mpoly_ctx.get(tuple("cdefg"), prime)

    def mod(poly):
        return modular.from_dict({e:int(c.p)*pow(int(c.q),-1,prime) % prime
                                  for e,c in poly.to_dict().items()})

    linear = ((792,120,72,975,329), (126,312,431,817,1008))
    coords = section.gens()
    images = [sum(c*g for c,g in zip(coeffs,coords)) for coeffs in linear]+list(coords)
    rows = [mod(residual)]
    rates = list(map(mod,field))
    for _ in range(8):
        rows.append(sum((r*rows[-1].derivative(i) for i,r in enumerate(rates)), modular.constant(0)))
    dimension, numerator = hilbert_data(tuple("cdefg"), [f.compose(*images) for f in rows])
    assert dimension == 1
    assert numerator == (1,4,10,19,30,41,49,51,44,26,-4,-45,-94,-97,0)
    return sum(numerator)


def check_quadric(field, residual):
    ring = fmpq_mpoly_ctx.get(("x","a","F","G"))
    x, a, F, G = ring.gens()
    zero = ring.constant(0)
    images = (x,zero,-x/4,a,zero,F,G)
    rates = [f.compose(*images) for f in field]
    assert not any((rates[1],rates[4],rates[2]+rates[0]/4))
    quadric = 87*x*x-116*x*a-72*x*F-24*x*G+32*a*G
    derivative = sum((quadric.derivative(i)*rates[j] for i,j in enumerate((0,3,5,6))), zero)
    assert residual.compose(*images) == (3*x+8*a)*quadric/64
    assert derivative == (-7*x/8-6*a-G)*quadric


def normal_jets(field, residual, plane, order):
    """Work in x=1, retaining the full function field of each projective plane."""
    ring = fmpq_mpoly_ctx.get(("s","t","n0","n1","n2","n3"))
    s, t, *normals = ring.gens()
    zero, one = ring.constant(0), ring.constant(1)
    charts = (
        ((2,5), (one,zero,s,zero,zero,t,3-5*s/2-3*t)),
        ((2,3), (one,zero,s,t,zero,1-4*t/3,-5*s/2)),
        ((2,3), (one,zero,s,t,-2*t,one,-5*s/2-2*t)),
        ((1,2), (one,s,t,zero,zero,one,-(3*s+5*t)/2)),
        ((5,6), (one,zero,-one/2,zero,zero,s,t)),
        ((5,6), (one,zero,-one,zero,zero,s,t)),
    )
    free, center = charts[plane]
    transverse = [j for j in range(1,7) if j not in free]
    images = list(center)
    for j,n in zip(transverse,normals):
        images[j] += n

    def truncate(poly, degree):
        return ring.from_dict({e:c for e,c in poly.to_dict().items() if sum(e[2:]) <= degree})

    rates = [f.compose(*images) for f in field]
    projected = [r-v*rates[0] for r,v in zip(rates,images)]
    ds, dt = (projected[j] for j in free)
    normal_rates = [projected[j]-ds*center[j].derivative(0)-dt*center[j].derivative(1)
                    for j in transverse]
    assert all(not truncate(r,0) for r in normal_rates)
    rates = (ds,dt,*normal_rates)
    rows = [truncate(residual.compose(*images),order)]
    assert not truncate(rows[0],0)
    for _ in range(8):
        rows.append(truncate(sum((r*rows[-1].derivative(i) for i,r in enumerate(rates)),zero),order))
    result = []
    for row in rows:
        terms = {}
        for e,c in row.to_dict().items():
            terms.setdefault(tuple(map(int,e[2:])),{})[tuple(e[:2])] = c
        result.append({e:PARAM.from_dict(coeffs) for e,coeffs in terms.items()})
    return result


def polynomial_rank(rows):
    """Row rank over the coefficient fraction field, removing polynomial row contents."""
    def primitive(row):
        nonzero = [p for p in row if p]
        if not nonzero:
            return row
        common = reduce(lambda a,b: a.gcd(b), nonzero)
        return [p//common for p in row]

    pivots = {}
    for row in rows:
        row = primitive(row)
        for j in range(len(row)):
            if not row[j]:
                continue
            if j not in pivots:
                pivots[j] = row
                break
            pivot = pivots[j]
            row = primitive([pivot[j]*p-row[j]*q for p,q in zip(row,pivot)])
    return len(pivots)


def truncated_products(images, needed, order, coefficients=PARAM):
    """Substitute four zero-constant jets into monomials modulo (u,v)^(order+1)."""
    zero, one = coefficients.constant(0), coefficients.constant(1)
    cache = {(0,0,0,0): {(0,0):one}}

    def expand(exponents):
        if exponents not in cache:
            j = next(i for i,power in enumerate(exponents) if power)
            prev = list(exponents)
            prev[j] -= 1
            terms = {}
            for (i,k),a in expand(tuple(prev)).items():
                for (l,m),b in images[j].items():
                    if i+k+l+m <= order:
                        e = (i+l,k+m)
                        terms[e] = terms.get(e,zero)+a*b
            cache[exponents] = {e:c for e,c in terms.items() if c}
        return cache[exponents]

    return {e:expand(e) for e in needed}


def substitute(row, products, coefficients=PARAM):
    terms = {}
    zero = coefficients.constant(0)
    for e,c in row.items():
        for monomial,value in products[e].items():
            terms[monomial] = terms.get(monomial,zero)+c*value
    return {e:v for e,v in terms.items() if v}


def normal_length(field, residual, plane, order, pivots=()):
    rows = normal_jets(field,residual,plane,order)
    return truncated_local_length(rows, order, pivots, PARAM)


def truncated_local_length(rows, order, pivots, coefficients, verify_stability=False):
    """Length of the four-variable transverse quotient modulo terms above the given order."""
    zero = coefficients.constant(0)
    units = [tuple(int(i == j) for j in range(4)) for i in range(4)]
    if order == 0:
        return 1
    if order == 1:
        return 5-polynomial_rank([[r.get(e,zero) for e in units] for r in rows])

    # Solve the first two residuals for two of the four normal coordinates.
    p, q = pivots
    a, b, c, d = (r.get(units[j],zero) for r in rows[:2] for j in pivots)
    det = a*d-b*c
    assert det
    free_u, free_v = (j for j in range(4) if j not in pivots)
    images = [{} for _ in range(4)]
    one = coefficients.constant(1)
    images[free_u][(1,0)] = one
    images[free_v][(0,1)] = one
    # Subtract suitable multiples of the pivot rows from the other equations.
    # Their pivot directions then have no linear terms, so only the implicit
    # coordinates through order-1 are needed, even for an order-th quotient.
    transverse_rows = []
    for row in rows[2:]:
        u, v = (row.get(units[k],zero) for k in pivots)
        first, second = u*d-v*c, v*a-u*b
        common = det.gcd(first).gcd(second)
        multiplier, first, second = det//common, first//common, second//common
        reduced = {}
        for e in row.keys() | rows[0].keys() | rows[1].keys():
            value = multiplier*row.get(e,zero)-first*rows[0].get(e,zero)-second*rows[1].get(e,zero)
            if value:
                reduced[e] = value
        assert units[p] not in reduced and units[q] not in reduced
        if reduced:
            content = reduce(lambda g,v: g.gcd(v),reduced.values())
            reduced = {e:v//content for e,v in reduced.items()}
        transverse_rows.append(reduced)

    for n in range(1,order):
        products = truncated_products(images,rows[0].keys() | rows[1].keys(),n,coefficients)
        first, second = (substitute(r,products,coefficients) for r in rows[:2])
        corrections = []
        common = det
        for i in range(n+1):
            monomial = (i,n-i)
            A, B = first.get(monomial,zero), second.get(monomial,zero)
            for pivot, value in ((p,b*B-d*A),(q,c*A-a*B)):
                if value:
                    corrections.append((pivot,monomial,value))
                    common = common.gcd(value)
        # Rescale both free coordinates by a coefficient-field unit. Only uncancelled
        # determinant factors need to enter the higher-degree jets.
        denominator = det//common
        scale = one
        for factor, power in denominator.factor()[1]:
            scale *= factor**((power+n-1)//n)
        if not scale.is_constant():
            for series in images:
                for monomial in series:
                    series[monomial] *= scale**sum(monomial)
        multiplier, remainder = divmod(scale**n,denominator)
        assert not remainder
        for pivot,monomial,value in corrections:
            images[pivot][monomial] = (value//common)*multiplier

    products = truncated_products(images,set().union(*(r.keys() for r in transverse_rows)),order,coefficients)
    mons = [(j,i-j) for i in range(order+1) for j in range(i+1)]
    multiples = []
    count_before_last = 0
    for equation in transverse_rows:
        count_before_last = len(multiples)
        row = substitute(equation,products,coefficients)
        if row:
            least = min(map(sum,row))
            for u,v in mons:
                if u+v+least <= order:
                    multiples.append([row.get((i-u,j-v),zero) for i,j in mons])
    rank = polynomial_rank(multiples)
    if verify_stability:
        assert polynomial_rank(multiples[:count_before_last]) == rank
    return len(mons)-rank


if __name__ == "__main__":
    field, residual = endpoint_chart()
    degree = degree_bound(field,residual)
    check_quadric(field,residual)
    normal_data = ((4,(2,3)), (3,(2,3)), (4,(0,1)), (0,()), (1,()), (1,()))
    lengths = [normal_length(field,residual,j,order,pivots) for j,(order,pivots) in enumerate(normal_data)]
    assert lengths == [11,6,11,1,2,2]
    assert sum(lengths)+2 == degree == 35
    print("The six boundary planes and the quadric account for all 35 degrees of the endpoint surfaces.")
