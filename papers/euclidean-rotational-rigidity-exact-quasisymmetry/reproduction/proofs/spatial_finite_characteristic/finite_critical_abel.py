"""Elliptic primitives required by critical shear, directly from the mixed field."""
from finite_mixed_coordinates import *
import sympy as S
def run():
    T=rr*(rr+2);g=T/(pp**2);mu=T*(pp**2-2*pp+2*T)/(pp**3);y=(1+rr)*g*(1+2*g)
    assert not adv(mu,0)
    F4=g*(4*g**3+8*g**2+(1+4*mu)*g+mu**2);assert not y**2-F4
    dg=adv(g,0);assert not dg+2*(1+rr)*g*(2*g+mu)/mu
    ell=(2*g+mu)/(1+2*g);assert not K+adv(ell,0)/ell
    assert not X-(rr+2)*(2*g+mu)/mu
    # σ²=-1. The A differential has coefficient -mu/2 times dg/y.
    assert not ell/dg+mu/(2*y)
    # 2/G=(σ/8)/x. Remove the common σ from the next differential.
    coeff2=ell**2/(8*X*dg);decomp=-mu**2/(16*(2*g+mu)**2)+mu**2*g*(1+2*g)/(16*(2*g+mu)**2*y)
    assert not coeff2-decomp
    a,z=S.symbols('a z');f=4*z**3+8*z**2+(1+4*a)*z+a**2
    assert S.factor(f.subs(z,-S.Rational(1,2)))==(a-1)**2
    assert S.factor(f.subs(z,-a/2))==-a*(a-1)**2/2
    assert f.subs({z:-S.Rational(2,3),a:S.Rational(13,12)})==-S.Rational(5,432)
    # Two resonant jets with nonzero h,n. xi is the leading coefficient of beta.
    xi=S.symbols('xi');g0=-a/2;g1=-a*(1-a)/4;p2=-g0*xi**2
    x1=(a-1)*xi;d=a*xi;sn=a*xi**2/4;b=(a-a**2/2)*xi**2
    k1=-xi;k2=(a-1)*xi**2/2
    assert not S.expand(d*d-x1*d-4*sn)
    assert not S.expand(b-2*sn+x1*d/2)
    assert not S.expand(k1+d-x1)
    assert not S.expand(k2-3*sn+3*b/2+x1*d/4+x1**2/2)
    assert not S.expand(a*p2+a*(1-a)*xi**2-b)
    print('first integral, elliptic quartic and the two shear differentials verified; separable or nodal for every mu outside 0 and 1',flush=True)
if __name__=='__main__':run()
