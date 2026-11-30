"""General comparable raw equations. Normalize all profiles algebraically, including Gamma=0."""
from norm_equal_zero_physical import cut,eliminate,pp
from flint import fmpq_mpoly_ctx,fmpq
from functools import cache
from math import prod
import sympy as S
R=fmpq_mpoly_ctx.get(('v','h','k','x','t','z','P','Gamma',*pp))
v,h,k,x,t,z,P,G,*pr=R.gens();Z=R.constant(0);sub=dict(zip(pp,pr))
sub['h12']=P+sub['A']*sub['k1']-2*sub['A']*sub['m'];sub['h03']=(G-sub['m']**2)/3
SCTX=fmpq_mpoly_ctx.get(('v','h','k','x','t','Y','P'))
@cache
def rawfull():
    def project(poly):
        comp=[Z,Z]
        for (ek,eu,ev,eq,eg,ea,eb,ez,el),coef in cut(poly)[1].items():
            if eq or eb or el:continue
            lead=k**ek*(h-k)**eu*v**ev*(-16*x)**eg*t**ea*z**ez
            for mon,cf in coef.to_dict().items():
                assert not any(mon[10:13])
                power=int(mon[9])+eg+ea+3*int(mon[13+pp.index('h03')])
                comp[power%2]+=cf*(-1)**(power//2)*lead*prod(sub[s]**int(j) for s,j in zip(pp,mon[13:]) if j)
        return comp
    rows=[]
    for num,de in eliminate():
        a,b=project(num);c,d=project(de);den=c*c+d*d
        assert den and den.is_constant()
        u=(a*c+b*d)/den.leading_coefficient();w=(b*c-a*d)/den.leading_coefficient()
        assert bool(u)!=bool(w)
        ans={}
        for m,cc in (u+w).to_dict().items():
            assert m[5]==m[7] and not any(m[8:]),(tuple(m),cc)
            ans[tuple(m[:7])]=cc
        rows.append(SCTX.from_dict(ans))
    U,V,C=rows;C=C/C.leading_coefficient()
    return V,U+SCTX.gen(0),C
def symbolic():
    vs=S.symbols('v h k x t Y P')
    return vs,[S.Poly.from_dict({tuple(map(int,mm)):S.Rational(str(cc)) for mm,cc in q.to_dict().items()},vs).as_expr() for q in rawfull()]
if __name__=='__main__':
    raw=rawfull()
    print('original six rows give full projected sizes',*(len(q) for q in raw))
    for f,order in zip(raw,(3,2,4)):assert max(2*mm[0]+mm[1]+mm[2]+mm[4] for mm in f.to_dict())<=order
    sy,rs=symbolic();v,h,k,x,t,Y,P=sy
    print('remaining affine leaf',S.factor(rs[2].subs({v:-12,h:0,k:-5,x:-S.Rational(14,5),t:-1,Y:-S.Rational(23,112),P:2})))
