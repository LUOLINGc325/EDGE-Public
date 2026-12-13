"""Direct, exact regression checks for the scope note on (5.8). No packages required."""
from itertools import product
if not __debug__:
    raise RuntimeError('Python assertions must be enabled')


def check(p, degree):
    # Elements in degree two are a + i b coded as a+p*b, with i squared equal to -1.
    assert degree == 1 or (degree == 2 and p % 4 == 3)
    q = p ** degree
    field = range(q)
    units = range(1, q)
    tr = [(degree * x) % p for x in field]
    def mul(x, y):
        b, a = divmod(x, p)
        d, c = divmod(y, p)
        return (a*c-b*d) % p + p*((a*d+b*c) % p)
    times = [[mul(x, y) for y in field] for x in field]
    inverse = [0] + [times[x].index(1) for x in units]
    # Constant coefficient representation modulo 1+X+...+X^(p-1).
    def is_scalar(poly, value):
        return poly == [value + poly[-1]] + [poly[-1]] * (p - 1)
    def add_product(poly, a, b, sign):
        for i, j in product(range(p), repeat=2):
            poly[(i + sign*j) % p] += a[i] * b[j]
    # K[z] represents q times K_q(z).
    K = [[0] * p for _ in field]
    pairs = [(tr[x] + tr[y], inverse[times[x][y]]) for x, y in product(units, repeat=2)]
    for z in field:
        for base, u in pairs:
            K[z][(base + tr[times[z][u]]) % p] += 1
    assert is_scalar(K[0], 1)
    for c in field:
        # q times T(0,c).
        poly = [0] * p
        for h in units:
            for j, v in enumerate(K[0]):
                poly[(j+tr[times[h][c]]) % p] += v
        assert is_scalar(poly, q-1 if c == 0 else -1)
    for a, b in product(field, repeat=2):
        if a and b:
            continue
        # q^2 times C(a,b,0).
        poly = [0] * p
        for h in units:
            add_product(poly, K[times[h][a]], K[times[h][b]], -1)
        assert is_scalar(poly, q-1 if a == b == 0 else -1)
    print('q', q, 'T(0,c)', q, 'zero-parameter C(a,b,0)', 2*q-1, 'OK')


for prime in (2, 3, 5, 7, 11, 13, 17, 19):
    check(prime, 1)
for prime in (3, 7, 11):
    check(prime, 2)
