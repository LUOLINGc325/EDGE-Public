"""Remove the (2/7,1/7) zero-fiber balance using three original curl equations."""
from collections import defaultdict
from functools import lru_cache
from math import factorial

from flint import fmpq, fmpq_mpoly_ctx
import sympy as sp

from spatial_curve_zero_norm import profile_names, sources
from spatial_contact_certificate import torsion_index

jet=fmpq_mpoly_ctx.get(('x','W',*('l'+str(j) for j in range(4)),
                        *('u'+str(j) for j in range(4)),*profile_names))
x,W,*variables=jet.gens()
ls,us=variables[:4],variables[4:8]
empty=jet.constant(0)


def coefficient(poly,index,n):
    return jet.from_dict({(*e[:index],0,*e[index+1:]):v for e,v in poly.to_dict().items() if e[index]==n})


def order(poly):
    return min(int(e[0]) for e in poly.to_dict())


def physical_rows():
    """Scale z=x^7, w=x^2 W, X^j L=x^(1+j) l_j, X^j M=x^(-4+j) u_j."""
    raw=sources(degenerate=True)
    out=[]
    def power(key):
        z,w,l,m,j=key
        return 7*z+2*w+l-4*m+j
    for (_,groups),minimum in zip((raw[0],raw[2],raw[3]),(-6,-9,-8)):
        assert min(map(power,groups))==minimum
        terms=defaultdict(fmpq)
        for key,group in groups.items():
            for e,v in group.items():
                image=(power(key)-minimum,e[2],*e[3:7],*e[torsion_index:torsion_index+4],*e[9:torsion_index])
                terms[image]+=v
        out.append(jet.from_dict(terms))
    return out


def delta(poly):
    speed=2*(x*W-ls[0])/7
    rates=[speed*x,x*W*W-x**11+2*us[0]-2*speed*W]
    rates.extend(ls[j+1]-(1+j)*speed*ls[j] for j in range(3))
    rates.append(empty)
    rates.extend(us[j+1]+(4-j)*speed*us[j] for j in range(3))
    rates.append(empty)
    return sum((poly.derivative(j)*v for j,v in enumerate(rates) if v),empty)


def terminal_row(D,F,T):
    """Eliminate the two third derivatives, followed by the second derivative of M."""
    pivot=D.derivative(8)
    first=delta(D)
    a,b=first.derivative(5),first.derivative(9)
    c,d=F.derivative(5),F.derivative(9)
    v,w=T.derivative(5),T.derivative(9)
    det=a*d-b*c
    assert order(pivot)==0 and order(det)==9 and coefficient(det,0,9)==-256*us[0]**2
    row=det*T-(v*d-w*c)*first-(a*w-b*v)*F
    assert not row.derivative(5) and not row.derivative(9) and not pivot.derivative(8)
    n=int(row.degrees()[8])
    tail=pivot*us[2]-D
    terminal=sum((coefficient(row,8,j)*tail**j*pivot**(n-j) for j in range(n+1)),empty)
    assert order(terminal)==10
    return terminal/x**10


H40=fmpq(-47119140625,131736761856)


def relative_matrices(r):
    return (-390625*r*(r-8)*(r+2),-781250*r*(r-12),
            -15625*(21*r**3-608*r**2+2400*r+12600),-31250*(21*r**2-440*r+2100))


def indicial(D,F,T):
    b,c=sp.symbols('b c',nonzero=True)
    r,u,v=sp.symbols('r u v')
    k=2*c/7
    params=sp.symbols(' '.join(profile_names))
    base=(0,b,*[-c*factorial(j)*k**j for j in range(4)],
          *[k*b*sp.rf(-4,j)*k**j for j in range(4)],*params)
    h40=params[profile_names.index('h40')]
    def evaluate(poly):
        return sp.factor(sum(sp.Rational(str(z))*sp.prod(a**int(i) for a,i in zip(base,e) if i)
                             for e,z in poly.to_dict().items()))
    cstar=-sp.Rational(25,24)/b**3
    assert not evaluate(coefficient(D,0,0))
    assert sp.factor(evaluate(coefficient(F,0,0))+32*b*c**3*(24*b**3*c+25)/343)==0
    center=sp.factor(evaluate(coefficient(T,0,0)).subs(c,cstar))
    assert sp.solve(center,h40)==[sp.Rational(str(H40))/b**14]
    def vary(mu,f,df):
        out=[]
        for j in range(4):
            out.append(df)
            df=k*((mu+j+r)*df+(mu+j)*v*f)
            f=k*(mu+j)*f
        return out
    variation=(0,b*u,*vary(1,-c,-c*v),*vary(-4,k*b,k*b*((r+2)*u/2+v)),*([0]*len(params)))
    matrix=[]
    for row,scale in ((D,6223392*b**10),(F,24893568*b**8)):
        row=coefficient(row,0,0)
        expr=sum(evaluate(row.derivative(j))*dv for j,dv in enumerate(variation) if dv!=0)
        matrix.extend(sp.factor(scale*expr.diff(z).subs(c,cstar)) for z in (u,v))
    assert all(sp.expand(left-right)==0 for left,right in zip(matrix,relative_matrices(r)))
    a1,b1,a2,b2=matrix
    det=sp.factor(a1*b2-a2*b1)
    assert sp.simplify(det/(r*(21*r**3-378*r**2+760*r+8400))).is_number
    assert det!=0


coeffs=fmpq_mpoly_ctx.get(('b','ib',*profile_names))
b,ib,*parameters=coeffs.gens()
one,zero=coeffs.constant(1),coeffs.constant(0)
relation=b*ib-1
c=-25*ib**3/24
parameters[profile_names.index('A')]=parameters[profile_names.index('h30')]=zero
parameters[profile_names.index('h40')]=H40*ib**14


def red(poly):
    return poly%relation


def product(a,b):
    return [red(sum((a[j]*b[k-j] for j in range(k+1) if a[j] and b[k-j]),zero)) for k in range(len(a))]


def jets(values,weight,P):
    out=[values]
    for j in range(3):
        values=product(P,[fmpq(2*(weight+j+i),7)*v for i,v in enumerate(values)])
        out.append(values)
    return out


def images(W,P):
    L=[(W[j-1] if j else zero)-v for j,v in enumerate(P)]
    M=product(P,[(2+j)*w/7 for j,w in enumerate(W)])
    square=product(W,W)
    # x^4 M=P(2+E)W/7-x W^2/2+x^11/2. Only degrees <=2 enter here.
    M=[M[j]-(square[j-1]/2 if j else zero) for j in range(len(M))]
    return [W,*jets(L,1,P),*jets(M,-4,P)]


def series_row(poly):
    terms=defaultdict(lambda:zero)
    for e,co in poly.to_dict().items():
        if e[0]>2:
            continue
        item=coeffs.constant(co)
        for j,n in enumerate(e[10:]):
            if n:
                item=red(item*parameters[j]**int(n))
        terms[tuple(map(int,e[:10]))]+=item
    return {k:red(v) for k,v in terms.items() if v}


def series_coefficient(row,values,n):
    @lru_cache(None)
    def monomial(key,k):
        if not any(key):
            return one if k==0 else zero
        j=next(i for i,e in enumerate(key) if e)
        rest=(*key[:j],key[j]-1,*key[j+1:])
        return red(sum((values[j][i]*monomial(rest,k-i) for i in range(k+1) if values[j][i]),zero))
    return red(sum((v*monomial(key[1:],n-key[0]) for key,v in row.items() if key[0]<=n),zero))


def incompatibility(D,F,T):
    W,P=[b],[c]
    d,f,term=map(series_row,(D,F,T))
    h=parameters[profile_names.index('h12')]
    first=2400*h-163399363
    second=181440000*h**2+3880882035600*h-3540543723952939
    for n,expected,power in ((1,first,18),(2,second,14)):
        W.append(zero)
        P.append(zero)
        values=images(W,P)
        e1=red(series_coefficient(d,values,n)*b**10)
        e2=red(series_coefficient(f,values,n)*b**8)
        a1,b1,a2,b2=relative_matrices(n)
        a1,b1=fmpq(a1,6223392),fmpq(b1,6223392)
        a2,b2=fmpq(a2,24893568),fmpq(b2,24893568)
        det=a1*b2-a2*b1
        W[n]=red(b*(b1*e2-b2*e1)/det)
        P[n]=red(c*(a2*e1-a1*e2)/det)
        values=images(W,P)
        assert not series_coefficient(d,values,n) and not series_coefficient(f,values,n)
        quotient,remainder=divmod(red(series_coefficient(term,values,n)*b**power),expected)
        assert not remainder and quotient and max(quotient.degrees())==0
    assert first.gcd(second)==one


if __name__=='__main__':
    D,F,T=physical_rows()
    T=terminal_row(D,F,T)
    indicial(D,F,T)
    incompatibility(D,F,T)
    print('Verified the absence of a seventh-order branch using two coprime curl coefficients.')
