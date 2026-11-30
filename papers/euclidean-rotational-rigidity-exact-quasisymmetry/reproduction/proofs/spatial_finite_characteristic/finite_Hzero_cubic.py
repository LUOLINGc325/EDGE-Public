"""Cubic-versus-(q V) leading terms at the alpha=0 H generic point."""
from finite_corner_system import eliminate
from flint import fmpq,fmpq_mpoly_ctx
import sympy as S
from functools import lru_cache
from pathlib import Path
R=fmpq_mpoly_ctx.get(('x','k','u','v','r'));x,k,u,v,r=R.gens();O=R.constant(1);Z=R.constant(0)
def checkparts(q):
    out=[{},{}]
    for m,c in q.to_dict().items():
        a,b,h=map(int,m[6:9]);j=int(m[0]-m[1])
        if 3*a+4*b+2*h!=2*j or b+a//2>1:continue
        assert not a%2 and not m[2] and not any(m[13:])
        B=b+a//2;H=h+a//2;ph=int(m[9])+B+H;key=tuple(map(int,(H,*m[3:6],B)))
        v=c*(-16)**H*(-1)**(ph//2);out[ph%2][key]=out[ph%2].get(key,0)+v
    return [R.from_dict(z) for z in out]
def partial():
    fs=[]
    for (an,ad),ph in zip(eliminate(),(1,0,1)):
        n=checkparts(an)[ph];den=checkparts(ad)[ph if len(ad)>1 else 0];d0=den.compose(x,k,u,v,Z);assert d0.is_constant();d0=d0.leading_coefficient()
        fs.append((n*(2-den/d0)/d0)%(r*r))
    U,V,C=fs;rate=(x*(2+2*r-k-u),v,U,V,r*(u-k))
    out=[]
    for j in range(6):
        out.append(C)
        if j<5:C=sum((z*C.derivative(k) for k,z in enumerate(rate)),Z)%(r*r)
    return out
def run():
    fs=partial();d,e=S.symbols('d e')
    for xp in (fmpq(1),fmpq(1,2),fmpq(3,2)):
        # Shifts around (k,u,v)=(-2,2+x,0); v=e,r=d e^2.
        br=[None,None]
        polys=[z.compose(O*xp,k-2,u+2+xp,v,r) for z in fs]
        raw=[]
        K,U=S.symbols('K U')
        for z in polys:
            f=0
            for m,c in z.to_dict().items():
                _,a,b,h,g=m
                if a+b+h+2*g<=3:f+=S.Rational(str(c))*K**int(a)*U**int(b)*e**int(h+2*g)*d**int(g)
            raw.append(f)
        M=S.Matrix([[f.diff(y).subs({K:0,U:0,e:0}) for y in (K,U)] for f in raw]);inv=M[:2,:].inv();KS=US=0
        for n in (1,2,3):
            p=S.Matrix([S.expand(z.subs({K:KS,U:US})).coeff(e,n) for z in raw]);g=-inv*p[:2,:];p=(p+M*g).applyfunc(S.factor);KS+=g[0]*e**n;US+=g[1]*e**n
            print('cubic H0',xp,n,[S.factor(z) for z in p[2:]],flush=True)
        ps=[S.monic(z,d) for z in p[2:] if z];gg=S.gcd_list(ps);print('gcd',xp,S.factor(gg),flush=True)
if __name__=='__main__':run()
