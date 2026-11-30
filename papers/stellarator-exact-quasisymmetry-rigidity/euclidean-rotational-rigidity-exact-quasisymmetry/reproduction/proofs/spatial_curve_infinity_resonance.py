"""Resolve the two characteristic balances where a phase variable outgrows z."""
from collections import defaultdict
from functools import lru_cache
from math import comb

from flint import fmpq, fmpq_mpoly_ctx
import sympy as sp

from spatial_curve_infinity import derivative_jets, specialize
from spatial_curve_infinity import alpha as g, gamma as r, a, b, c as C, sigma, one, zero, profile, reduced
from spatial_vertical_transport import characteristic_rows, profile_names


def fast_curvature():
    # H=w-sigma*z and n=L-sigma*M. At M~C*z^g, X acts
    # to leading order by -2*sigma*C*z^g times the Euler derivation.
    jet_m = derivative_jets([(C,g)],-2*sigma*C,g)
    jet_n = derivative_jets([(a,r)],-2*sigma*C,g)
    values = (one,one,b,*jet_m,*jet_n,sigma,*profile)
    f = 6*g**3-g**2*r+g**2-4*g*r**2+8*g*r+2*g-r**3+3*r**2+2*r
    predicted = [(-2*g*C**2,64*sigma*a*(g+r)*(2*g+r+1)*C**3),
                 (-4*C**3*(2*g**2+5*g-2),128*sigma*a*C**4*f)]
    for raw,j0,(pure,linear) in zip(characteristic_rows()[:2],(2,3),predicted):
        ctx = raw.context()
        z,iz,H,*_ = ctx.gens()
        images = list(ctx.gens())
        s = images[11]
        images[2] = s*z+H
        row = (raw.compose(*images) % (s*s+1)) % (z*iz-1)
        groups = defaultdict(dict)
        for e,coefficient in row.to_dict().items():
            zz,h = int(e[0]-e[1]),int(e[2])
            j = sum((1+k)*int(e[3+k])+k*int(e[7+k]) for k in range(4))
            n = sum(map(int,e[7:11]))
            groups[zz,j,n,h][e] = coefficient
            if n==0:
                assert j<=j0 and zz+j<=j0-1
                if j==j0 and zz==-1:
                    assert h==0
            else:
                assert j+n<=j0+2 and zz+j+n<=j0+2
                if n==1 and zz==0 and j==j0+1:
                    assert h==0
            if n+h:
                assert j+n<=j0+2 and zz+h+j+n<=j0+2
                if n+h==1 and zz+h==0 and j-h==j0+1:
                    assert n==1 and h==0
        for key,value in [((-1,j0,0,0),pure),((0,j0+1,1,0),linear)]:
            assert reduced(ctx.from_dict(groups[key]).compose(*values)) == value
    assert specialize(f,gamma=-g)==4*g*g*(g-1)
    assert specialize(f,gamma=-g-1)+(2*g**2+5*g-2)==2*g*(2*g-1)*(g-1)


ring = fmpq_mpoly_ctx.get(('q','t','i',*('m'+str(j) for j in range(4)),*('n'+str(j) for j in range(4)),*profile_names))
q,t,sg,*variables = ring.gens()
ms,ns,parameters = variables[:4],variables[4:8],variables[8:]
unit,empty = ring.constant(1),ring.constant(0)


def cut(poly):
    return (poly % (q**3)) % (sg*sg+1)


@lru_cache(None)
def corner_rows():
    """Normalize D,F*,T by y^2*z, y^3*z, y^6*z^2 respectively, y=1/H=q*t."""
    d,f,third = characteristic_rows()
    z,iz,w,*_ = d.context().gens()
    f = (f+5*iz*w*w*d/3) % (z*iz-1)
    result = []
    for raw, yscale, tscale in zip((d,f,third),(2,3,6),(-1,-1,-2)):
        coefficients = defaultdict(fmpq)
        for powers,coefficient in raw.to_dict().items():
            e = tuple(map(int,powers))
            if any(e[12+profile_names.index(k)] for k in ('m','h03')):
                continue
            yexp = yscale-e[2]-sum((j+1)*k for j,k in enumerate(e[3:7]))+sum((1-j)*k for j,k in enumerate(e[7:11]))
            texp = tscale+yexp-e[0]+e[1]+sum(e[7:11])
            # w=(1+sigma*q)/y. First combine all terms, even at negative exponents.
            for j in range(e[2]+1):
                power = e[11]+j
                key = (yexp+j,texp,power%2,*e[3:11],*e[12:])
                coefficients[key] += coefficient*comb(e[2],j)*(-1)**(power//2)
        terms = {key:v for key,v in coefficients.items() if v}
        assert all(e[0]>=0 and e[1]>=0 for e in terms)
        result.append(cut(ring.from_dict(terms)))
    return result


def coefficient(poly,index,power):
    return ring.from_dict({(*e[:index],0,*e[index+1:]):v for e,v in poly.to_dict().items() if e[index]==power})


def at_center(row):
    return coefficient(coefficient(row,0,0),1,0)


def delta(row):
    u = unit+parameters[profile_names.index('A')]*q*q*t*t+2*sg*q**3*t**3*ns[0]
    G = unit-sg*ms[0]+sg*q-q*q*t**3*ns[0]
    rates = [(2*G-u)*q,-2*G*t,empty]
    rates += [ms[j+1]-(j+1)*u*ms[j] for j in range(3)]+[empty]
    rates += [ns[j+1]-((j-1)*u-2*G)*ns[j] for j in range(3)]+[empty]
    return cut(sum((row.derivative(j)*v for j,v in enumerate(rates) if v),empty))


def shear_corner():
    d,f,third = corner_rows()
    first = delta(d)
    a3,b3 = first.derivative(6),first.derivative(10)
    c3,d3 = f.derivative(6),f.derivative(10)
    v3,w3 = third.derivative(6),third.derivative(10)
    det = cut(a3*d3-b3*c3)
    p = cut(det*third-cut(v3*d3-w3*c3)*first-cut(a3*w3-b3*v3)*f)
    assert not p.derivative(6) and not p.derivative(10)
    pivot = d.derivative(9)
    assert not pivot.derivative(9)
    assert at_center(det)==512*sg*ms[0]*ns[0] and at_center(pivot)==-16*sg*ms[0]
    tail = cut(pivot*ns[2]-d)
    degree = int(p.degrees()[9])
    eq = empty
    for j in range(degree+1):
        eq = cut(eq+cut(coefficient(p,9,j)*cut(tail**j))*cut(pivot**(degree-j)))
    assert {(int(e[0]),int(e[1])) for e in eq.to_dict()} == {(2,0)}
    G,N,h = sp.symbols('G N h')
    m0 = -sp.I*(1-G)
    # No separate transverse parameter occurs here except h=2*A*k1-2*h12.
    params = sp.symbols(' '.join(profile_names))
    A,k1,h12 = [params[profile_names.index(k)] for k in ('A','k1','h12')]
    images = (0,0,sp.I,m0,m0,2*m0,6*m0,N,-(1+2*G)*N,2*G*(1+2*G)*N,
              2*G*(1-2*G)*(1+2*G)*N,*params)
    def at(row):
        expr = sum(sp.Rational(str(v))*sp.prod(x**int(n) for x,n in zip(images,e) if n) for e,v in row.to_dict().items())
        result = sp.factor(expr.subs(h12,A*k1-h/2))
        assert result.free_symbols <= {G,N,h}
        return result
    d0,f0,t0 = [at(at_center(d)),at(at_center(f)),at(coefficient(eq,0,2))]
    nstar = (8*G**2-16*G+5)/(256*G**3-384*G**2-384*G+512)
    hstar = (-88*G**2+116*G+59)/(16*G**2-8*G-32)
    mat,_ = sp.linear_eq_to_matrix([d0,f0],(N,h))
    assert sp.factor(mat.det()) == 128*sp.I*(G-1)**2*(2*G**2-G-4)
    force = {N:nstar,h:hstar}
    def zero_numerator(expr):
        numerator = sp.together(expr).as_numer_denom()[0]
        return sp.Poly(numerator,G,extension=sp.I).is_zero
    assert zero_numerator(d0.subs(force)) and zero_numerator(f0.subs(force))
    expected = -24*(G-1)*(2*G-1)*(8*G**2-16*G+5)*(32*G**3-216*G**2+378*G-185)/(2*G**2-G-4)**2
    assert zero_numerator(t0.subs(force)-expected)


if __name__=='__main__':
    fast_curvature()
    shear_corner()
    print('Verified both remaining resonances from the physical differential equations.')
