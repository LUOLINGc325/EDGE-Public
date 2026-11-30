"""Exact zero-fibre faces and the bounded-shear indicial matrix."""
from fractions import Fraction as F
from math import prod
import sympy as sp
from spatial_curve_zero_norm import (
    sources, bounded_shear, shear_chart, finite_limits, specialize,
    a,b,c,alpha,gamma,one,profile,profile_names,
)
from spatial_curve_infinity import Z,iZ
from spatial_contact_certificate import torsion_index

half=F(1,2)
A,m,k1,_,_,H,h,g,*_=profile
hstar=h-A*k1+2*A*m


def check():
    d,f,f2,T=sources()
    inside=((F(1,4),0),[(0,half),(half,half)],[(0,-1)])
    assert bounded_shear(d,inside)==-2*alpha*c*c
    top=((F(1,4),half),[(0,half),(half,half)],[])
    assert specialize(bounded_shear(f2,top),gamma=one/2)==-6*a*c*c*(alpha+3*one/2)
    tip=((half,half),[(half,half)],[])
    assert specialize(bounded_shear(f2,tip),alpha=one/2,gamma=one/2)==-12*a*c*c
    wall=((half,0),[(half,half)],[(0,-1)])
    assert specialize(bounded_shear(d,wall),alpha=one/2)==-c*c*(16*c*c+1)
    middle=((half,F(1,4)),[(half,0),(half,half)],[])
    v=specialize(bounded_shear(f2,middle),alpha=one/2)
    assert (v+4*a*c*c*gamma*(gamma+1)*(2*gamma+3))%(16*c*c+1)==0
    print('Bounded w and a p pole: g=1/2, c^2=-1/16, M bounded.',flush=True)

    # Quadratic leading term on the slow unbounded-shear cone. z ~ Z*w^lambda.
    cone=((-4,0),[(-2,1)],[(0,-1),(-2,1)])
    assert shear_chart(d,cone)==-iZ*(alpha-2*hstar+2)
    edge=((-4,2),[(-2,1)],[(-2,1)])
    x=specialize(shear_chart(d,edge),gamma=-alpha/2)
    y=specialize(shear_chart(f2,edge),gamma=-alpha/2)
    assert x==-((16*alpha-8)*a*a+iZ*(alpha-2*hstar+2))
    assert y==-a*((208*alpha-160)*a*a+iZ*(9*alpha**2-20*alpha-16*hstar+40))/4
    wall=((-2,0),[(-2,1)],[(0,-1)])
    assert specialize(shear_chart(d,wall),alpha=-2*one)==2*(iZ*hstar+80)
    tip=((-2,1),[(-2,1)],[])
    assert specialize(shear_chart(d,tip),alpha=-2*one,gamma=one)==2*(20*a*a+iZ*hstar+80)
    assert specialize(shear_chart(f2,tip),alpha=-2*one,gamma=one)==a*(144*a*a+4*iZ*hstar-29*iZ+576)
    print('Slow infinite shear: both edge residues and the lambda=-2 transition verified.',flush=True)

    # At a finite w,p limit, put b=w(0), c=p(0) and a^2=lim zJ.
    tip=((0,half),[(0,half)],[])
    def at(row):
        return specialize(finite_limits(row,tip),A=-b*b,gamma=one/2)
    d0=4*b**3*g-2*b*b*h+2*b*b+2*H
    assert at(d)==-3*(d0+b*c+4*b*(4*c-b)*a*a)
    assert at(f2)/(2*a)-at(d)==-(c-b)*(9*c-4*b+8*b*a*a)/2
    print('Finite w,p and zJ nonzero: the two branches in c/b verified.',flush=True)

    # Strong bounded-shear indicial matrix at a=sqrt(z).
    bb,mm,r,du,dv=sp.symbols('b M r du dv')
    ss=sp.I/4
    pars=sp.symbols(' '.join(profile_names))
    def polynomial(row):
        raw=row[1]
        ML,DL=[],[]
        for power,v0,v1 in ((-1,-ss,-du),(0,mm,dv)):
            for j in range(4):
                ML.append(v0);DL.append(v1)
                v1,v0=ss*(r+power-j)*v1+(power-j)*du*v0,ss*(power-j)*v0
        out=0
        for (zz,ww,ll,mn,j),terms in raw.items():
            if -2*zz+ll+j!=4:continue
            for powers,co in terms.items():
                e=tuple(map(int,powers))
                ex=e[3:7]+e[torsion_index:torsion_index+4]
                base=sp.Rational(str(co))*bb**ww*prod(y**k for y,k in zip(pars,e[9:torsion_index]) if k)
                for i,exp in enumerate(ex):
                    if exp:out+=base*exp*DL[i]*prod(t**(j-(k==i)) for k,(t,j) in enumerate(zip(ML,ex)))
        return sp.expand(out)
    D=polynomial(d);F2=polynomial(f2)
    print("initial D",sp.factor(D),"initial F2T",sp.factor(sp.diff(F2,dv)),flush=True)
    assert sp.expand(D-ss*(r-1)*(r-2)*du)==0
    assert sp.expand(sp.diff(F2,dv)+r*(r-2)*(r-3)/16)==0
    print('Strong bounded-shear positive indicial roots are 1,2,3.',flush=True)


if __name__=='__main__':check()
