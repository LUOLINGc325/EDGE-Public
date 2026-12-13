"""Rational certificate for Theorem 5. Run under Python 3, no packages."""
from fractions import Fraction as F

Q, N, R = 4096, 4000, 8000
K = F(37, 50)
first = int((1 - K) * N)


def ceil(x):
    return -(-x.numerator // x.denominator)


# key = (alphabet size, old maximum, current length, free count at old maximum)
special = {(2, 3, 5, 5): F(13, 32), (3, 2, 3, 5): F(9, 27)}
small = {}
seeds = [0] * N
states = edges = 0
for q in range(2, 16):
    for c in range(2, 12):
        if q**c >= Q:
            break
        for b in range(1, c):
            for v in range(1, q**b):
                u = F(v, q**b)
                if u <= 1-K:
                    continue
                states += 1
                key = (q, b, c, v)
                base = F(ceil(q**c * u**2), q**c)
                M = special.get(key, min(base, small.get(key, 1)))
                if M < u + K - 1:
                    raise ArithmeticError((key, M))
                i = int(u * N)
                seeds[i] = max(seeds[i], ceil(R * (u/M - 1)))
                if q**(c+b) >= Q:
                    continue
                r = max(0, u*(2*M-u)/M**2)
                for n in range(1, int((u+K-1) * q**c)+1):
                    a = F(n, q**c)
                    t = u-a
                    if t <= 1-K:  # no subsequent demand
                        continue
                    p = u**2 - 2*u*a + r*a**2
                    for L in range(c+b, 2*c):
                        if q**L >= Q:
                            break
                        edges += 1
                        z = F(ceil(p*q**L-F(1, 2)), q**L)
                        dest = (q, c, L, int(t*q**c))
                        small[dest] = min(small.get(dest, 1), z)

V = [0] * N
bounds = []
for i in reversed(range(first, N)):
    m = max([R] + [(j+1-i) * V[j] for j in range(i+1, N)])
    D = F(m*m, N*N*R*R) + F(1, 2*Q)
    w = F(i*i, N*N) - D
    V[i] = min(R, max(seeds[i], ceil(R*((i+1)/(N*w)-1)))) if w > 0 else R
    lower = 1 + w - F(i, N) + min(0, F(2*i-N, N*N))
    if lower < K:
        raise ArithmeticError((i, lower))
    bounds.append((lower, i))

print("small states, transitions, distinct targets:", states, edges, len(small))
print("bins:", len(bounds), "minimum lower bound and bin:", min(bounds))
