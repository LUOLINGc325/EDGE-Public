"""Exact checks of the two product-matrix endpoints for u eta <= lambda."""
from fractions import Fraction as F
from random import Random
from collections import Counter
import sympy as sp

def identities():
    x,y,l=sp.symbols('x y l')
    u=(1+l)/2
    eta=x+y
    d=eta-l
    C=((x-y)**2+d**2)/4+l*eta*d/2
    assert sp.expand(u*(x*x+y*y)-l*(u*eta-x*y)+l*l/4-C)==0
    assert sp.expand(C-u*x*(d-y)-l*x*y-(l*l/4-u*y*(l-y)))==0
    assert sp.expand((u-l)*x*y-l*(u-x)*d-(x-l)*(u*y-l*(u-x)))==0

def check(alpha,beta):
    N=len(alpha)
    E=lambda arr: sum(arr,F(0))/N
    u=E(alpha)
    assert u==E(beta)
    l=2*u-1
    if not 0<l<1:return
    S=list(map(min,alpha,beta)); V=list(map(max,alpha,beta)); eta=E(S)
    if u*eta>l:return
    A=[a>=b for a,b in zip(alpha,beta)]
    x=E(s for s,a in zip(S,A) if not a); y=eta-x
    if y>x:
        alpha,beta=beta,alpha
        A=[not a for a in A]
        x,y=y,x
    assert y<=l
    z=x
    case='symmetric regime'
    if x>l:
        z=x*y/(eta-l)
        case='asymmetric'
        assert z<=l*(u-x)/(u-l)
    p=[(y/(u-y) if a else z/(u-x))*(1-v)/v if u*s>l else F(0) for s,v,a in zip(S,V,A)]
    assert min(p)>=0 and max(p)<=1
    I=range(N)
    w=[[alpha[i]*beta[j]*(max(p[i],p[j]) if A[i] and not A[j] else 1) for j in I] for i in I]
    R=list(map(E,w)); T=list(map(E,zip(*w)))
    a=E(R)
    J=E(r*t for r,t in zip(R,T))
    assert a<=u*eta and J>=l*a-l*l/4
    return case

if __name__=='__main__':
    identities()
    rng=Random(1337)
    count=Counter()
    for _ in range(15000):
        n=rng.randrange(2,10)
        k=rng.randrange(1,n*50)
        def sample_side():
            side=[100]*n
            d=k
            while d:
                j=rng.randrange(n)
                if side[j]:
                    v=rng.randint(1,min(side[j],d))
                    d-=v
                    side[j]-=v
            return [F(i,100) for i in side]
        count[check(sample_side(),sample_side())]+=1
    print(count)
