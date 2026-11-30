"""Actual Puiseux germ at each low half-integer; products of all odd parts are retained."""
from linear_series import (S as Dual, Ser, nil, con, add, neg, mul, C, G, names, a, ia, w,
                                A,m,red,zero,one,Disk,physical_curl_slots,fmpq,lru_cache)
from pathlib import Path
from flint import fmpq_mpoly
import sys
amp=G['d9']
def shift(g,k,tag):
    if g is nil:return nil
    return Ser(g.u+k,tag,lambda n:g.at(n-k),False)
def dx(g):
    if g.constant:return nil
    return Ser((max(0,g.u-1) if g.u>=0 else g.u-1) if not g.d else g.u-1,
               g.d,lambda n:(fmpq(2*n+2+g.d,2))*g.at(n+1))
class S:
    __slots__=('b','v')
    def __init__(self,b=nil,v=nil):self.b,self.v=b,v
    @classmethod
    def scalar(cls,h):return h if isinstance(h,cls) else cls(con(h))
    def __bool__(self):return self.b is not nil or self.v is not nil
    def __add__(self,o):
        if isinstance(o,Disk):return NotImplemented
        o=S.scalar(o);return S(add(self.b,o.b),add(self.v,o.v))
    __radd__=__add__
    def __neg__(self):return S(neg(self.b),neg(self.v))
    def __sub__(self,o):
        if isinstance(o,Disk):return NotImplemented
        return self+(-S.scalar(o))
    def __rsub__(self,o):return S.scalar(o)-self
    def __mul__(self,o):
        if isinstance(o,Disk):return NotImplemented
        o=S.scalar(o)
        return S(add(mul(self.b,o.b),shift(mul(self.v,o.v),1,0)),
                 add(mul(self.b,o.v),mul(self.v,o.b)))
    __rmul__=__mul__
    def __truediv__(self,n):return self*fmpq(1,n)
    def derivative(self):return S(dx(self.b),dx(self.v))
def data(kappa):
    r=fmpq(2*kappa+1,2)
    L=S(Ser(1,0,lambda j:-ia**2/(16*(r-1)) if j==1 else G[f'L{j}']),
        Ser(kappa+1,1,lambda n:amp*G[f'l{n-kappa}']))
    M=S(Ser(2,0,lambda n:G[f'M{n}']),
        Ser(kappa,1,lambda n:amp*(G[f'n{n-kappa}'] if n>kappa else one)))
    @lru_cache(None)
    def coef(which,i,n):
        if not n and not i:return (a,w,ia)[which]
        if which==2:
            v=sum((coef(0,i1,j)*coef(2,i2,n-j-z)
                   for i1,i2,z in ((0,i,0),(1,1-i,1-i))
                   for j in range(n-z+1) if (i1,j)!=(0,0)),zero)
            return red(-ia*v)
        f=field[which];return (f.b,f.v)[i].at(n-1)*fmpq(2,2*n+i)
    def make(l,i):return Ser(kappa+1 if i else 0,i,lambda n:coef(l,i,n))
    aa,ww,ih=(S(make(j,0),make(j,1)) for j in range(3))
    z=aa*aa
    field=(aa*(ww-L),S.scalar(A)+ww*ww-z*z+2*z*M)
    class Section(Disk):
        degree_limit=5;coefficient_zero=S();coefficient=staticmethod(S.scalar);simplify=staticmethod(lambda x:x)
        def axis(self):return type(self)({k:y for k,v in self.items() if (y:=v.derivative())})
    co=lambda k:S.scalar(G[k]);prof=(co('A'),S(),S.scalar(1),*(co(k) for k in 'm k k2 P2 h30'.split()),S(),co('h12'),co('h03'),co('h40'),S(),co('h22'),co('h13'),co('h04'))
    hh={(5-j,j):co(k) for j,k in enumerate('h50 h41 h32 h23 h14 h05'.split())}
    raw=physical_curl_slots(Section,prof,(ih/2,S(),S.scalar(m)+z-M),(aa,S(),ih),z,first_height=ww*ih,fifth_flux=hh)
    return [v for i,ro in enumerate(raw) for xy,v in sorted(ro.items()) if i and xy[1]!=1]
def check(q, coefficient):
    rows=data(q)
    r=fmpq(2*q+1,2)
    weights=(1,3,4,5,6,7)
    for (band,j),(numerator,denominator) in coefficient.items():
        value=red(rows[j].v.at(q+band-weights[j]))
        assert not value%amp
        value=value//amp
        at_r=lambda poly:poly.subs({'r':r})
        assert not red(value*at_r(denominator)-at_r(numerator)),(r,band,j)
    print(f"All five exact nonlinear odd coefficients agree at r={r}.",flush=True)
