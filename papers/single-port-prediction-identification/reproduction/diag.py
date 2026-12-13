"""Exact checks of Theorem 29.2, no numerical linear algebra. Python 3."""
from fractions import Fraction as F
import json

def verify(d,side):
    edges=[(0,1),(1,2),(2,3),(3,0)]
    s,t=0,2 if side==0 else 1
    for k in range(d):
        u,v=4+2*k,5+2*k
        edges.extend([(u,s),(s,v),(u,t),(t,v)])
        s,t=u,v
    n,m=s,len(edges)
    b=[[F(int(i==p)-int(i==q)) for i in range(n)] for p,q in edges]
    a=[[sum(row[i]*row[j] for row in b) for j in range(n)]+[row[i] for row in b] for i in range(n)]
    for i in range(n):
        den=a[i][i]
        assert den>0
        a[i]=[z/den for z in a[i]]
        for j in range(n):
            if i!=j:
                k=a[j][i]
                a[j]=[z-k*w for z,w in zip(a[j],a[i])]
    P=[[sum(b[i][l]*a[l][n+j] for l in range(n)) for j in range(m)] for i in range(m)]
    z=[int(i==s)-int(j==s) for i,j in edges]
    q=[x-sum(p*y for p,y in zip(r,z)) for r,x in zip(P,z)]
    assert sum(x*x for x in q)==1
    assert all(abs(q[i])==(F(1,2) if i>=m-4 else 0) for i in range(m))
    minimum=min(2*abs(P[4*k+i][4*k+j+4]) for k in range(d) for i in range(4) for j in range(4))
    assert minimum>=F(1,7)
    return 1-2*P[0][0],minimum

results=[]
for d in range(1,9):
    a,ma=verify(d,0)
    b,mb=verify(d,1)
    assert (a,b,b-a)==(F(-1,4),F(1,7),F(11,28))
    results.append(dict(depth=d,diagonals=[str(a),str(b)],gap=str(b-a),adjacent_min=str(min(ma,mb))))
print(json.dumps(results,indent=2))
