from slow_curl import *
from functools import lru_cache
from collections import defaultdict
QMAX=2
TMAX=8
q=P;t=g['V11']
def trunc(f):
    if not f:return zero
    return reduce((f%q**(QMAX+1))%t**(TMAX+1))
def mul(f,h):return trunc(f*h)
def getcoef(f,idx,deg):
    d={}
    for exp,c in f.to_dict().items():
        if exp[idx]==deg:
            e=list(exp);e[idx]=0;d[tuple(e)]=c
    return R.from_dict(d)
qi=2;ti=2+jets+11
def as_poly(j):
    row=physical()[j]
    lo=next(k for k in range(row.lo,0) if row.at(k))
    ts=min(row.at(lo))
    ans=zero
    for j0 in range(QMAX+1):
        dd=row.at(lo+2*j0)
        for k,f in dd.items():
            assert (k-ts)%2==0 and k>=ts
            nk=(k-ts)//2
            if nk<=TMAX:
                ans+=q**j0*t**nk*f
    return ans
class Rep:
    def __init__(self,f):
        groups=defaultdict(dict)
        end=2+jets
        for e,c in f.to_dict().items():
            ee=list(e)
            vv=e[end+1:end+8]
            ee[end+1:end+8]=[0]*7
            assert not any(ee[end+8:end+11])
            groups[vv][tuple(ee)]=c
        self.terms=[(p,R.from_dict(d)) for p,d in groups.items()]
    def apply(self,lift):
        ans=zero
        for ex,f in self.terms:
            for j,nn in enumerate(ex):
                for k in range(nn):f=mul(f,lift[j])
            ans+=f
        return trunc(ans)
def E(f,rho):
    ans=q*g1*f.derivative(qi)+(1-g1)*t*f.derivative(ti)-t*(A+H**2+2*i*V)*f.derivative(1)/2+f.derivative(2+jets)*rho
    for j in range(1,9):
        df=f.derivative(2+j)
        if df:ans+=df*(g[f'P{j+1}']-g1*g[f'P{j}'])
    assert not f.derivative(2+9)
    return trunc(ans)
def lift(rho):
    out=[rho]
    for j in range(6):out.append(E(out[-1],rho))
    return out
def rsolve():
    src=as_poly(0);early=getcoef(src,qi,0)
    assert early.derivative(2+jets+1)==96
    original=Rep(src);rho=zero
    for j in range(QMAX+1):
        rr=original.apply(lift(rho))
        rho-=q**j*getcoef(rr,qi,j)/96
    ly=lift(rho)
    assert not original.apply(ly)
    return ly
