"""Exact frequency bounds and enumerations when M is finite and the trace has two fixed poles."""
from fractions import Fraction
from math import prod
import sympy as sy
import spatial_curve_polar_faces as physical


def angular_face():
    b,chi,j,h,m=sy.symbols('b chi j h m',nonzero=True)
    p=physical.rows('weak')
    profile=list(sy.symbols(' '.join(physical.profile_names)))
    profile[0]=-b*b;profile[7]=profile[10]=0;profile[5]=b*b*(profile[6]-1-chi/2)
    v0=sy.symbols('v0');base=[1/b,0,1-chi,0,0,0,v0,0,0,0,*profile]
    def at(poly):
        return sy.factor(sum(sy.Rational(str(c))*prod(v**int(p)for v,p in zip(base,e)if p)
                         for e,c in poly.to_dict().items() if e[1]==0))
    drift=2*j/h
    a=sy.factor(-sum(at(p[0].derivative(2+i))*drift**i/b for i in range(4)))
    d=sy.factor(sum(at(p[1].derivative(6+i))*drift**i for i in range(4)))
    assert all(at(p[0].derivative(6+i)) == 0 for i in range(4))
    assert sy.factor(a-(2*j-3*h)/(b*h)) == 0
    factor=2*j*j+(h+2*m)*j-2*m*(h+2*m)
    assert sy.factor(d.subs(chi,1+m/h)/factor)==2/h**2
    print('Radial-independent angular pivots',a,d,flush=True)
    return j,h,m,factor


def enumerate_models():
    largest=0; ordinary=[]
    for N in range(1,5):
        high=[]
        for j in range(1,2*N+1):
            for m in range(1,j):
                if j>=2*m:continue
                h=Fraction(2*(j+2*m)*(j-m),2*m-j)
                if h.denominator==1 and h>2*N:high.append((int(h),m,j))
        ordinary.extend((N,h,m)for h in range(1,2*N+1) for m in range(1,2*h+16*N+1))
        largest=max(largest,*[2*(h+m)+4*N for h,m,j in high],*[2*(h+m)+4*N for n,h,m in ordinary if n==N])
        print('N',N,'h>2N',sorted(high),flush=True)
    assert largest==204
    print('Maximum degree of z under these bounds:',largest,flush=True)


if __name__=='__main__':
    angular_face();enumerate_models()
