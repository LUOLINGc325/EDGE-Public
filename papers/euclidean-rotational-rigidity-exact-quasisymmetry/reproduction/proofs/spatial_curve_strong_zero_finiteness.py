"""Thirteenth physical order: check the three possible escapes of the free jets."""
from math import prod
import sympy as s
import spatial_curve_strong_zero_contact as lo
from spatial_curve_strong_zero_high_shape import shape
h=lo.js;X=s.symbols(' '.join(h.names));S=dict(zip(h.names,X))
b,u,v,x,y,z,c,A,m,k,h30,h40=[S[n] for n in ('W0','u1','M0','u2','v2','v3','c','A','m','k1','h30','h40')]
slots=[h.names.index(n) for n in ('M0','u2','v2','v3')]
P=5*b-3*u;N=v+k-5*m;R=4*v+2*k-11*m

def extract(poly,weight):
    def degree(e):return sum(int(e[j])*w for j,w in zip(slots,weight))
    data=poly.to_dict();deg=max(degree(e) for e in data)
    return deg,sum(s.Rational(str(co))*prod(a**int(n) for a,n in zip(X,e) if n) for e,co in data.items() if degree(e)==deg)

def check(rows,low):
    D,G,F,H=map(h.tr,low)
    def clean(q):
        q=s.expand(q)
        q=s.expand(q-q.coeff(h40)*H/3072)
        q=s.expand(q-q.coeff(h30)*D/24)
        return s.factor(s.rem(q,c*c+s.Rational(1,16),c))
    alias=dict(zip(range(3,10),rows))
    weights=((0,1,2,2),(0,0,1,1),(0,0,0,1),(1,2,3,3))
    degrees=[[max(sum(int(e[j])*a for j,a in zip(slots,w)) for e in row.to_dict()) for w in weights] for row in rows]
    assert degrees==[[1,0,0,2],[2,1,0,4],[2,1,1,4],[3,1,1,6],[4,2,1,6],[4,2,2,8],[5,2,2,8]]
    assert s.expand(extract(alias[8],weights[2])[1]-1344*z*z)==0
    assert clean(extract(alias[7],(0,0,1,1))[1]-384*y*(z-c*(48*b+96*u)*y))==0
    assert clean(extract(alias[4],weights[0])[1]+384*(N*y+2*x*x))==0
    print('weighted degree rows',degrees,flush=True)

    # Escape with v bounded and x unbounded. Normalize y to one.
    def xface(n):
        p=extract(alias[n],weights[0])[1].subs({y:1,z:c*(48*b+96*u)},simultaneous=True)
        return clean(s.rem(p,x*x+N/2,x)).subs(u,5*b/3)
    assert s.factor(xface(9)+s.Rational(4960256,15)*b*x)==0
    assert s.factor(xface(8).subs(b,0)+59904*A)==0
    print('x-pole faces',-s.Rational(4960256,15)*b*x,-59904*A,flush=True)

    # Escape with v,x bounded and y unbounded.
    def yface(n):
        p=extract(alias[n],weights[1])[1].subs({y:1,z:c*(48*b+96*u),v:5*m-k},simultaneous=True)
        return clean(p)
    assert s.factor(yface(5)-2048*c*((8*k-37*m)*b+(52*k-245*m)*u))==0
    q=2340*A+3235*b*b-7469*b*u+8734*u*u
    assert s.factor(yface(8)+s.Rational(128,5)*q)==0
    assert 7469**2-4*3235*8734==-57231999
    h03=S['h03'];h12=S['h12']
    last=s.expand((yface(6)-384*F).subs({v:0,m:0,k:0}))
    assert s.factor(last-1024*(24*b*h03-8*h12+19))==0
    print('y-pole faces',(8*k-37*m)*b+(52*k-245*m)*u,q,'at m=k1=0',s.factor(last),flush=True)

    # Escape with v unbounded, normalizing v=1. The first three equations
    # solve scaled x,y,z, with constant nonzero v-leading pivots except P.
    sol={v:s.Integer(1),c:s.I/4};aa=[]
    for n in range(3,10):
        p=extract(alias[n],weights[3])[1].subs(sol,simultaneous=True)
        if n<6:
            a=(x,y,z)[n-3];sol[a]=s.factor(-p.subs(a,0)/p.diff(a))
        elif n in (7,9):aa.append(s.factor(p))
    H4=-219*b**4-7481*b**3*u+15552*b*b*u*u-10800*b*u**3+4968*u**4
    H5=292473*b**5+72650*b**4*u-3240291*b**3*u*u+4504032*b*b*u**3-1834920*b*u**4+626616*u**5
    t=s.symbols('t')
    e7=-32768*s.I*(-2*b+3*u)*H4/P**4
    e9=-262144*s.I*(-2*b+3*u)*H5/(15*P**5)
    assert all(s.cancel(s.factor(a)/e)==1 for a,e in zip(aa,(e7,e9)))
    assert s.gcd(H4.subs({b:1,u:t}),H5.subs({b:1,u:t}))==1
    assert H4.subs({b:0,u:1}) and H5.subs({b:0,u:1})
    assert s.expand((F.diff(v)-2*D).subs(u,2*b/3)+8*A+s.Rational(68,9)*b*b)==0
    print('v-pole common projective factor',3*u-2*b,'quartic/quintic gcd',1,flush=True)

if __name__=='__main__':check(shape(),lo.profile_constraints())
