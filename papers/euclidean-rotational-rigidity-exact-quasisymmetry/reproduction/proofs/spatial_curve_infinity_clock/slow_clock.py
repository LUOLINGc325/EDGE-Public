"""Principal arclength variations at q=xp -> 0 along a pole of p."""
from slow_rates import *
import sympy as sp

def verify():
    # All three reduced equations start with q^0=0 or the solved EK equation.
    # Here the q series is computed through q^2, the degree needed for all symbols.
    ll=rsolve()
    lower,upper=(Rep(as_poly(j)).apply(ll) for j in (1,2))
    assert not getcoef(lower,qi,0) and not getcoef(upper,qi,0)
    for f,k in ((lower,3),(upper,4)):
        v=getcoef(f,qi,1)
        assert v==t**k*getcoef(v,ti,k)
        assert all(not any(e[2+j] for j in range(10)) for e in v.to_dict())
    assert not getcoef(getcoef(lower,qi,2),ti,0)
    n,r,sc=sp.symbols('n r sc',nonzero=True)
    vv,sig,h12,ms,HH,AA,k1,h03=sp.symbols('V0 sigma h12 m H A k1 h03')
    hval= -6*sc -sig*HH*ms**2+3*HH*h03-2*AA*ms+AA*k1+sp.Rational(15,8)
    gg=sp.symbols('P1:9')
    eta=(n-1)/n
    sub={x:eta**j for j,x in enumerate(gg,1)}
    def index(f,l):
        # Variation x(s)=b*s^n*(1+eps*s^r), for the term q*t^(-l)*f(G).
        return sp.factor((1+(l+1)*r/n)*f.subs(sub)+(r+1)/n*sum(
            f.diff(z).subs(sub)*((eta+r/n)**j-eta**j) for j,z in enumerate(gg,1)))
    def sym(f):return sp.sympify(str(f).replace('^','**'))
    first=sym(getcoef(getcoef(upper,qi,2),ti,0))
    assert (first/vv).cancel().is_polynomial(*gg)
    f=sp.factor(first/vv)
    falling=lambda k:sp.prod(n+r-j for j in range(k))/n**k
    assert sp.cancel(index(f,4)-512*falling(5))==0
    for f0,l,exp,coeff in ((lower,2,3,-128*sp.I*sc),(upper,3,4,-16)):
        f=sym(getcoef(getcoef(f0,qi,2),ti,1)).subs(vv,0).subs(h12,hval).subs(sig,sp.I)
        if l==3:f=f.subs(sc,0)
        assert sp.cancel(index(f,l)-coeff*falling(exp))==0
    print("The three slow-pole arclength indices are nonzero multiples of the falling "
          "factorials (n+r)_5, (n+r)_3 and (n+r)_4. All slow poles of p are simple.",flush=True)
