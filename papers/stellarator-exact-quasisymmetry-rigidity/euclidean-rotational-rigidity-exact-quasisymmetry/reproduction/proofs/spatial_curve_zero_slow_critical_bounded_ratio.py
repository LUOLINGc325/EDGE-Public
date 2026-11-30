"""All resonant amplitudes at z*w^2 -> Z != 0 and M=o(w)."""
from math import prod
import sympy as s
import spatial_curve_polar_faces as f


def check():
    r,t,Z=s.symbols('r t Z');raw=f.rows('strong')
    V=f.residue('strong',raw,lambda p:p%f.y**7,4)
    pr=list(s.symbols(' '.join(f.profile_names)))
    A,m,k=pr[:3];h22=pr[9]
    pr[6]=-80*t**2+A*k-2*A*m
    pr[10]=pr[7]*(A*k-2*A*m+3*pr[6])
    vals=[1,t,2,2,4,12,0,0,0,0]+pr
    def ev(p,i):
        return s.factor(sum(s.Rational(str(c))*prod(v**int(k) for v,k in zip(vals,e) if k)
                            for e,c in p.to_dict().items() if int(e[0])==i))
    assert not ev(raw[0],0) and not ev(raw[1],0)
    h22sol=s.solve(ev(V,6),h22)[0]
    def radial(p,i,q):
        angular=sum(ev(p.derivative(2+k),i)*prod(h-q for h in range(1,k+1)) for k in range(4))
        return s.factor((q*angular+t*ev(p.derivative(1),i)).subs(h22,h22sol))
    def strain(p,i,q):
        return s.factor(sum(ev(p.derivative(6+k),i)*prod(h-q for h in range(1,k+1)) for k in range(4)))
    d=radial(raw[0],0,r);v=radial(V,6,r)
    F=strain(raw[1],0,r)
    assert not strain(raw[0],0,r) and not strain(V,6,r) and not radial(raw[1],0,r)
    A0=s.cancel(d/(-(r+2))).subs(t**2,Z)
    B0=s.cancel(v/(-32768*t**10)).subs(t**2,Z)
    Q4=19*r**4-63*r**3-170*r**2+438*r+760
    assert s.cancel(s.resultant(A0,B0,Z)/(1024*r*(r+3)*Q4))==1
    assert s.Poly(Q4,r).is_irreducible
    Zr=(r*r-29)/(16*(r-8)*(2*r*r-11*r+2))
    assert s.factor(F.subs(t**2,Zr))==0
    assert s.gcd(s.fraction(Zr)[0],s.fraction(Zr)[1])==1
    idx=[prod(q-r for q in range(1,j+1)) for j in range(4)]
    def square(p,i):
        return s.factor(sum(ev(p.derivative(6+j).derivative(6+k),i)*idx[j]*idx[k]/(2 if j==k else 1)
                            for j in range(4) for k in range(j,4)).subs(h22,h22sol))
    cross=s.factor(radial(raw[0],0,2*r)*square(V,6)-radial(V,6,2*r)*square(raw[0],0))
    cross=s.factor(cross.subs(t**2,Zr))
    P=8*r**9+154*r**8-3822*r**7+18653*r**6+21671*r**5-343731*r**4+657985*r**3-26885*r**2-695046*r+352785
    assert s.cancel(cross*(r-8)**7*(2*r*r-11*r+2)**7/
                    ((r+1)*(2*r+3)*(r*r-29)**5*P))==-2
    assert s.Poly(P,r).is_irreducible
    zhalf=s.factor(Zr.subs(r,s.Rational(1,2)))
    assert zhalf==-s.Rational(23,288)
    print('radial resultant',s.factor(s.resultant(A0,B0,Z)))
    print('angular cubic',F,'squared resonance',P,'irreducible',s.Poly(P,r).is_irreducible)
    print('first weak resonance',zhalf,'other roots',s.factor(F.subs(t**2,zhalf)),flush=True)


if __name__=='__main__':
    check()
