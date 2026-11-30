"""Newton polygons for the strain norm at z=0 on an algebraic spatial phase curve."""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache

from planar_axis_certificate import ia, names, relation, w as physical_w
from spatial_contact_certificate import physical_strain_rows, torsion_index
from spatial_curve_infinity import (
    a, alpha, b, c, derivative_jets, evaluate, face, gamma, one,
    physical_exponents, profile, profile_names, sigma, specialize, zero,
)
from spatial_null_first_correction import equivalent_rows
from spatial_vertical_transport import characteristic_rows

half,quarter=Fraction(1,2),Fraction(1,4)
A=profile[profile_names.index('A')]


@lru_cache(None)
def sources(null=False,degenerate=False):
    """Use the physical first and third rows and two equivalent second rows."""
    if null:
        D,F,T=characteristic_rows()
        gen=D.context().gens()
        zinv,sh,M,prof_start=gen[1],gen[2],gen[3],12
        relation0=gen[0]*gen[1]-1
    else:
        D,F,T=equivalent_rows(physical_strain_rows())
        gen=D.context().gens()
        zinv,sh,M,prof_start=ia**2,physical_w,gen[torsion_index],9
        relation0=relation
    F=(F+5*zinv*(sh**2+gen[prof_start+profile_names.index('A')])*D/3)%relation0
    F2=(F-4*M*D)%relation0
    result=[]
    for row in (D,F,F2,T):
        groups=defaultdict(dict)
        for raw,co in (row%relation0).to_dict().items():
            e=tuple(map(int,raw))
            if degenerate and any(e[prof_start+profile_names.index(k)] for k in ('A','h30')):
                continue
            if null:
                group=(e[0]-e[1],e[2],sum(e[3:7]),sum(e[7:11]),
                       sum(j*(e[3+j]+e[7+j]) for j in range(4)))
            else:
                group=physical_exponents(e)
            groups[group][e]=co
        result.append((row.context(),groups))
    return result


def leading(src,weight,region,images,with_z=False):
    point,vertices,rays=region
    selected=face(src[1],weight,point,vertices,rays)
    return evaluate(src,selected,images,with_z)


def original_images(W,L,M):
    return (one,one,W,*L,zero,zero,*profile,*M,zero,zero,zero)


def primary(src,kind,region):
    def weight(k,s,t):
        zz,ww,ll,mm,j=k
        left=s if kind=='shear' else t
        right=2*s-1 if kind=='shear' else s+t-1
        return -(zz+ww*s+ll*left+mm*right+j*t)
    left=([(b,alpha)] if kind=='shear' else
          [(-c,gamma)] if kind=='curvature' else [(b,alpha),(-c,gamma)])
    right=([(-b*b/2,2*alpha-1)] if kind=='shear' else
           [(alpha*c*b,alpha+gamma-1)] if kind=='curvature' else
           [(alpha*c*b,alpha+gamma-1),(-b*b/2,2*alpha-1)])
    images=original_images(b,derivative_jets(left,2*c,gamma),derivative_jets(right,2*c,gamma))
    return leading(src,weight,region,images)


def primary_cones(degenerate):
    d,f,f2,_=sources(degenerate=degenerate)
    if degenerate:
        first=((Fraction(1,8),half),[(0,0),(quarter,quarter)],[(0,1)])
        second=((quarter,Fraction(1,8)),[(0,0),(half,0),(quarter,quarter)],[])
        diag=((Fraction(1,8),Fraction(1,8)),[(0,0),(quarter,quarter)],[])
    else:
        first=((-2,-1),[(0,0)],[(-1,-1),(0,1)])
        second=((-1,-2),[(0,0)],[(-1,-1),(0,-1)])
        diag=((-1,-1),[(0,0)],[(-1,-1)])
    assert primary(d,'shear',first)==-b**6
    assert primary(d,'curvature',second)==-64*alpha**2*(alpha+gamma-1)*(2*alpha+3*gamma-1)*b*b*c**4
    for src,mult,divisor in ((d,-1,b*b*(b-2*alpha)**2),(f,2,b**3*(b-2*alpha)**3)):
        k=22 if src is d else 35
        val=specialize(primary(src,'diagonal',diag),c=one,gamma=alpha)
        q=160*alpha**2-(46 if src is d else 77)*alpha*b-112*alpha+b*b+k*b+16
        assert val==mult*divisor*q
    if degenerate:
        def point(g):
            return (half*(1-3*g),g)
        seventh=Fraction(1,7)
        def along(mid,ends):
            value=primary(f2,'curvature',(point(mid),[point(v) for v in ends],[]))
            return specialize(value,alpha=(1-3*gamma)/2)
        assert along(seventh/2,(0,seventh))==b*c**3*(3*gamma-1)*(gamma-3)**2/2
        assert along(Fraction(6,35),(seventh,Fraction(1,5)))==4*(7*gamma+2)*(3*gamma-1)**3*c**4*b**4
        tied=specialize(along(seventh,(seventh,)),gamma=one/7)
        assert tied==-32*b*c**3*(24*b**3*c+25)/343


def shear_chart(src,region,*,null=False,minimum=False):
    def weight(k,lam,mu):
        zz,ww,ll,mm,j=k
        return (-1 if minimum else 1)*(zz*lam+ww+ll+mm*mu+j)
    d=1-alpha/2
    main=derivative_jets([(-sigma*d if null else d,one)],one,one)
    small=derivative_jets([(a,gamma)],one,one)
    images=(one,one,one,*main,*small,sigma,*profile) if null else original_images(one,main,small)
    return leading(src,weight,region,images,True)


def divergent_shear():
    d,f,_,_=sources()
    high=((-1,2),[(0,1),(0,2),(-2,1)],[(-2,1),(-1,1)])
    assert shear_chart(d,high)==-4*a*a*(4*gamma+1)*(alpha+2*gamma-2)
    line=((-2,2),[(0,1)],[(-2,1)])
    val=specialize(shear_chart(f,line),gamma=1-alpha/2)
    assert val==-4*a**3*(13*alpha-36)
    low=((-1,0),[(-2,1),(0,1)],[(0,-1)])
    assert shear_chart(d,low)==-5*alpha*(alpha-2)**2
    edge=((-1,1),[(-2,1),(0,1)],[])
    assert specialize(shear_chart(d,edge),gamma=one)==-20*alpha*(a*a+(1-alpha/2)**2)
    wedge=((-1,half),[(-2,1),(0,1),(0,-1)],[])
    assert shear_chart(sources(null=True)[0],wedge,null=True)==4*a*(2*gamma+3)*(alpha-2)*(alpha+gamma-1)


def bounded_shear(src,region,*,null=False):
    def weight(k,g,v):
        zz,ww,ll,mm,j=k
        return -zz+(ll+j)*g+mm*v
    if null:
        M=derivative_jets([(sigma*c,alpha)],-2*c,alpha)
        n=derivative_jets([(a,gamma)],-2*c,alpha)
        images=(one,one,b,*M,*n,sigma,*profile)
    else:
        L=derivative_jets([(-c,alpha)],-2*c,alpha)
        M=derivative_jets([(a,gamma)],-2*c,alpha)
        images=original_images(b,L,M)
    return leading(src,weight,region,images)


def fast_log_derivative():
    d=sources()[0]
    high=((half,Fraction(3,4)),[(0,half),(0,1),(half,half)],[(1,1)])
    assert bounded_shear(d,high)==-64*a*a*c*c*gamma*(alpha+2*gamma-1)
    low=((1,0),[(half,half)],[(1,1),(0,-1)])
    assert bounded_shear(d,low)==-64*c**4*alpha*(3*alpha-1)
    line=((1,1),[(half,half)],[(1,1)])
    assert specialize(bounded_shear(d,line),gamma=alpha)==-64*c*c*alpha*(3*alpha-1)*(a*a+c*c)
    d,f,_,_=sources(null=True)
    above=((1,half),[(half,half)],[(1,-1),(1,1)])
    below=((1,-1),[(half,half)],[(1,-1),(0,-1)])
    tied=((1,0),[(half,half)],[(1,-1)])
    assert bounded_shear(d,above,null=True)==64*a*c**3*(alpha+gamma)*(2*alpha+gamma-1)
    assert bounded_shear(d,below,null=True)==-2*c*c*alpha
    pp=[specialize(bounded_shear(src,tied,null=True),gamma=1-alpha) for src in (d,f)]
    assert pp[0]==2*c*c*alpha*(32*c*a-1)
    assert pp[0].resultant(pp[1],4)==-512*sigma*c**6*alpha**2*(alpha+1)*(2*alpha+1)


def finite_limits(src,region):
    def weight(k,g,v):return -k[0]+k[3]*v
    M=derivative_jets([(a,gamma)],-2*c,zero)
    return leading(src,weight,region,original_images(b,[b-c,zero,zero,zero],M))


def bounded_log_derivative():
    d,f,_,third=sources()
    line=((0,1),[(0,1)],[])
    q1,q2,q3=[specialize(finite_limits(src,line),gamma=one,a=-(b*b+A)/2) for src in (d,f,third)]
    assert q1==-(b*b+A)**2*(b*b+22*b*c+16*c*c+4*A)
    assert q2==2*(b*b+A)**3*(b*b+35*b*c+16*c*c+6*A)
    q3=q3/(-(b*b+A)**2/3)
    remainder=specialize(q3,c=one,A=-13*b/2) % (b*b-4*b+16)
    assert remainder==122904*b-125496 and (b*b-4*b+16).gcd(remainder)==1
    interval=((0,Fraction(3,4)),[(0,half),(0,1)],[])
    q1,q2=[specialize(finite_limits(src,interval),A=-b*b) for src in (d,f)]
    assert q1==-4*a*a*(4*gamma*c+3*b-2*c)*(8*gamma*c-b)
    q2=q2/(-16*a**3)
    assert specialize(q2,b=8*gamma*c)==-24*gamma**2*c*c
    assert specialize(q2,b=(2-4*gamma)*c/3)==-2*c*c*(2*gamma-1)*(47*gamma-4)/9


def vanishing_shear():
    primary_cones(True)
    d=sources(degenerate=True)[0]
    wedge=((6,Fraction(-7,2)),[(4,-2)],[(1,-1),(2,-1)])
    assert shear_chart(d,wedge,minimum=True)==-4*a*a*(4*gamma+1)*(alpha+2*gamma-2)


if __name__=='__main__':
    primary_cones(False)
    divergent_shear()
    fast_log_derivative()
    bounded_log_derivative()
    vanishing_shear()
    print('Verified every zero-fiber cone and the sole remaining seventh-order balance.')
