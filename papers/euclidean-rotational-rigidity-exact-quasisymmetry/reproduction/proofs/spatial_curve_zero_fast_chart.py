from collections import defaultdict
from functools import lru_cache
from math import comb
from flint import fmpq
import sympy as sp
from spatial_curve_infinity_resonance import ring,q,t,sg,ms,ns,parameters,unit,empty,profile_names,characteristic_rows,coefficient,at_center
A=parameters[profile_names.index('A')]
# q represents sqrt(z); t represents y/sqrt(z) in this script.
na,nb=100000,100000
def cut(p):
    return ((p%q**(na+1))%t**(nb+1))%(sg*sg+1)
@lru_cache(None)
def rows():
    d,f,T=characteristic_rows()
    z,iz,w,*_=d.context().gens()
    rawA=d.context().gens()[12+profile_names.index('A')]
    f=(f+5*iz*(w*w+rawA)*d/3)%(z*iz-1)
    result=[]
    for raw,ys,ts in zip((d,f,T),(2,3,6),(-1,-1,-2)):
        co=defaultdict(fmpq)
        for powers,coeff in raw.to_dict().items():
            e=tuple(map(int,powers))
            ye=ys-e[2]-sum((j+1)*v for j,v in enumerate(e[3:7]))+sum((1-j)*v for j,v in enumerate(e[7:11]))
            te=ts+ye-e[0]+e[1]+sum(e[7:11])
            for j in range(e[2]+1):
                u=ye+j
                ab=3*u-2*te
                assert ab<100 and u<100
                pow=e[11]+j
                co[ab,u,pow%2,*e[3:11],*e[12:]]+=coeff*comb(e[2],j)*(-1)**(pow//2)
        co={k:v for k,v in co.items() if v}
        assert all(k[0]>=0 and k[1]>=0 for k in co)
        result.append(ring.from_dict(co))
    return result
def delta(f):
    u=unit+A*q*q*t*t+2*sg*q**3*t**3*ns[0]
    G=unit-sg*ms[0]+sg*q**3*t-t**2*ns[0]
    rates=[G*q,-(u+G)*t,empty]
    rates += [ms[j+1]-(j+1)*u*ms[j] for j in range(3)]+[empty]
    rates += [ns[j+1]-((j-1)*u-2*G)*ns[j] for j in range(3)]+[empty]
    return cut(sum((f.derivative(j)*v for j,v in enumerate(rates) if v),empty))
def elimin(d,f,third):
    first=delta(d)
    a,b=first.derivative(6),first.derivative(10)
    c,e=f.derivative(6),f.derivative(10)
    v,w=third.derivative(6),third.derivative(10)
    de=cut(a*e-b*c)
    p=cut(de*third-cut(v*e-w*c)*first-cut(a*w-b*v)*f)
    assert not p.derivative(6) and not p.derivative(10)
    pivot=d.derivative(9)
    assert at_center(pivot)==-16*sg*ms[0] and at_center(de)==512*sg*ms[0]*ns[0]
    tail=cut(pivot*ns[2]-d)
    h=int(p.degrees()[9])
    eq=empty
    for j in range(h+1):
        eq=cut(eq+cut(coefficient(p,9,j)*cut(tail**j))*cut(pivot**(h-j)))
    return eq
