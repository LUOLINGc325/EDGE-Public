"""High-parameter qga wedge, residue charts and implicit normal ranks."""

import json
from collections import defaultdict
from math import gcd, lcm
from pathlib import Path

from flint import fmpq_mpoly_ctx
import sympy as sp


MODULUS = 1009
ORDERS = (4, 7, 8, 9, 10, 11, 12)
RING = fmpq_mpoly_ctx.get(("c", "d", "q", "g", "p"))
C, D, Q, G, P = RING.gens()
GENS = (C, D, Q, G, P)
ZERO, ONE = RING.constant(0), RING.constant(1)
CONSTANT = (0,)*5
CENTRES = ((0, 0), (512, 16), (1024, 32))
NORMAL = (0, 1, 2, 4)


def read_rows(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    return [RING.from_dict({tuple(e): int(c) for e, c in row}) for row in data]


def primitive(poly, check_unit=False):
    data = poly.to_dict()
    if not data:
        return poly
    denominator = lcm(*(int(c.denominator) for c in data.values()))
    values = {m: int(c*denominator) for m, c in data.items()}
    common = gcd(*values.values())
    if check_unit:
        assert common % MODULUS and denominator % MODULUS
    greatest = max(values, key=lambda m: tuple(reversed(m)))
    if values[greatest] < 0:
        common = -common
    return RING.from_dict({m: c // common for m, c in values.items()})


def part(poly, coordinate, order):
    return RING.from_dict({m[:coordinate]+(0,)+m[coordinate+1:]: c
                           for m,c in poly.to_dict().items() if m[coordinate] == order})


def restrict(poly, criterion):
    return RING.from_dict({m: c for m, c in poly.to_dict().items() if criterion(m)})


def degrees(poly, coordinate):
    return max((m[coordinate] for m in poly.to_dict()), default=-1)


def scalar(poly):
    data = poly.to_dict()
    assert set(data) == {CONSTANT}
    return data[CONSTANT]


def reduced(poly, axis):
    assert degrees(axis, 0) == 2
    scalar(part(axis, 0, 2))
    return divmod(poly, axis)[1]


def weight(monomial, weights):
    return sum(m*w for m, w in zip(monomial, weights))


def large_bound(rows):
    a, b, f = rows[1:4]
    qa = part(a, 4, 2)
    a_pivot = scalar(part(qa, 2, 1))

    def reduce_p(poly, axis, lead, coordinate, pivot, first=0):
        for j in range(degrees(poly, 4), first-1, -1):
            residual = part(poly, 4, j)
            quo = ZERO
            degree = degrees(lead, coordinate)
            for n in range(degrees(residual, coordinate), degree-1, -1):
                term = GENS[coordinate]**(n-degree)*part(residual, coordinate, n)/pivot
                quo += term
                residual -= term*lead
            poly -= quo*axis*P**(j-2)
        return poly

    b = reduce_p(b, a, qa, 2, a_pivot, 2)
    qb = part(b, 4, 2)
    b_pivot = scalar(part(qb, 0, 1))
    f = reduce_p(f, a, qa, 2, a_pivot, 2)
    for j in range(degrees(f, 4), 1, -1):
        residual = part(f, 4, j)
        quo = ZERO
        for n in range(degrees(residual, 0), 0, -1):
            term = C**(n-1)*part(residual, 0, n)/b_pivot
            quo += term
            residual -= term*qb
        f = reduce_p(f-quo*b*P**(j-2), a, qa, 2, a_pivot, 2)
    f = primitive(f)
    roof = [max(weight(m, (2, 1, 2, 1)) for m in part(f, 4, j).to_dict()) for j in range(4)]
    assert roof == [9, 6, 3, 0] and int(scalar(part(f, 4, 3))) % MODULUS
    distinguished = (0, 0, 1, 0, 2)
    terms = a.to_dict()
    assert int(terms[distinguished]) % MODULUS
    assert all(m == distinguished or weight(m, (2, 1, 2, 1, 3)) <= 7 for m in terms)
    return roof


def mod(coefficient):
    denominator = int(coefficient.denominator) % MODULUS
    assert denominator
    return int(coefficient.numerator)*pow(denominator, -1, MODULUS) % MODULUS


def modular_gcd(polys, variable):
    x = sp.symbols("x")
    g = sp.Poly(0, x, modulus=MODULUS)
    for poly in polys:
        data = {}
        for monomial, c in poly.to_dict().items():
            order = monomial[variable]
            assert sum(monomial) == order
            data[(order,)] = mod(c)
        g = g.gcd(sp.Poly.from_dict(data, x, modulus=MODULUS))
    return g.monic()


def endpoint(rows):
    weights = (2, 1, 1, 1, 3)
    initial_rows = []
    for p in rows:
        top = max(weight(m, weights) for m in p.to_dict())
        initial_rows.append(primitive(restrict(p, lambda m: weight(m, weights) == top).compose(C,D,Q,G,ONE), True))
    q_pivot = scalar(part(initial_rows[1], 2, 1))
    assert mod(q_pivot)
    q_value = -part(initial_rows[1], 2, 0)/q_pivot
    f, _, *other = [primitive(r.compose(C,D,q_value,G,P), True) for r in initial_rows]
    choices = []
    for p in other:
        first = primitive(reduced(p, f), True)
        for row in (first, primitive(reduced(C*first, f), True)):
            data = {(m[0], m[1], m[3]): mod(c) for m, c in row.to_dict().items() if mod(c)}
            choices.append((data, max(weight((m[0], m[1], m[3]), (2, 1, 1)) for m in row.to_dict())))
    basis = {}

    def insert(data):
        while data:
            lead = max(data, key=lambda m: (weight(m, (2, 1, 1)), m[2], m[1], m[0]))
            coefficient = data[lead]
            if lead not in basis:
                inverse = pow(coefficient, -1, MODULUS)
                basis[lead] = {m: c*inverse % MODULUS for m,c in data.items()}
                return False
            for m, c in basis[lead].items():
                value = (data.get(m, 0)-coefficient*c) % MODULUS
                if value:
                    data[m] = value
                else:
                    data.pop(m, None)
        return True

    for degree in range(19):
        for row, start in choices:
            for i in range(degree-start+1):
                extra = degree-start-i
                insert({(c,d+extra,g+i): n for (c,d,g), n in row.items()})
    assert len(basis) == 304 and insert({(0,0,0): 1})
    return len(basis)


def wedge(rows, open_band):
    answer = []
    for row, n in zip(rows, ORDERS):
        group = defaultdict(int)
        for (c,d,q,g,p), coefficient in row.to_dict().items():
            a = n-2*c-d-q-g-3*p
            b = 2*n-4*c-2*d-4*q-2*g-5*p
            assert min(a,b) >= 0
            if open_band:
                if a or b:
                    continue
                assert p == 2*q
                group[c,d,q,g,0] += coefficient
            else:
                group[c,d,q,a,b] += coefficient
            if weight((c,d,q,g,p), (4,2,4,2,5)) == 2*n and q == 0:
                assert p == 0
        answer.append(primitive(RING.from_dict(dict(group)), open_band))
    return answer


def open_centres(rows):
    first = wedge(rows, True)
    q_value = -part(first[1], 2, 0)/scalar(part(first[1], 2, 1))
    projected = [first[i].compose(C,D,q_value,G,P) for i in (0,2,3)]
    f, u0, w0 = [p.compose(C,D,Q,ONE,P) for p in projected]
    u, w = [reduced(p, f) for p in (u0, w0)]

    def norm(r):
        a, b = part(r, 0, 1), part(r, 0, 0)
        return part(f,0,2)*b*b-part(f,0,1)*a*b+part(f,0,0)*a*a

    cross = part(u,0,1)*part(w,0,0)-part(w,0,1)*part(u,0,0)
    expected = D*D*(1+16*D)**3*(1+32*D)
    assert modular_gcd([norm(u), norm(w), cross], 1) == modular_gcd([expected], 1)
    assert modular_gcd([p.compose(C,ONE,Q,ZERO,P) for p in projected], 0).degree() == 0
    assert modular_gcd([projected[0].compose(C,ZERO,Q,ZERO,P)], 0) == modular_gcd([C*C], 0)
    for c, d in CENTRES:
        c = -ONE/c if c else ZERO
        d = -ONE/d if d else ZERO
        assert modular_gcd([p.compose(C,d,Q,ONE,P) for p in (f,u0,w0)], 0) == modular_gcd([C-c], 0)
        assert not q_value.compose(c,d,Q,ONE,P)


def recenter(w, c, d):
    c = C-ONE/c if c else C
    d = D-ONE/d if d else D
    return [primitive(p.compose(c,d,Q,G,P)) for p in w]


def normal_degree(m):
    return sum(m[i] for i in NORMAL)


def linear(poly, coordinate):
    return part(restrict(poly, lambda m: normal_degree(m) == 1), coordinate, 1)


def pick_rows(table):
    basis = {}
    indices = []
    columns = []
    for i, row in enumerate(table):
        row = [value % MODULUS for value in row]
        for j, pivot in enumerate(row):
            if not pivot:
                continue
            if j not in basis:
                inverse = pow(pivot, -1, MODULUS)
                basis[j] = [x*inverse % MODULUS for x in row]
                indices.append(i)
                columns.append(j)
                break
            row[j:] = [(a-pivot*b) % MODULUS for a,b in zip(row[j:],basis[j][j:])]
    return indices, columns


def det(table):
    if not table:
        return 1
    table = [[v % MODULUS for v in row] for row in table]
    value = 1
    for i in range(len(table)):
        at = next((j for j in range(i,len(table)) if table[j][i]), None)
        if at is None:
            return 0
        if at != i:
            table[i],table[at] = table[at],table[i]
            value = -value
        pivot = table[i][i]
        value = value*pivot % MODULUS
        inverse = pow(pivot,-1,MODULUS)
        for row in table[i+1:]:
            multiplier = row[i]*inverse % MODULUS
            row[i:] = [(a-multiplier*b) % MODULUS for a,b in zip(row[i:],table[i][i:])]
    return value


def evaluate_at(poly, rho):
    return sum(mod(c)*pow(rho,m[3],MODULUS) for m,c in poly.to_dict().items()) % MODULUS


def simple_centres(w):
    checked = {}
    for i, (c,d) in enumerate(CENTRES):
        rows = recenter(w,c,d)
        assert all(not restrict(p,lambda m: normal_degree(m) == 0) for p in rows)
        if i == 1:
            continue
        if i == 2:
            polynomials = [[linear(p,j) for j in NORMAL] for p in rows]
        else:
            special = [p.compose(3*D/32,D,ZERO,G,ZERO) for p in rows]
            assert all(not restrict(p, lambda m: m[1]+m[4] <= 1) for p in special)
            polynomials = [[linear(p,0),linear(p,2),linear(p,4),part(s,1,2)]
                           for p,s in zip(rows,special)]
        varying = 1 if i == 0 else 2
        assert all(degrees(p,3) <= (1 if j == varying else 0) for row in polynomials for j,p in enumerate(row))
        table = lambda rho: [[evaluate_at(p,rho) for p in row] for row in polynomials]
        # Traverse pivot columns first and preserve the corresponding original rows.
        a = [row[:] + [j] for j,row in enumerate(table(0))]
        rank = 0
        for j in range(4):
            pivot = next((l for l in range(rank,len(a)) if a[l][j]), None)
            if pivot is None:
                continue
            a[rank],a[pivot] = a[pivot],a[rank]
            base = a[rank]
            inverse = pow(base[j],-1,MODULUS)
            base[j:4] = [v*inverse%MODULUS for v in base[j:4]]
            for l, other in enumerate(a):
                if l != rank:
                    other[j:4] = [(x-other[j]*y)%MODULUS for x,y in zip(other[j:4],base[j:4])]
            rank += 1
        assert rank == 4
        ids = [entry[-1] for entry in a[:4]]
        values = [det([table(rho)[j] for j in ids]) for rho in (0,1)]
        assert values == ([112,112] if i == 0 else [924,119])
        if values[0] != values[1]:
            zero = -values[0]*pow((values[1]-values[0])%MODULUS,-1,MODULUS) % MODULUS
            assert zero == 589 and len(pick_rows(table(zero))[0]) == 4
        checked[i] = values
    return checked


def implicit_residual(w, limit):
    rows = recenter(w, *CENTRES[1])
    f0 = rows[0]/scalar(linear(rows[0],0))
    f1 = rows[1]-linear(rows[1],0)*f0
    f1 /= scalar(part(linear(f1,2),3,0))
    assert linear(f0,0) == ONE and not linear(f1,0) and linear(f1,2) == ONE
    column = linear(f0,2)
    inputs = [f0-linear(f0,0)*C-column*Q, f1-Q, *rows[2:]]
    inputs = [restrict(p, lambda m: normal_degree(m) <= limit) for p in inputs]
    def truncated_compose(p, c, q, order):
        truncate = lambda f: restrict(f, lambda m: m[1]+m[4] <= order)
        terms = {}
        for m, value in p.to_dict().items():
            exponents = (m[0],m[2])
            terms.setdefault(exponents,{})[(0,m[1],0,m[3],m[4])] = value
        from functools import cache
        @cache
        def monomial(a, b):
            if a:
                return truncate(c*monomial(a-1,b))
            if b:
                return truncate(q*monomial(a,b-1))
            return ONE
        return sum((truncate(RING.from_dict(powers)*monomial(*indices))
                    for indices,powers in terms.items()),ZERO)

    c = q = ZERO
    for n in range(1,limit+1):
        a,b = [restrict(truncated_compose(p,c,q,n), lambda m: m[1]+m[4] == n) for p in inputs[:2]]
        c += column*b-a
        q -= b
    return [truncated_compose(p,c,q,limit) for p in inputs[2:]]


def product_rows(residuals, rho, degree, modular):
    columns = {(c,d): (c+d)*(c+d+1)//2+c for c in range(degree+1) for d in range(degree+1-c)}
    result = []
    for p in residuals:
        coefficients = defaultdict(int)
        terms = p.to_dict()
        denominator = lcm(*(int(value.denominator) for value in terms.values()))
        assert denominator % MODULUS
        for m, value in terms.items():
            assert not (m[0] or m[2])
            coefficients[m[1],m[4]] += int(value*denominator)*rho**m[3]
        for i in range(degree-1):
            for j in range(degree-1-i):
                row = [0]*len(columns)
                for (u,v), value in coefficients.items():
                    if u+v+i+j <= degree:
                        row[columns[u+i,v+j]] = int(value)%MODULUS if modular else value
                result.append(row)
    return result


def rational_rank(table):
    basis = {}
    for row in table:
        for j, value in enumerate(row):
            if not value:
                continue
            if j not in basis:
                basis[j] = row
                break
            old = basis[j]
            row[j:] = [a*old[j]-value*b for a,b in zip(row[j:],old[j:])]
            content = max(1,gcd(*(int(x) for x in row[j:])))
            if content != 1:
                row[j:] = [x//content for x in row[j:]]
    return len(basis)


def last_centre(w):
    lower, upper = [implicit_residual(w,n) for n in (6,7)]
    assert lower == [restrict(p,lambda m:m[1]+m[4]<=6) for p in upper]
    assert all(degrees(p,3)<=4 for p in lower) and all(degrees(p,3)<=5 for p in upper)
    for rho in range(77):
        assert rational_rank(product_rows(lower,rho,6,False)) == 18
    # Any minor of size r has rho degree at most r times the row bound.
    # Evaluating that many plus one residues tests whether it is constant.
    results = []
    for rows, order, rank, degree in ((lower,6,18,72),(upper,7,26,130)):
        initial = product_rows(rows,0,order,True)
        # Use column-first elimination to select the fixed minor.
        ids = list(range(len(initial)))
        selected = []
        for j in range(len(initial[0])):
            r = len(selected)
            k = next((i for i in range(r,len(initial)) if initial[i][j]), None)
            if k is None:
                continue
            selected.append(j)
            initial[r],initial[k] = initial[k],initial[r]
            ids[r],ids[k] = ids[k],ids[r]
            inverse = pow(initial[r][j], -1, MODULUS)
            initial[r][j:] = [v*inverse%MODULUS for v in initial[r][j:]]
            for row in initial[r+1:]:
                f = row[j]
                row[j:] = [(x-f*y)%MODULUS for x,y in zip(row[j:],initial[r][j:])]
        assert len(selected) >= rank
        ids, selected = ids[:rank], selected[:rank]
        values = []
        for rho in range(degree+1):
            table = product_rows(rows,rho,order,True)
            values.append(det([[table[i][j] for j in selected] for i in ids]))
        assert values[0] and all(v==values[0] for v in values)
        results.append((rank,values[0]))
    assert results == [(18,549),(26,256)]
    return results


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    rows = read_rows(Path(__file__).resolve().with_name("qga_rows.json"))
    assert [len(p.to_dict()) for p in rows] == [30,136,201,288,400,542,719]
    roof = large_bound(rows)
    endpoint_basis = endpoint(rows)
    open_centres(rows)
    full_wedge = wedge(rows,False)
    print(json.dumps({"roof": roof, "endpointBasis": endpoint_basis, "centres": simple_centres(full_wedge),
                      "implicitRanks": last_centre(full_wedge)}))
