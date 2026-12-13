"""Exact finite checks for section 5. Python 3 standard library."""
from fractions import Fraction as F
from itertools import product
def balanced(m):
    weights=[F(1,2**j) for j in range(3)]
    def moment(k,p):
        return sum(t*w*j**p for j,(t,w) in enumerate(zip(k,weights)))
    mu=moment(m,1)/moment(m,0)
    return [(k,moment(k,2)/moment(k,0)!=moment(m,2)/moment(m,0))
            for k in product(*(range(a+1) for a in m)) if any(k) and k!=m and
            moment(k,1)==mu*moment(k,0)]
for m,kind in [((1,1,4),1),((2,2,2),2),((1,1,1),3)]:
    cuts=balanced(m)
    print(m,cuts)
    assert (1 if any(a for _,a in cuts) else 2 if cuts else 3)==kind
x=[F(i,7) for i in (-4,3,10)]
pi=[F(i,7) for i in (4,2,1)]
v=sum(p*a*a for p,a in zip(pi,x))
s,d=F(3,4),F(13,20)
q={(i,j):pi[j]*(s-d*x[i]*x[j]/v) for i in range(3) for j in range(3) if i!=j}
assert [q[i,j] for i,j in [(0,1),(0,2),(1,0),(2,0),(1,2),(2,1)]]==[F(3,10),F(1,4),F(3,5),1,0,0]
assert all(pi[i]*a==pi[j]*q[j,i] for (i,j),a in q.items())
assert all(sum(q[i,j]*(x[i]-x[j]) for j in range(3) if j!=i)==(s+d)*x[i] for i in range(3))
assert sum(q.values())==2*s+d
print("D*, K, time factor, visibility exponent:",d,1+d/s,1/d,2+s/d)
