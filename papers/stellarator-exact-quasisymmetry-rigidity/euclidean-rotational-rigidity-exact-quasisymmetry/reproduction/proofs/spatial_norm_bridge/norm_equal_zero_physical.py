"""Actual three comparable strain equations at z=0 and bounded x=-1/(8zJ)."""
from spatial_fast_characteristic.fast_universal_physical import cut,eliminate,profile
from flint import fmpq_mpoly_ctx
from functools import lru_cache
from sympy import Poly,Rational,symbols
from math import prod
pp=tuple(map(str,profile))
R=fmpq_mpoly_ctx.get(('v','h','k','x','t','P',*pp))
v,h,k,x,t,P,*pr=R.gens();Z=R.constant(0);O=R.constant(1)
sub=dict(zip(pp,pr));sub['h12']=P+sub['A']*sub['k1']-2*sub['A']*sub['m']
@lru_cache(None)
def physical():
    def project(poly):
        comp=[Z,Z]
        for (ek,eu,ev,eq,eg,ea,eb,ez,el),coef in cut(poly)[1].items():
            if eq or eb or ez or el:continue
            lead=k**ek*(h-k)**eu*v**ev*(-16*x)**eg*t**ea
            for mon,cf in coef.to_dict().items():
                assert not any(mon[10:13])
                power=int(mon[9])+eg+ea
                comp[power%2]+=cf*(-1)**(power//2)*lead*prod(sub[s]**int(j) for s,j in zip(pp,mon[13:]) if j)
        return comp
    rows=[]
    for num,denom in eliminate():
        a,b=project(num);c,d=project(denom);den=c*c+d*d
        assert den.is_constant() and den
        u=(a*c+b*d)/den.leading_coefficient();w=(b*c-a*d)/den.leading_coefficient()
        assert bool(u)!=bool(w)
        q=u+w
        assert all(int(i)<=0 for i in q.degrees()[6:]),q.degrees()
        rows.append(q)
    U,V,C=rows;C=C/C.leading_coefficient()
    return V,U+v,C
def symbolic():
    vars=symbols('v h k x t P')
    return vars,[Poly.from_dict({tuple(int(i) for i in mm[:6]):Rational(str(cc)) for mm,cc in line.to_dict().items()},vars).as_expr() for line in physical()]
if __name__=='__main__':
    sy,rs=symbolic();print('three true quantities at z=0',*(len(q.as_ordered_terms()) for q in rs))
