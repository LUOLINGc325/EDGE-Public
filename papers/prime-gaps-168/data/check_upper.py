"""Rational volumes of the eight noncentral types."""
from test_rates import *
from math import prod
def units(x):
    return ceil(10**18*x)
def up18(x):
    return F(units(x),10**18)
def grid(a,b,n):
    return [a+(b-a)*k/n for k in range(n+1)]
def sections(a,b,n,extra=()):
    points=sorted(set(grid(a,b,n)+[x for x in extra if a<x<b]))
    return list(zip(points,points[1:]))
def simplex(n,long,b):
    if long==0:
        k=(n-1)//2
        r=b-F(k,n)
        c=[F(min(k*i,(n-k)*(n-i)),n) for i in range(1,n)]
        points=[(F(1,n),)*n]
        for i,d in enumerate(c,1):
            lo=F(1,n)-(n-i)*r/(n*d)
            hi=F(1,n)+i*r/(n*d)
            points.append((lo,)*i+(hi,)*(n-i))
        return points,r**(n-1)/(n*factorial(n-1)*prod(c))
    if (n,long)==(5,2):
        c=(3,1,4,2)
        jac=F(1,2)
        def vertex(args):
            z,h,d,l=args
            u,v=1-2*b+z+d,(b-z-h)/2
            others=(u,u+l,v,v+h)
            return (*others,1-sum(others))
    elif long==15:
        c=(4,8,7,6,5,20)
        jac=F(1)
        def vertex(args):
            g=args[:-1]
            t=(1-b-sum((4-i)*g[i] for i in range(4)))/5+args[-1]
            leaves=tuple(t+sum(g[:i]) for i in range(6))
            return (*leaves,1-sum(leaves))
    else:
        assert (n,long)==(7,5)
        c=(4,7,10,5,4,4)
        jac=F(1,2)
        def vertex(args):
            g1,g2,g3,g4,h,d=args
            t=1-2*b+g2+2*g3+g4+h+d
            g=(g1,g2,g3,g4)
            leaves=tuple(t+sum(g[:i]) for i in range(5))
            return (*leaves,(1-sum(leaves)-h)/2,(1-sum(leaves)+h)/2)
    r=9*b-4
    points=[vertex([F(0)]*(n-1))]
    for i,d in enumerate(c):
        v=[F(0)]*(n-1)
        v[i]=r/d
        points.append(vertex(v))
    return points,jac*r**(n-1)/(factorial(n-1)*prod(c))


def cone(n,h,b):
    if (n,h) not in ((5,1),(5,4),(6,0)):
        return simplex(n,h,b)
    low=3-6*b if h==1 else (1-b)*3/4
    def vertex(z,x,y,d=0,e=0):
        u,v,w=z/3-y,z/3+y-x,z/3+x
        if h==1:q=(1-z)/2+d
        if h==4:q=u-d
        if n==6:return u,v,w,u-d,u-e,1-z-2*u+d+e
        return u,v,w,q,1-z-q
    pts=[vertex(low,0,0),vertex(b,0,0)]
    t=7*b/3-1
    if h==1:
        D=t/2
        pts.extend([vertex(b,D,D/2),vertex(b,D,2*D),vertex(b,0,0,D)])
        vol=F(3,8)*D**4
    elif h==4:
        pts.extend([vertex(b,t/2,t),vertex(b,2*t,t),vertex(b,0,0,t)])
        vol=F(3,64)*t**4
    else:
        pts.extend([vertex(b,t/2,t/4),vertex(b,t/5,2*t/5),vertex(b,0,0,t),vertex(b,0,0,t/2,t/2)])
        vol=F(3,6400)*t**5
    return pts,vol
def outer(v,n,h,b):
    pts,_=cone(n,h,b)
    t=7*b/3-1
    if n==7 and h==0:
        # Three largest
        pts=[p[-3:]+p[:-3] for p in pts]
        vol=F(3,256)*t**3
    elif (n,h) in ((5,1),(5,4),(6,0)):
        vol={(5,1):F(3,16),(5,4):F(3,16),(6,0):F(3,160)}[n,h]*t**3
    else:
        # Ordered first 2 or 3 in the displayed coordinates
        k=2 if n==5 else 3
        vol=(max(p[k-1]for p in pts)-min(p[0]for p in pts))**k/factorial(k)
    k=2 if (n,h)==(5,2) else 3
    assert all(min(p)>0 and list(p[:k])==sorted(p[:k])for p in pts)
    w=max(sum(p[:k])for p in pts)
    z=min(1-2*b,(1-w-slot(v))/2)-F('.000020')
    assert z>0 and min(min(p)for p in pts)>z
    return up18(vol/z/min(prod(p[:k])for p in pts))
