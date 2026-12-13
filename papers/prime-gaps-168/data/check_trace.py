"""Finite regression tests for trace. Standard library only.
Evaluate cyclotomic sums in F_2311 with a primitive p-th root.
Conjugation is performed before evaluation, by negating the phase.
This tests algebraic identities, not bounds on absolute values.
"""
from itertools import product
from math import gcd
assert __debug__
l=2311
assert all(l%d for d in range(2,49))
def test(p):
    Z=range(p); G=range(1,p)
    inv=lambda x:pow(x,-1,p)
    z=next(x for x in range(2,l) if pow(x,p,l)==1)
    e=[pow(z,x,l) for x in Z]
    def kl(t):return sum(e[(a+b+t*inv(a*b))%p] for a,b in product(G,G))%l
    K=[kl(t) for t in Z]
    # Scale C by p^2 throughout, for both expressions for the trace.
    def entry(a,b,sig):
        return sum(K[sig*a*h%p]*K[-sig*b*h%p]*e[sig*h%p] for h in G)%l
    C={(a,b):entry(a,b,1) for a,b in product(G,G)}
    D={(a,b):entry(a,b,-1) for a,b in product(G,G)}
    assert all(D[a,b]==C[-b%p,-a%p] for a,b in product(G,G))
    both=[(s,t) for s,t in product(G,G) if s*t*t%p==t*s*s%p==1]
    assert both==[(s,s) for s in G if s**3%p==1] and len(both)==gcd(3,p-1)
    print('p',p,'simultaneous exceptions',both)
    if p>7:return
    # Sum the left side by six labels and two dilations.
    def cycles(K,L):
        return {(m,n,u): K[m,n]*L[u,n]%l for m,n,u in product(G,repeat=3)}
    B=cycles(C,D);J=cycles(D,C)
    shifts=[ [0]+[x*inv(j)%p for j in G] for x in G ]
    left=0
    for a,b,c,d,f,g in product(G,repeat=6):
        h=k=0
        for X,Y in product(shifts,repeat=2):
            A,U,V=X[a],X[b],X[c]
            R,S,T=Y[d],Y[f],Y[g]
            h+=B[A,R,U]*B[U,S,V]*B[V,T,A]
            k+=J[A,R,U]*J[U,S,V]*J[V,T,A]
        left=(left+h*k)%l
    # Independently form tr((H H*)^3) without any label expansion.
    right=0
    for s,t in product(G,G):
        H={(a,b):C[a,b]*D[s*a%p,t*b%p]%l for a,b in product(G,G)}
        L={(a,b):D[a,b]*C[s*a%p,t*b%p]%l for a,b in product(G,G)}
        M={(a,c):sum(H[a,b]*L[c,b] for b in G)%l for a,c in product(G,G)}
        right+=sum(M[a,b]*M[b,c]*M[c,a] for a,b,c in product(G,repeat=3))
    right=(p-1)**2*right%l
    assert left==right
    print('trace identity mod',l,left,right)
for p in (3,5,7,11):test(p)
# Test the linear coefficient constraint on split parameters in larger fields.
for p in (13,19,31,43):
    G=range(1,p)
    roots={a:[b for b in G if b**6%p==a] for a in G}
    cnt=0
    for a in G:
        if a==1:continue
        ratios=set()
        for i,j,k,m in product(roots[1],roots[a],roots[1],roots[a]):
            assert (i+j)%p and (k+m)%p
            ratios.add(pow(-(i+j)*pow(k+m,-1,p),3,p))
            cnt+=1
        assert len(ratios)<=6**4
    print('p',p,'linear coefficient tests',cnt)
print('OK')
