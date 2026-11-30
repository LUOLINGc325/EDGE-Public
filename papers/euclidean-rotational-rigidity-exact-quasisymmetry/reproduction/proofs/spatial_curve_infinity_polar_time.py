"""Ramification at complex zero curvature with a nonzero limiting scaled time slope."""
from collections import defaultdict
from functools import lru_cache
from math import comb

from flint import fmpq_mpoly_ctx
import sympy as sp

from spatial_vertical_transport import characteristic_rows, profile_names


ring = fmpq_mpoly_ctx.get(("x","H","sigma",*(f"P{j}" for j in range(5)),
                           *(f"K{j}" for j in range(5)),*profile_names))
x, H, sigma, *coordinates = ring.gens()
pjets, kjets, parameters = coordinates[:5], coordinates[5:10], coordinates[10:]
A = parameters[profile_names.index("A")]
zero, one = ring.constant(0), ring.constant(1)


def reduce(poly):
    return poly % (sigma**2+1)


def coefficient(poly, order):
    return ring.from_dict({(0,*e[1:]):c for e,c in poly.to_dict().items() if e[0] == order})


def scaled_derivative(poly):
    """The Euler derivative multiplied by -2P, where P=xp."""
    P = pjets[0]
    rates = [-2*P*x, x*(A+H**2+2*sigma*kjets[0]), zero,
             *(-2*P*g for g in pjets[1:]), zero, *(-2*P*g for g in kjets[1:]), zero]
    return reduce(sum((poly.derivative(j)*v for j,v in enumerate(rates) if v),zero))


def strain_jets(first, initial_power):
    jets = [first]
    for j in range(3):
        jets.append(reduce(scaled_derivative(jets[-1])-2*pjets[0]*(initial_power-j)*jets[-1]))
    return jets


@lru_cache(None)
def rows():
    m = strain_jets(1+sigma*pjets[0]-sigma*x*H+sigma*x*x*kjets[0],-1)
    n = strain_jets(kjets[0],1)
    return physical_rows(m,n,-1,1)


def physical_rows(m,n,m_order,n_order):
    """Pull back the three physical rows using the indicated powers of x in M and n."""
    images = (*m,*n,sigma,*parameters)

    @lru_cache(None)
    def product(exponents):
        if not any(exponents):
            return one
        j = next(k for k,v in enumerate(exponents) if v)
        lower = (*exponents[:j],exponents[j]-1,*exponents[j+1:])
        return reduce(product(lower)*images[j])

    result = []
    for raw,height in zip(characteristic_rows(),(4,5,7)):
        groups = defaultdict(lambda:defaultdict(int))
        for e,c in raw.to_dict().items():
            zp,wp = e[0]-e[1],int(e[2])
            mj,nj = e[3:7],e[7:11]
            for j in range(wp+1):
                power = (height-zp-wp+j+sum((m_order-k)*v for k,v in enumerate(mj))
                         +sum((n_order-k)*v for k,v in enumerate(nj)))
                phase = e[11]+wp-j
                groups[power,j][*mj,*nj,phase%2,*e[12:]] += c*comb(wp,j)*(-1)**(phase//2)
        poly = zero
        for (power,j),group in groups.items():
            assert power >= 0
            poly += x**power*H**j*sum((c*product(e) for e,c in group.items() if c),zero)
        poly = reduce(poly)
        assert min(e[0] for e in poly.to_dict()) == 2
        result.append(poly // x**2)
    return result


def boundary(poly):
    return ring.from_dict({e:c for e,c in poly.to_dict().items() if not any(e[4:8]) and not any(e[9:13])})


def remove_norm_jets(poly):
    return ring.from_dict({e:c for e,c in poly.to_dict().items() if not any(e[8:13])})


def second_boundary(poly):
    """Coefficient at x=0 after K=xV, with each E^j K=x(E+1)^j V."""
    first = coefficient(poly,0)
    assert not remove_norm_jets(first)
    result = remove_norm_jets(coefficient(poly,1))
    for j in range(5):
        multiplier = remove_norm_jets(first.derivative(8+j))
        result += multiplier*sum(comb(j,k)*kjets[k] for k in range(j+1))
    return reduce(result)


def to_sympy(poly):
    return sp.sympify(str(poly).replace("^","**")).subs(sp.Symbol("sigma"),sp.I)


def index_row(poly, indices, exponent, first=0):
    return [sum(exponent**j*to_sympy(boundary(poly.derivative(index+j)))
                for j in range(first,5)) for index in indices]


def verify():
    data = rows()
    r,P,V,h12 = sp.symbols("r P0 K0 h12")
    I = sp.I
    first = sp.Matrix([index_row(coefficient(row,0),(3,8),r,first=1) for row in data])
    expected = 16384*I*V*P**5*r**2*(P-I)*(r-2)**2*(r-1)
    assert not sp.expand(first[:2,:].det()-expected)
    b0,b1 = first[0,1],first[1,1]
    assert not sp.expand(b0-32*P*r*(P-I)*(2*P*r-4*P+3*I))
    assert not sp.expand(b1-64*I*P**2*r*(P-I)*(r-2)*(2*P*r+8*P-15*I))
    chart = [second_boundary(row) for row in data]
    center = to_sympy(boundary(chart[0]))
    h12_value = sp.cancel(-center.subs(h12,0)/center.diff(h12))
    for row in chart:
        assert not sp.cancel(to_sympy(boundary(row)).subs(h12,h12_value))
    matrix = sp.Matrix([index_row(row,(3,8),r) for row in chart]).subs(h12,h12_value)
    a = 32*V*P*r*(r-1)-48*I*V-r+1
    b = (128*V*P**2-96*I*V*P)*(r+2)-6*P+3*I
    c = V*(768*P**3*r-1408*I*P**2*r-128*I*P**2-480*P*r-384*P)-24*P**2+42*I*P+15
    factors = (512*I*P**4*r*(P-I)*(r-1)*(r+1),
               512*P**4*r*(P-I)*(r-2)*(r-1)*(r+1),
               1024*P**5*r*(P-I)*(r-2)*(r-1)**2*(r+1))
    for pair,factor,residual in zip(((0,1),(0,2),(1,2)),factors,(a,b,c)):
        assert not sp.cancel(matrix[list(pair),:].det()-factor*residual)
    q,v = sp.symbols("q v")
    a,b,c = [eq.subs({P:I*q,V:-I*v}) for eq in (a,b,c)]
    common = 2*q*r-8*q+3
    residuals = ((-16*I)*(2*q*r-2*q+3),16*(2*q*r+10*q-15),
                 -192*I*q*(2*q-3)*(2*q-1))
    for (f,g),expected in zip(((a,b),(a,c),(b,c)),residuals):
        assert not sp.expand(sp.resultant(f,g,v)-common*expected)
    q_value = 3/(2*(4-r))
    v_value = (r-1)*(4-r)/(48*(r-2)*(r+2))
    assert all(not sp.cancel(eq.subs({q:q_value,v:v_value})) for eq in (a,b,c))
    print("Nonzero limiting norm has only integer indices 1 and 2.")
    print("At zero limiting norm K=O(1/z). Any nonintegral index fixes both P and lim zK.")


if __name__ == "__main__":
    verify()
