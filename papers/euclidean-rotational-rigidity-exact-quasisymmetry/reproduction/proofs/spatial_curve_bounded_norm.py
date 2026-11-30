"""Bound the meromorphic strain norm on every z=infinity place of a phase curve."""
from collections import defaultdict
from functools import lru_cache
from fractions import Fraction
from math import factorial

from flint import fmpq, fmpq_mpoly_ctx
import sympy as sp

from spatial_curve_infinity import face
from spatial_homogeneous_certificate import build_system
from spatial_vertical_transport import characteristic_rows, profile_names


def projective_centers():
    field, constraints = build_system(0)
    W,L,S,O,Y = sp.symbols('W L s o Y')
    def evaluate(poly,images):
        return sp.Integer(0)+sum(sp.Rational(str(v))*sp.prod(x**int(n) for x,n in zip(images,e) if n)
                                 for e,v in poly.to_dict().items())
    # A nonzero null strain scaled by i*z, so Z=-i and M=i*L.
    speed=2*(W-L)
    rho=speed*S/2
    omega=-sp.I*(rho-speed)
    images=[-sp.I,W,L,sp.I*L,rho,omega,Y,0,0,0,0]
    y=sp.solve(evaluate(field[5],images)-speed*omega,Y)[0]
    equations=[evaluate(field[j],images)-speed*images[j] for j in (1,2,3,4)]
    equations += [evaluate(field[6],images)-2*speed*Y, evaluate(constraints[0],images)]
    equations=[sp.expand(v.subs(Y,y)) for v in equations]
    for w0, target in [(-1,S*(L+1)*(S+1)),(2*L+1,(L+1)**3)]:
        basis=sp.groebner([v.subs(W,w0) for v in equations],S,L,extension=sp.I)
        assert sp.expand(basis.reduce(target)[1])==0
    # Both normalized strains vanish, with Z=1 and W=P=i.
    images=[1,sp.I,0,0,sp.I*S,O,Y,0,0,0,0]
    equations=[evaluate(field[j],images)-2*sp.I*images[j] for j in (4,5)]
    equations += [evaluate(field[6],images)-4*sp.I*Y,evaluate(constraints[0],images)]
    basis=sp.groebner(equations,Y,O,S,extension=sp.I)
    assert basis.reduce(S*(S+1))[1]==0


jet_ring=fmpq_mpoly_ctx.get(('z','iz',*('p'+str(j) for j in range(4)),
                             *('h'+str(j) for j in range(5)),'sigma',*profile_names))
z,iz,*variables=jet_ring.gens()
ps,hs=variables[:4],variables[4:9]
sigma,parameters=variables[9],variables[10:]
zero=jet_ring.constant(0)


def jet_reduce(poly):
    return (poly%(sigma*sigma+1))%(z*iz-1)


def arclength(poly):
    rates=(2*z*ps[0],-2*iz*ps[0],*ps[1:],zero,*hs[1:],zero)
    return jet_reduce(sum((poly.derivative(j)*v for j,v in enumerate(rates) if v),zero))


def jets(poly):
    out=[poly]
    for _ in range(3):
        out.append(arclength(out[-1]))
    return out


@lru_cache(None)
def riccati_rows():
    H=hs[0]
    n=-sigma*iz*(hs[1]-H**2-parameters[profile_names.index('A')])/2
    M=z-sigma*(H-ps[0]-n)
    images=(z,iz,sigma*z+H,*jets(M),*jets(n),sigma,*parameters)
    return [jet_reduce(v.compose(*images)) for v in characteristic_rows()[:2]]


def derivative_bounds():
    """Compare all Newton weights on the three open cones in (g,k)."""
    d,_=riccati_rows()
    def weight(key,g,k):return key[0]+key[1]*g+key[2]*k
    for shift,point,vertices,rays,expected in [
        (False,(0,Fraction(1,2)),[(0,0),(1,1)],[(-1,0)],(1,0,3)),
        (False,(Fraction(1,2),Fraction(1,4)),[(0,0),(1,0),(1,1)],[],(1,2,1)),
        (True,(Fraction(1,2),Fraction(-1,4)),[(0,0),(1,0),(1,-1)],[],(1,2,1))
    ]:
        groups=defaultdict(list)
        for e,v in d.to_dict().items():
            zp=int(e[0]-e[1])
            gpower=sum((j+1)*int(a) for j,a in enumerate(e[2:6]))+sum(j*int(a) for j,a in enumerate(e[6:11]))
            for j in (range(int(e[6])+1) if shift else (int(e[6]),)):
                groups[zp,gpower,j+sum(map(int,e[7:11]))].append((e,j,v))
        active=face(groups,weight,point,vertices,rays)
        assert active==[expected] and len(groups[expected])==1
        e,j,coeff=groups[expected][0]
        assert j==e[6] and coeff in (8,24)
        assert jet_ring.from_dict({e:coeff})==(8*sigma*z*hs[0]**3 if expected==(1,0,3) else 24*sigma*z*hs[2])


ring=fmpq_mpoly_ctx.get(('q','t','i',*('r'+str(j) for j in range(1,7)),
                         *('h'+str(j) for j in range(7)),*profile_names))
q,t,sg,*variables=ring.gens()
rs,hh=variables[:6],variables[6:13]
r=rs[0]
unit,empty=ring.constant(1),ring.constant(0)


def red(poly):return poly%(sg*sg+1)


def coefficient(poly,index,power):
    return ring.from_dict({(*e[:index],0,*e[index+1:]):v for e,v in poly.to_dict().items() if e[index]==power})


def scaled():
    """Express D/(z p^3) and F/(z p^4) in (q,t) and normalized jets."""
    result=[]
    for raw,height in zip(riccati_rows(),(4,5)):
        terms=defaultdict(fmpq)
        for e,v in raw.to_dict().items():
            zp=int(e[0]-e[1])
            total=sum((j+1)*int(a) for j,a in enumerate(e[2:6]))+sum((j+1)*int(a) for j,a in enumerate(e[6:11]))
            terms[1-zp,height-zp-total,e[11],*e[3:6],0,0,0,*e[6:11],0,0,*e[12:]]+=v
        terms={tuple(map(int,k)):v for k,v in terms.items() if v}
        assert all(e[0]>=0 and e[1]>=0 for e in terms)
        result.append(ring.from_dict(terms))
    return result


def delta(poly):
    rates=[q*(r-2),-t*r,empty]
    rates.extend(rs[j+1]-(j+2)*r*rs[j] for j in range(5))
    rates.append(empty)
    rates.extend(hh[j+1]-(j+1)*r*hh[j] for j in range(6))
    return red(sum((poly.derivative(j)*v for j,v in enumerate(rates) if v),empty))


def reduce_high(row,divisors):
    """Eliminate the highest H jets with triangular unit pivots."""
    quotients=[]
    for j,divisor in reversed(list(enumerate(divisors))):
        axis=11+j
        assert divisor.derivative(axis)==24*sg
        quotient=empty
        while row and row.degrees()[axis]>0:
            exponent=int(row.degrees()[axis])
            term=red(-sg*coefficient(row,axis,exponent)*hh[2+j]**(exponent-1)/24)
            row=red(row-term*divisor)
            quotient+=term
        quotients.append(quotient)
    return row,list(reversed(quotients))


def sublinear_pole():
    D,F=scaled()
    derivatives=[D,delta(D)]
    derivatives.append(delta(derivatives[-1]))
    base=[coefficient(v,0,0) for v in derivatives]
    h0,h1,h2=hh[:3]
    assert not red(coefficient(base[0],1,0)-8*sg*(h0**3-7*h0*h1+3*h2))
    left,beta=reduce_high(coefficient(F,0,0),base[:2])
    assert not left
    p=coefficient(F,0,1)-sum((a*coefficient(v,0,1) for a,v in zip(beta,derivatives)),empty)
    normal,_=reduce_high(red(p),base)
    H,J=hh[:2]
    assert not red(coefficient(normal,1,0)+8*sg*H*(H*H-J)*(H*H-93*J)/3)
    # Pure Riccati jets are a solution modulo t^2 for arbitrary q and r_j.
    pure=list(ring.gens())
    for j in range(1,7):
        pure[9+j]=factorial(j)*H**(j+1)
    for poly in [F,*derivatives]:
        assert not red((poly%t**2).compose(*pure))


if __name__=='__main__':
    projective_centers()
    derivative_bounds()
    sublinear_pole()
    print('Verified the finite-ratio equilibria, the three pole faces and the divided characteristic equation.')
