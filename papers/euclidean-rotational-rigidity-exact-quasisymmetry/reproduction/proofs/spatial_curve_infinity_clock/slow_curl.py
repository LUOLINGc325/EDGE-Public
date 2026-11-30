"""Original fourth order pulled back to q=xp, t=1/p. Both square roots are bookkeeping."""
from euler_chart import R,zero,one,i,H,A,P,V,g,reduce,jets
from functools import lru_cache
from math import inf
from flint import fmpq
from rankone_drift_certificate import Disk
from orthogonal_axis_certificate import physical_curl_slots
import sys
def compact(d):return {e:c for e,f in d.items() if (c:=reduce(f))}
def ladd(a,b):
    out=dict(a)
    for e,c in b.items():out[e]=out.get(e,zero)+c
    return {e:v for e,v in out.items() if v}
def lprod(a,b):
    out={}
    for k,f in a.items():
        for l,h in b.items():out[k+l]=out.get(k+l,zero)+f*h
    return compact(out)
class S:
    __slots__=('lo','hi','get')
    def __init__(self,lo,hi,get):self.lo,self.hi,self.get=lo,hi,lru_cache(None)(get)
    def at(self,j):return {} if j<self.lo or j>self.hi else self.get(j)
    def __bool__(self):return self.hi>=self.lo
    @classmethod
    def scalar(cls,x):
        if isinstance(x,S):return x
        if isinstance(x,(int,fmpq)):x=R.constant(x)
        return mon(0,0,x)
    def __add__(self,o):
        if isinstance(o,Disk):return NotImplemented
        o=S.scalar(o)
        if not self:return o
        if not o:return self
        return S(min(self.lo,o.lo),max(self.hi,o.hi),lambda k:ladd(self.at(k),o.at(k)))
    __radd__=__add__
    def __neg__(self):return S(self.lo,self.hi,lambda k:{n:-f for n,f in self.at(k).items()}) if self else self
    def __sub__(self,o):
        if isinstance(o,Disk):return NotImplemented
        return self+-S.scalar(o)
    def __rsub__(self,o):return S.scalar(o)+-self
    def __mul__(self,o):
        if isinstance(o,Disk):return NotImplemented
        o=S.scalar(o)
        if not o or not self:return nil
        def get(k):
            ans={}
            for n in range(max(self.lo,k-o.hi),min(self.hi,k-o.lo)+1):
                ans=ladd(ans,lprod(self.at(n),o.at(k-n)))
            return ans
        return S(self.lo+o.lo,self.hi+o.hi,get)
    __rmul__=__mul__
    def __truediv__(self,num):return self*fmpq(1,num)
    def axis(self):
        if not self:return nil
        # q^k/2 t^l/2 E = (k*g1+l*(1-g1))/2
        def get(k):
            out={}
            for l,f in self.at(k).items():
                h=(k*g1+l*(1-g1))*f
                for j in range(jets-1):
                    if j:
                        zz=f.derivative(2+j)
                        if zz:h+=2*(g[f'P{j+1}']-g1*g[f'P{j}'])*zz
                    zz=f.derivative(2+jets+j)
                    if zz:h+=2*g[f'V{j+1}']*zz
                assert not f.derivative(2+jets-1) and not f.derivative(2+2*jets-1)
                out[l-2]=out.get(l-2,zero)-h
                h=f.derivative(1)
                if h:out[l]=out.get(l,zero)+(A+H**2+2*i*V)*h
            return compact(out)
        return S(self.lo,self.hi,get)
nil=S(inf,-inf,lambda j:{})
g1=g['P1']
def mon(q,t,f):return S(q,q,lambda j:{t:f}) if f else nil
class Section(Disk):
    degree_limit=5;coefficient_zero=nil;coefficient=staticmethod(S.scalar);simplify=staticmethod(lambda f:f)
    def axis(self):return type(self)({k:g for k,f in self.items() if (g:=f.axis())})
@lru_cache(None)
def physical():
    s=S.scalar;aa,ia,z=mon(-1,-1,one),mon(1,1,one),mon(-2,-2,one)
    w=mon(-2,-2,i)+s(H)
    tau=s(g['m']+i*H)+mon(0,-2,-i)+mon(2,2,-i*V)
    prof=(s(A),nil,s(1),*(s(g[k]) for k in 'm k1 k2 pressure2 h30'.split()),nil,s(g['h12']),s(g['h03']),s(g['h40']),nil,s(g['h22']),s(g['h13']),s(g['h04']))
    raw=physical_curl_slots(Section,prof,(ia/2,nil,tau),(aa,nil,ia),z,first_height=w*ia)
    return [v for j,ro in enumerate(raw) for xy,v in sorted(ro.items()) if j and xy[1]!=1]
