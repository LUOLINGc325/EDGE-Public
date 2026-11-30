"""Exact pullback of the original curl onto x=1/z when K=xV; y^2=x."""
from functools import lru_cache
from flint import fmpq,fmpq_mpoly_ctx
from rankone_drift_certificate import Disk
from orthogonal_axis_certificate import physical_curl_slots
from math import inf
import sys,os
chart=os.environ.get("QS_INF_CHART","P")
jets=12
names=('sigma','H',*(f'P{j}' for j in range(jets)),*(f'V{j}' for j in range(jets)),
       *'A m k1 k2 pressure2 h30 h12 h03 h40 h22 h13 h04 h50 h41 h32 h23 h14 h05'.split())
R=fmpq_mpoly_ctx.get(names)
g=dict(zip(names,R.gens()));zero,one=R.constant(0),R.constant(1)
if os.environ.get('QS_NOANG')=='1':g['m']=g['h03']=zero
i,H,A,P,V=(g[k] for k in ('sigma','H','A','P0','V0'))
rel=i**2+1
def reduce(f):return f%rel if f else zero
class S:
    __slots__=('lo','hi','get','__weakref__')
    def __init__(self,lo,hi,fn):self.lo,self.hi,self.get=lo,hi,lru_cache(None)(fn)
    def at(self,n):return zero if n<self.lo or n>self.hi else self.get(n)
    def __bool__(self):return self.lo<=self.hi
    @classmethod
    def scalar(cls,v):
        if isinstance(v,S):return v
        if isinstance(v,(int,fmpq)):v=R.constant(v)
        return mono(0,v)
    def __add__(self,o):
        if isinstance(o,Disk):return NotImplemented
        o=S.scalar(o)
        if not self:return o
        if not o:return self
        return S(min(self.lo,o.lo),max(self.hi,o.hi),lambda n:self.at(n)+o.at(n))
    __radd__=__add__
    def __neg__(self):return S(self.lo,self.hi,lambda n:-self.at(n)) if self else self
    def __sub__(self,o):
        if isinstance(o,Disk):return NotImplemented
        return self+(-S.scalar(o))
    def __rsub__(self,o):return S.scalar(o)-self
    def __mul__(self,o):
        if isinstance(o,Disk):return NotImplemented
        o=S.scalar(o)
        if not self or not o:return nil
        def coef(n):
            lower,upper=max(self.lo,n-o.hi),min(self.hi,n-o.lo)
            return reduce(sum((self.at(j)*o.at(n-j) for j in range(lower,upper+1)),zero))
        return S(self.lo+o.lo,self.hi+o.hi,coef)
    __rmul__=__mul__
    def __truediv__(self,n):return self*fmpq(1,n)
    def axis(self):
        if not self:return nil
        if self.lo==self.hi==0 and not any(self.at(0).degrees()[1:2+2*jets]):return nil
        def coef(n):
            out=zero
            for off,cf in clock:
                k=n+2-off
                old=self.at(k)
                if not old:continue
                euler=k*old
                for pref,offset in [('P',2),('V',2+jets)]:
                    for j in range(jets-1):
                        part=old.derivative(offset+j)
                        if part:euler+=2*g[f'{pref}{j+1}']*part
                    assert not old.derivative(offset+jets-1)
                out-=cf*euler
            old=self.at(n)
            if old:out+=(A+H**2)*old.derivative(1)
            for off,cf in h_extra:
                old=self.at(n-off)
                if old:out+=cf*old.derivative(1)
            return reduce(out)
        return S(self.lo+min(0,*[a-2 for a,b in clock]),self.hi+max(0,*[a-2 for a,b in clock],*[a for a,b in h_extra]),coef)
if chart=='P':
    clock=[(0,P)];h_extra=[(2,2*i*V)]
elif chart=='M':
    clock=[(0,i),(2,H-i*P),(6,-V)];h_extra=[(2,2*i*V)]
elif chart=='S':
    ns=int(os.environ['QS_SLOW_N']);clock=[(0,P/ns)];h_extra=[(0,2*i*V)]
elif chart=='B':
    clock=[(0,i),(2,H),(6,-(P+V)/2)];h_extra=[(2,2*i*V)]
elif chart=='W':
    clock=[(0,i),(2,H),(4,-P/2),(6,-V/2)];h_extra=[(2,2*i*V)]
elif chart=='T':
    clock=[(0,i),(2,H),(4,-V/2),(6,-P/2)];h_extra=[(0,2*i*V)]
elif chart=='N':
    clock=[(0,i),(2,H),(4,-(P+V)/2)];h_extra=[(0,2*i*V)]
else:raise ValueError(chart)
nil=S(inf,-inf,lambda n:zero)
def mono(k,p):return S(k,k,lambda n:p) if p else nil
class Section(Disk):
    degree_limit=5;coefficient_zero=nil;coefficient=staticmethod(S.scalar);simplify=staticmethod(lambda a:a)
    def axis(self):return type(self)({k:y for k,v in self.items() if (y:=v.axis())})
@lru_cache(None)
def physical():
    s=S.scalar
    n0=ns if chart=='S' else 1
    aa,ia,z=mono(-n0,one),mono(n0,one),mono(-2*n0,one)
    w=mono(-2*n0,i)+s(H)
    if chart=='P':tau=s(g['m']+i*H)+mono(-2,-i*P)+mono(4,-i*V)
    elif chart=='M':tau=mono(-2,one)+s(g['m']-P)
    elif chart=='S':tau=s(g['m']+i*H)+mono(-2,-i*P)+mono(2*ns,-i*V)
    elif chart=='B':tau=mono(-2,one)+s(g['m'])+mono(4,-i*(V-P)/2)
    elif chart=='W':tau=mono(-2,one)+s(g['m'])+mono(2,i*P/2)+mono(4,-i*V/2)
    elif chart=='T':tau=mono(-2,one)+s(g['m'])+mono(2,-i*V/2)+mono(4,i*P/2)
    else:tau=mono(-2,one)+s(g['m'])+mono(2,-i*(V-P)/2)
    prof=(s(A),nil,s(1),*(s(g[k]) for k in 'm k1 k2 pressure2 h30'.split()),nil,s(g['h12']),s(g['h03']),
          s(g['h40']),nil,s(g['h22']),s(g['h13']),s(g['h04']))
    hh={(5-j,j):s(g[k]) for j,k in enumerate('h50 h41 h32 h23 h14 h05'.split())}
    rows=physical_curl_slots(Section,prof,(ia/2,nil,tau),(aa,nil,ia),z,first_height=w*ia,fifth_flux=hh)
    return [f for j,row in enumerate(rows) for xy,f in sorted(row.items()) if j and xy[1]!=1]
def leading(j,power):
    row=physical()[j]
    for k in range(row.lo,power):assert not row.at(k),(j,k,len(row.at(k)))
    poly=row.at(power)
    assert poly
    return poly
