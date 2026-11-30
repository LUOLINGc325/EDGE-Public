"""Indicial equations when p/z equals the shear slope and the second strain has a nonzero limit."""
from math import comb
import sympy as sp

from spatial_curve_infinity_polar_time import (
    A, H, x, sigma, pjets, kjets, parameters, profile_names, ring, zero, one, reduce,
    physical_rows, coefficient, boundary, to_sympy,
)

# Pj are Euler derivatives of M, Kj of n=L-sigma M (or of its rescaling).
M, V = pjets[0], kjets[0]
Q = sigma + x*(H-sigma*M-V)


def strain_jets(initial, time_slope=Q):
    rates = [-2*time_slope*x, x*(A+H**2)+2*sigma*V, zero,
             *(-2*time_slope*v for v in pjets[1:]), zero, *(-2*time_slope*v for v in kjets[1:]), zero]
    chain = [initial]
    for j in range(3):
        f = chain[-1]
        derivative = sum((f.derivative(k)*v for k,v in enumerate(rates) if v),zero)
        chain.append(reduce(derivative+2*j*time_slope*f))
    return chain


def omit_defect(poly):
    return ring.from_dict({e:c for e,c in poly.to_dict().items() if not any(e[8:13])})


def center_chart(row,order):
    """Lowest possible coefficient after n=x**order V, including the Euler shift."""
    jets = [sum(comb(j,k)*order**(j-k)*kjets[k] for k in range(j+1)) for j in range(5)]
    result = zero
    for e,c in row.to_dict().items():
        if e[0]+order*sum(e[8:13]) != order:
            continue
        value = ring.from_dict({(0,*e[1:8],0,0,0,0,0,*e[13:]):c})
        for degree,jet in zip(e[8:13],jets):
            if degree:
                value *= jet**degree
        result += value
    return reduce(result)


def perturbation(row,start):
    # P1 is free in the output and represents the prospective exponent r.
    return sum((boundary(row.derivative(start+j))*pjets[1]**j for j in range(4)),zero)


def verify():
    data = physical_rows(strain_jets(M),strain_jets(V),0,0)
    for row in data:
        assert not omit_defect(coefficient(row,0)) and not omit_defect(coefficient(row,1))
    r = sp.Symbol("r")
    B,Vs,ex = sp.symbols("P0 K0 P1")
    I = sp.I
    low = [to_sympy(perturbation(coefficient(row,0),8)).subs({Vs:0,ex:r}) for row in data]
    leading = [32*I*B*(r-1)*(2*r+1), -64*I*B*(r-4)*(r-1)*(2*r-5),
               -256*I*B*(r-3)*(r-1)*(5*r-11)]
    assert all(not sp.expand(a-b) for a,b in zip(low,leading))
    assert sp.Poly(sp.gcd_list([v/B for v in leading]),r).monic().as_expr() == r-1

    pairs = ((0,1),(0,2),(1,2))
    front = [center_chart(row,1) for row in data]
    assert all(not boundary(row) for row in front)
    mat = sp.Matrix([[to_sympy(perturbation(row,j)).subs(ex,r) for j in (3,8)] for row in front])
    unit = 8192*Vs*B*r**2*(r+1)
    residuals = (2*r**2-4*r+3, 2*(r-2)*(5*r-6), 4*(r-2)*(r-1)*(5*r-6))
    assert all(not sp.expand(mat[[i,j],:].det()-unit*q) for (i,j),q in zip(pairs,residuals))
    assert sp.gcd_list(residuals) == 1

    front = [center_chart(row,2) for row in data]
    pr = dict(zip(profile_names,parameters))
    m,k,h3,h12 = (pr[n] for n in ("m","k1","h03","h12"))
    hvalue = A*k-2*A*m+3*H*h3-sigma*H*m*m+4*sigma*V+17*one/8
    args = list(ring.gens())
    args[13+profile_names.index("h12")] = hvalue
    assert boundary(front[1]) == 32*M*(h12-hvalue)
    assert boundary(front[2]) == 2*boundary(front[1])
    raw = [[reduce(perturbation(row,j).compose(*args)) for j in (3,8)] for row in front]
    for columns in raw:
        for entry in columns:
            assert all(set(i for i,d in enumerate(e) if d) <= {2,3,4,8} for e in entry.to_dict())
    mat = sp.Matrix([[to_sympy(q).subs(ex,r) for q in columns] for columns in raw])
    a = 64*Vs*(r**3+r**2-2*r+1)+I*(2*r*r+1)
    b = 32*Vs*(3*r*r+4*r-2)+I*(5*r-1)
    c = 32*Vs*(7*r*r-6*r+2)+I*(5*r-1)
    unit = 256*B*(r+1)**2
    residuals = (a,2*(r-1)*b,4*r*(r-1)*c)
    assert all(not sp.expand(mat[[i,j],:].det()-unit*q) for (i,j),q in zip(pairs,residuals))
    assert sp.expand(c-b-64*Vs*(2*r-1)*(r-2)) == 0
    for index,center in ((sp.Rational(1,2),-I/16),(1,-3*I/64),(2,-I/64)):
        assert sp.solve(a.subs(r,index),Vs) == [center]
        assert all(not q.subs({r:index,Vs:center}) for q in residuals)
    print("At nonzero limiting M the sole possible fractional index is 1/2 "
          "at n/x^2=-sigma/16. The ramification index is at most two.")


if __name__ == "__main__":
    verify()
