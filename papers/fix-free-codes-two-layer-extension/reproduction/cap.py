"""Finite cross-checks for Section 6, not a premise of its proof."""
from itertools import product, combinations
from fractions import Fraction as F

for q in (6, 8, 10, 12, 24):
    def old(i, j):
        return i < q//2 <= j or i == j == 0
    bad = sum(old(i,j) and old(j,k) for i,j,k in product(range(q), repeat=3))
    legal = sum(not (old(i,j) or old(j,k)) for i,j,k in product(range(q), repeat=3))
    assert bad == q//2+1
    assert q**3//2-q-legal == q//2-1

# Test the entire cone of old length-2 codes of mass <=1/4 for q=2,3,4.
cases = tested = 0
for q in (2,3,4):
    alphabet = range(q)
    pairs = list(product(alphabet, repeat=2))
    for size in range(q*q//4+1):
        for frozen in combinations(pairs, size):
            cases += 1
            u = 1-F(size,q*q)
            e = u-F(1,2)
            def free(i,j):
                return (i,j) not in frozen
            C = [[F(sum(free(i,h) and free(h,j) for h in alphabet),q) for j in alphabet] for i in alphabet]
            B = [[F(sum(free(i,h) and free(h,i) and free(h,j) and free(j,h) for h in alphabet),q) for j in alphabet] for i in alphabet]
            r = [sum(row)/q for row in C]
            t = [sum(col)/q for col in zip(*C)]
            s = [sum(row)/q for row in B]
            m,M = sum(s)/q, sum(r)/q
            assert m >= 4*e**2 >= e
            assert sum((x-y)**2 for x,y in zip(r,t))/(4*q) <= M*(1-u)/2 <= (M-e)**2
            for n in range(1, int((u-F(1,4))*q**3)+1):
                a = F(n, q**3)
                if a <= m:
                    J = sum(x*x for x in s)*a*a/(q*m*m)
                else:
                    z = (a-m)/(M-m)
                    J = sum(((1-z)*x+z*y)*((1-z)*x+z*w) for x,y,w in zip(s,r,t))/q
                assert J >= 2*e*a-e*e
                tested += 1
print("verified 5 sharpness counts and", cases, "old codes with", tested, "new counts")
