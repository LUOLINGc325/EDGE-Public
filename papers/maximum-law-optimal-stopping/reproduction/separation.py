"""Check both witnesses of (11) on exact small instances, offline."""
from queue_test import Q, law, solve, check_grid
from collections import defaultdict


def verify(n):
    f = {2**i: Q(1, 2**(i+1)) for i in range(n)}
    f[2**n] = Q(1, 2**n)
    t, g = law(f)
    value, m, a, _ = solve(t, g, n)
    assert value == 1 + Q(1, 2*n)
    check_grid(t, g, n, value, m, a)
    upper = []
    for j in range(n+1):
        row = list(2**i for i in range(j+1))
        choices = [(None, Q(1))]
        if j == n-1:
            choices = [(None,Q(1,2**(n-1))),(0,1-Q(1,2**(n-1)))]
        elif j == n:
            choices = [(0,Q(1,2**(n-1)))] + [(i,Q(1,2**i)) for i in range(1,n)]
        for rm, wt in choices:
            path = [x for i,x in enumerate(row) if i != rm]
            path += [0]*(n-len(path))
            assert len(path) == n
            upper.append((path, wt*f[2**j]))
    actual = defaultdict(Q)
    for path, p in upper:
        actual[max(path)] += p
    assert actual == f
    for h in [0, *f.keys(), 2**(n+1)]:
        expected = sum(p*next((x for x in path if x>=h), path[-1]) for path,p in upper)
        assert expected == 1 + Q(1,2**n)
    return value,expected

if __name__=='__main__':
    for n in range(2,65):
        ans=verify(n)
        if n in (2,3,4,8,16,32,64):
            print(n,*ans)
    print("PASS: (11), n=2..64, exact FIFO values, phase law and all threshold classes")
