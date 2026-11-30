"""Normalized equations and exact face divisions at an infinite shear point."""
from flint import fmpq
from spatial_vertical_transport import (
    ring, variables, zero, one, physical_chart, reduce, z, iz, w, k, u, v,
    E, N, H, sigma, du, dv, ddu, profile,
)
from functools import lru_cache
from collections import defaultdict

def w_chart(poly,mult):
    d=defaultdict(fmpq)
    for t,c in poly.to_dict().items():
        a=list(map(int,t));a[6]+=mult-a[2];d[tuple(a)]+=c
    assert all(k[6]>=0 for k,c in d.items() if c),[(k,c) for k,c in d.items() if c and k[6]<0][:1]
    return reduce(ring.from_dict(d))
@lru_cache(None)
def physical():
    D,F,T=physical_chart(lambda *_:True);F=reduce(F+5*iz*E*w*w*D/3);return w_chart(D,0),w_chart(F,0),w_chart(T,1)

def subst(poly,table):return reduce(poly.compose(*[table.get(i,x) for i,x in enumerate(variables)]))
def through(poly,cut):return reduce(poly,cut)

def formal(cut):
    D,F,T=(through(q,cut) for q in physical())
    def mul(a,b):return through(a*b,cut)
    def at(p,d):return through(subst(p,d),cut)
    def inv(q):
        b=through(q,0);assert b in (16*sigma,-32*sigma)
        cc=next(iter(b.to_dict().values()));bi=((-sigma) if b.degrees()[9] else one)/cc;assert through(bi*b,cut)==1;v=one-mul(q,bi);ex=one
        for _ in range(cut):ex=one+mul(v,ex)
        return mul(bi,ex)
    Us=mul(-at(D,{10:zero}),inv(D.derivative(10)))
    dz=-2*z*(one-sigma*N+sigma*w);dW=-sigma*(w*w+(profile[0]-z*z)*E*E+2*z*E)-k*w
    rates=[dz,through(-iz**2*dz,cut),dW,v,Us,dv,-k*E,(u-k)*N,-(u+k)*H]
    def der(p):return through(sum((p.derivative(j)*v for j,v in enumerate(rates) if v),zero),cut)
    UUs=der(Us);f=at(F,{10:Us,12:UUs});Vs=mul(-at(f,{11:zero}),inv(f.derivative(11)));rates[5]=Vs
    C=at(T,{10:Us,11:Vs,12:der(Us)});return Us,Vs,C



def check_face(keepN):
    vars=list(variables);vars[8 if keepN else 7]=zero
    def r(q):return reduce(q%(E**2))
    def evalvar(q,index,numer,denom):
        bits=defaultdict(dict);deg=max(0,int(q.degrees()[index]))
        for a,c in q.to_dict().items():
            p=list(map(int,a));d=p[index];p[index]=0;bits[d][tuple(p)]=c
        return r(sum((r(ring.from_dict(st)*numer**d)*r(denom**(deg-d)) for d,st in bits.items()),zero))
    D,F,T=(r(q.compose(*vars)) for q in physical());dz=-2*z*(one-sigma*N+sigma*w);dW=-sigma*(w*w+(profile[0]-z*z)*E*E+2*z*E)-k*w
    rates=[dz,-iz*iz*dz,dW,v,du,dv,-k*E,(u-k)*N,-(u+k)*H,zero,ddu]
    rates=[r(rr.compose(*vars)) for rr in rates];DD=r(sum((q*D.derivative(i) for i,q in enumerate(rates) if q),zero))
    p=D.derivative(10);n=r(p*du-D);F,DD,T=[evalvar(q,10,n,p) for q in (F,DD,T)]
    p=DD.derivative(12);n=r(p*ddu-DD);F,T=[evalvar(q,12,n,p) for q in (F,T)]
    p=F.derivative(11);n=r(p*dv-F);T=evalvar(T,11,n,p); print('face',keepN,'T',len(T),str(T)[:350],flush=True);assert not T
