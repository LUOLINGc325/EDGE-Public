"""Exact finite tests for the overflow proof at q=3. Python standard library."""
from fractions import Fraction as F
from itertools import product

cases = [(1,1,2),(1,1,3),(1,2,1),(1,2,2),(1,2,3),
         (1,2,4),(1,3,1),(1,3,2),(2,1,1),(3,1,2)]
graphs = [{(2,2)}, {(1,1),(2,2)}, {(1,2),(2,1),(2,2)},
          set(product((1,2), repeat=2))]
count = 0
smallest = F(1)
for R in graphs:
    V = R - {(2,2)}
    B0 = F(2,3) - F(len(V),9)
    for h,s,d in cases:
        keys = sorted({0,h,s,s+h,d,d+h,d+s,d+s+h})
        C = G = D = S = 0
        for xs in product(range(3), repeat=len(keys)):
            X = dict(zip(keys, xs))
            def f(i, mat):
                return int(X[i]!=0 and (X[i],X[i+h]) not in mat)
            def g(i, mat):
                return int(X[i+h]!=0 and (X[i],X[i+h]) not in mat)
            left = f(0,R)*g(s,R)
            right = f(d,R)*g(d+s,R)
            S += left
            C += (f(0,R)-left)*(g(d+s,R)-right)
            G += (f(0,V)-left)*(g(d+s,V)-right)
            D += 2*(f(0,V)*g(s,V)-left)*(g(d+s,V)-right)
        C,G,D,S = [F(x,3**len(keys)) for x in (C,G,D,S)]
        U = B0-F(1,4)-S
        if U <= C:
            continue
        k = F(4,3)
        if d == h:
            k = 2*(F(1,9)+(B0-F(1,9))*sum(i==2 for i,j in R)/3)
        for i in range(256):
            e0,e1 = [(U-C)*j/256 for j in (i,i+1)]
            pool = (B0-e1)**2-S
            assert pool > 0
            price = min(F(4,3),D/pool)
            gap = G-U+min((1-k)*e0,(1-k)*e1)
            end = min(U-e0,3*(U-C-e0))
            bound = gap - max(0,price-1)*end
            assert bound>0, (R,h,s,d,e0,e1,bound)
            count += 1
            smallest = min(smallest, bound)
print('patterns',len(graphs)*len(cases),'intervals',count,'minimum',smallest)
