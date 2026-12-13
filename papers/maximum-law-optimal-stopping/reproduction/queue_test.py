"""Finite-horizon stopping with a prescribed maximum law.

Run: python3 reproduction/queue_test.py
Requires Python 3.10+ and SciPy with HiGHS. No input files or network.
The FIFO construction, both certificates and the brackets use Fraction.
Only the separate exhaustive-chain LP comparison uses floating point.
"""
from collections import deque
from fractions import Fraction as Q
from itertools import combinations, product
import sys

import scipy
from scipy.optimize import linprog

Z, O = Q(0), Q(1)


def law(data):
    """data maps positive prices to rational masses; missing mass is at zero."""
    assert all(x > 0 and p > 0 for x, p in data.items()) and sum(data.values()) <= 1
    t, G = [Z], [Z]
    for x in sorted(data, reverse=True):
        t.append(O / x)
        G.append(G[-1] + data[x])
    return t, G


def fifo(t, G, w):
    """A single pass. The queue contains pairs [node index, length]."""
    q = deque([[0, O]])
    m, r = [Z], [0]
    for j in range(1, len(t)):
        need = (G[j] - G[j - 1]) * w
        total = Z
        while need:
            i, size = q[0]
            slope = t[j] - t[i]
            take = min(size, need / slope)
            total += take
            need -= take * slope
            if take == size:
                q.popleft()
            else:
                q[0][1] -= take
        # At equality w G_j = t_j the queue was entirely replaced.
        r.append(q[0][0] if q else j - 1)
        q.append([j, total])
        m.append(m[-1] + total)
        assert 0 < total <= 1
        # A separate check of the integral constraint and the active cut.
        # This quadratic diagnostic is not needed by the FIFO algorithm.
        assert sum((t[i] - t[i-1]) * min(O, m[j] - m[i-1])
                   for i in range(1, j+1)) == G[j] * w
        assert r[j] == max([0] + [i for i in range(1, j) if m[j] - m[i-1] >= 1])
    return m, r


def reverse_cut(t, r):
    """Affine lower bound on m_k. Descending range additions by differences."""
    k = len(t) - 1
    c, end = [Z] * (k + 1), [Z] * (k + 1)
    d, live = Z, Z
    for j in range(k, 0, -1):
        live -= end[j]
        a = O if j == k else live * (t[j+1] - t[j])
        c[j] = a / (t[j] - t[r[j]])
        d += c[j] * t[r[j]]
        live += c[j]
        if r[j]:
            end[r[j]-1] += c[j]
    return c, d


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), Z)


def solve(t, G, n):
    """Exact rational cuts from the revenue bound down to the optimum w."""
    k = len(t) - 1
    w = min(t[j] / G[j] for j in range(1, k+1))
    last, count = None, 0
    while True:
        m, r = fifo(t, G, w)
        c, d = reverse_cut(t, r)
        assert dot(c, G) * w - d == m[-1]
        if last:
            assert all(i <= j for i, j in zip(r, last))
        if not count and m[-1] <= n:
            a = [Z] * (k+1)
            j = next(j for j in range(1, k+1) if w * G[j] == t[j])
            a[j] = O / t[j]
            break
        if m[-1] == n:
            a = [x / (n+d) for x in c]
            break
        assert m[-1] > n and r != last
        last = r
        w = (n+d) / dot(c, G)
        count += 1
        assert count <= 1 + k*(k-1)//2
    assert dot(a, G) == 1/w and min(a) >= 0
    return 1/w, m, a, count


def floors(t, indices):
    return [max([Z] + [t[i] for i in indices if i <= j]) for j in range(len(t))]


def check_grid(t, G, n, v, m, a):
    """Integrate over the uniform phase exactly. Check the adversary's tail law."""
    points = sorted({Z, O} | {v % 1 for v in m})
    avg = [Z] * len(t)
    for l, h in zip(points, points[1:]):
        u = (l+h)/2
        indices = [j for j in range(1, len(t)) if int(m[j]-u+1) > int(m[j-1]-u+1)]
        assert len(indices) <= n
        b = floors(t, indices)
        assert dot(a, b) <= 1
        avg = [x + (h-l)*y for x, y in zip(avg, b)]
    assert [v*x for x in avg] == G


def check_lp(t, G, n, v, a):
    """Independent LPs on all nonempty increasing subsets of size at most n."""
    k = len(t)-1
    rows = [floors(t, I) for s in range(1, min(n,k)+1)
            for I in combinations(range(1, k+1), s)]
    assert max(dot(a,b) for b in rows) == 1
    M = [[float(x) for x in b[1:]] for b in rows]
    f = [float(x) for x in G[1:]]
    ones = [1.0] * len(M)
    # a >= 0, M a <= 1  /  lambda >= 0, M^T lambda = G.
    p = linprog([-x for x in f], A_ub=M, b_ub=ones, method='highs')
    d = linprog(ones, A_eq=list(zip(*M)), b_eq=f, method='highs')
    assert p.success and d.success
    err = max(abs(-p.fun-float(v)), abs(d.fun-float(v)), abs(p.fun+d.fun))
    assert err < 1e-8
    return len(rows), err


def run(data, n, lp=False):
    t, G = law(data)
    v, m, a, count = solve(t, G, n)
    check_grid(t, G, n, v, m, a)
    return (v, count, check_lp(t,G,n,v,a)) if lp else v


if __name__ == '__main__':
    print('Python', sys.version.split()[0], 'SciPy', scipy.__version__)
    cases = rows = steps = 0
    worst = 0.0
    for k in range(1,7):
        for w in product((1,3), repeat=k):
            # Unequal reciprocal gaps. First weight equal to 1 leaves positive zero mass.
            data = {Q(j*j+2,3):Q(w[j-1],sum(w)+(w[0] == 1)) for j in range(1,k+1)}
            for n in sorted({1,2,3,k,k+2}):
                v, count, (num, err) = run(data,n,True)
                cases += 1
                rows += num
                steps = max(steps, count)
                worst = max(worst, err)
    print('LP cases', cases, 'chains', rows, 'max cut steps', steps, 'max float gap < 1e-8', worst < 1e-8)
    data = {1:Q(1,2),2:Q(1,4),4:Q(1,4)}
    t, G = law(data)
    v, m, a, _ = solve(t,G,2)
    check_grid(t,G,2,v,m,a)
    check_lp(t,G,2,v,a)
    print('prices 4,2,1; masses 1/4,1/4,1/2; n=2; V', v,
          'cumulative', list(map(str,m[1:])), 'increments', list(map(str,a[1:])))
    # Uniform maximum rounded down and up, grid spacing 1/K.
    K = 48
    for n in (1,2,3,8):
        lo = run({Q(i,K):Q(1,K) for i in range(1,K)},n)
        hi = run({Q(i,K):Q(1,K) for i in range(1,K+1)},n)
        assert 0 <= hi-lo <= Q(1,K)
        if n == 1:
            assert lo <= Q(1,2) <= hi
        print('uniform[0,1] K=48 n',n, 'bracket (decimals rounded)',f'{float(lo):.9f}', f'{float(hi):.9f}')
    # P(M=j)=2^-j, j>=1. Move j>K to zero for the lower bound.
    # To lift an adversary, replace all-zero paths by tail one-offer paths.
    # Their contribution is at most sum_{j>K} j 2^-j = (K+2) 2^-K.
    for K in (8,16,32):
        lo = run({i:Q(1,2**i) for i in range(1,K+1)},2)
        hi = lo + Q(K+2,2**K)
        print('geometric n=2 K',K,'bracket (decimals rounded)',f'{float(lo):.9f}',f'{float(hi):.9f}')
    print('PASS')
