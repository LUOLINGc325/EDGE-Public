"""Lazy Taylor/Laurent coefficients of the Frechet variation of the fourth physical curl."""
from pathlib import Path
from functools import lru_cache
from math import inf
from flint import fmpq,fmpq_mpoly_ctx
import sys
from rankone_drift_certificate import Disk
from orthogonal_axis_certificate import physical_curl_slots
names=("a ia w A m k k2 P2 h30 h12 h03 h40 h22 h13 h04 h50 h41 h32 h23 h14 h05 r "
       +" ".join(f"{p}{j}" for p in ('L','M','l','n','d') for j in range(1,10))).split()
C=fmpq_mpoly_ctx.get(tuple(names));G=dict(zip(names,C.gens()));a,ia,w,A,m,r=(G[k] for k in ('a','ia','w','A','m','r'))
zero=C.constant(0);one=C.constant(1)
rel=a*ia-1
def red(f):return f%rel if f else zero
class Ser:
    """Scalar Laurent series; u is the base-s valuation bound, d is its Euler shift."""
    __slots__=('u','d','coef','constant','__weakref__')
    def __init__(self,u,d,coef,constant=False):
        self.u=u;self.d=d;self.coef=lru_cache(None)(coef);self.constant=constant
    def at(self,n):return zero if n<self.u else self.coef(n)
def con(v):
    if isinstance(v,(int,fmpq)):v=C.constant(v)
    return Ser(0,0,lambda n:v if n==0 else zero,True) if v else nil
nil=Ser(inf,0,lambda n:zero,True)
def add(x,y):
    if x is nil:return y
    if y is nil:return x
    assert x.d==y.d
    return Ser(min(x.u,y.u),x.d,lambda n:x.at(n)+y.at(n),x.constant and y.constant)
def neg(x):
    return nil if x is nil else Ser(x.u,x.d,lambda n:-x.at(n),x.constant)
def mul(x,y):
    if x is nil or y is nil:return nil
    def get(n):
        if x.constant:return red(x.at(0)*y.at(n))
        if y.constant:return red(y.at(0)*x.at(n))
        return red(sum((x.at(j)*y.at(n-j) for j in range(x.u,n-y.u+1)),zero))
    return Ser(x.u+y.u,x.d+y.d,get,x.constant and y.constant)
def dx(x):
    if x.constant:return nil
    return Ser(max(0,x.u-1) if not x.d else x.u-1,x.d,
               lambda n:(n+1+(r if x.d else zero))*x.at(n+1))
class S:
    __slots__=('b','v')
    def __init__(self,b=nil,v=nil):self.b,self.v=b,v
    @classmethod
    def scalar(cls,v):return v if isinstance(v,S) else S(con(v))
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
        o=S.scalar(o);return S(mul(self.b,o.b),add(mul(self.b,o.v),mul(self.v,o.b)))
    __rmul__=__mul__
    def __truediv__(self,n):return self*fmpq(1,n)
    def derivative(self):return S(dx(self.b),dx(self.v))
def at(n,ro):return (ro.b,ro.v)[n]
def src(start,lane,fn):return Ser(start,lane,fn)
def data():
    L=S(src(1,0,lambda n:G[f'L{n}']),src(1,1,lambda n:G[f'l{n}']))
    M=S(src(2,0,lambda n:G[f'M{n}']),src(0,1,lambda n:G[f'n{n}'] if n else one))
    @lru_cache(None)
    def coef(label,j,n):
        if n==0:return (a,w,ia)[label] if j==0 else zero
        if label==2:
            t=sum((coef(0,i,h)*coef(2,j-i,n-h)
                   for i in range(j+1) for h in range(n+1) if (i,h)!=(0,0)),zero)
            return red(-ia*t)
        f=field[label]
        v=at(j,f).at(n-1)
        return red(v*G[f'd{n}']) if j else v/n
    def val(l,i):return src(i,i,lambda n:coef(l,i,n))
    aa,ww,ih=(S(val(l,0),val(l,1)) for l in range(3))
    z=aa*aa
    field=(aa*(ww-L),S.scalar(A)+ww*ww-z*z+2*z*M)
    class Section(Disk):
        degree_limit=5;coefficient_zero=S();coefficient=staticmethod(S.scalar);simplify=staticmethod(lambda x:x)
        def axis(self):return type(self)({k:y for k,v in self.items() if (y:=v.derivative())})
    co=lambda k:S.scalar(G[k])
    prof=(co('A'),S(),S.scalar(1),*(co(k) for k in 'm k k2 P2 h30'.split()),S(),co('h12'),co('h03'),co('h40'),S(),co('h22'),co('h13'),co('h04'))
    hh={ (5-j,j):co(k) for j,k in enumerate('h50 h41 h32 h23 h14 h05'.split()) }
    rows=physical_curl_slots(Section,prof,(ih/2,S(),S.scalar(m)+z-M),(aa,S(),ih),z,first_height=ww*ih,fifth_flux=hh)
    return [v for j,ro in enumerate(rows) for xy,v in sorted(ro.items()) if j and xy[1]!=1]
