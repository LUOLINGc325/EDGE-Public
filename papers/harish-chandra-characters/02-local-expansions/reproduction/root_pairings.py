from itertools import permutations
from math import prod
def detK(A):
    n=len(A)
    return sum((-1)**sum(a>b for i,a in enumerate(s) for b in s[i+1:])
               *prod(A[i][s[i]] for i in range(n))
               for s in permutations(range(n)))
def ks(n,edges):
    C=[[2*int(i==j) for j in range(n)] for i in range(n)]
    for i,j,c in edges:
        C[i][j],C[j][i]=-c,-1
    U=set(map(tuple,C))
    todo=list(U)
    while todo:
        r=todo.pop()
        for i in range(n):
            s=tuple(r[j]-r[i]*C[i][j] for j in range(n))
            if s not in U:
                U.add(s)
                todo.append(s)
    T=[[sum(r[i]*r[j] for r in U) for j in range(n)] for i in range(n)]
    H=[T[i][i]//2 for i in range(n)]
    assert all(T[i][j]==H[i]*C[i][j] for i in range(n) for j in range(n))
    m=abs(detK(T)*detK(C))*prod(H)
    assert m
    pp=[]
    for p in (2,3,5):
        if m%p==0:
            pp.append(p)
            while m%p==0:
                m//=p
    assert m==1
    return len(U),abs(detK(C)),pp
assert ks(2,[(0,1,3)])==(12,1,[2,3])
assert ks(4,[(0,1,1),(1,2,2),(2,3,1)])==(48,1,[2,3])
for n,total,index in [(6,72,3),(7,126,2),(8,240,1)]:
    assert ks(n,[(i,i+1,1) for i in range(n-2)]+[(2,n-1,1)])==(
        total,index,[2,3] if n<8 else [2,3,5])
print("Killing pairings checked in the five exceptional types")
