"""Exact rational function field on the parametrized mixed exceptional conic."""
from finite_mixed_first import *
from flint import fmpq_mpoly_ctx
G=fmpq_mpoly_ctx.get(('r','p'));rr,pp=G.gens();one=G.constant(1);zero=G.constant(0)
class F:
    __slots__=('n','d')
    def __init__(self,n=0,d=None):
        if isinstance(n,F):self.n,self.d=n.n,n.d;return
        if not hasattr(n,'to_dict'):n=G.constant(n)
        if d is None:d=one
        if not n:self.n,self.d=zero,one;return
        fac=n.gcd(d)
        n,d=n//fac,d//fac
        lead=d.leading_coefficient();self.n,self.d=n/lead,d/lead
    def __bool__(self):return bool(self.n)
    def __add__(a,b):
        b=F(b)
        if not a:return b
        if not b:return a
        d=a.d.gcd(b.d);s,t=a.d//d,b.d//d;return F(a.n*t+b.n*s,s*b.d)
    __radd__=__add__
    def __neg__(a):return F(-a.n,a.d)
    def __sub__(a,b):return a+-F(b)
    def __rsub__(a,b):return F(b)+-a
    def __mul__(a,b):
        b=F(b)
        if not a or not b:return F()
        g=a.n.gcd(b.d);h=b.n.gcd(a.d);return F((a.n//g)*(b.n//h),(a.d//h)*(b.d//g))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=F(b);assert b
        return a*F(b.d,b.n)
    def __rtruediv__(a,b):return F(b)/a
    def __pow__(a,p):return F(a.n**p,a.d**p)
    def der(a,j):return F(a.n.derivative(j)*a.d-a.d.derivative(j)*a.n,a.d*a.d)
    def __repr__(a):return str(a.n)+' / '+str(a.d)
rr,pp=F(rr),F(pp);b0=pp**2+2*rr*(rr+2);X=(rr+2)*b0/(b0-2*pp);Y=2+X+pp*(rr+2-X)/(rr+2);K=-(1+rr)*(Y-X);r0=rr*(Y-K);x0=X*(2+2*rr-K-Y);r1=-rr*(rr+2);x1=-rr*X;rq=(r0,r1);pq=tuple((xval-X.der(0)*rval)/X.der(1) for rval,xval in zip(rq,(x0,x1)))
def adv(f,j):return f.der(0)*rq[j]+f.der(1)*pq[j]
V=adv(K,0);V1=adv(K,1)+r0-K*(1+rr);Us=adv(Y,0);Us1=adv(Y,1)+K;Vs=adv(V,0);Vs1=adv(V,1)+adv(V1,0)-K*V1
def evaluate(poly):
    axes=(rr,X,Y,V)
    @lru_cache(None)
    def pw(j,d):return axes[j]**d
    # Common denominator at fixed polynomial degrees.
    dd=poly.degrees()
    if not poly:return F()
    dem=one
    for a,m in zip(axes,dd):dem*=a.d**int(m)
    np=zero
    @lru_cache(None)
    def fac(j,t):return axes[j].n**t*axes[j].d**(int(dd[j])-t)
    for m,c in poly.to_dict().items():
        p=G.constant(c)
        for j,t in enumerate(m):p*=fac(j,int(t))
        np+=p
    return F(np,dem)
