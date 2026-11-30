"""Eliminate w'' from the spatial curl for constant curvature and arbitrary torsion."""
from math import factorial, prod

from flint import fmpq, fmpq_mpoly_ctx
import sympy as sp

from orthogonal_axis_certificate import Disk, physical_curl_rows


labels = ("a","ia",*[f"w{j}" for j in range(8)],*"A m k1 k2 P2 h30 h12 h03 h40 h22 h13 h04".split())
ring = fmpq_mpoly_ctx.get(labels)
a,ia,*data = ring.gens()
jets = data[:8]
w,y,b = jets[:3]
A,m,k1,k2,P2,h30,h12,h03,h40,h22,h13,h04 = data[8:]
zero,one = ring.constant(0),ring.constant(1)
relation = a*ia-1


def red(f):
    return f % relation


def ds(f):
    return red(sum((v*f.derivative(2+j) for j,v in enumerate(jets[1:])),zero))


class ConstantCurvatureSection(Disk):
    degree_limit = 4
    coefficient_zero = zero
    simplify = staticmethod(red)

    @staticmethod
    def coefficient(value):
        return ring.constant(value) if isinstance(value,(int,fmpq)) else value

    def axis(self):
        return type(self)({k:d for k,f in self.items() if (d:=ds(f))})


def physical_rows():
    twist = m+(A+a**4+w*w-y)*ia**2/2
    profiles = (A,zero,one,m,k1,k2,P2,h30,zero,h12,h03,h40,zero,h22,h13,h04)
    return physical_curl_rows(ConstantCurvatureSection,profiles,(ia/2,zero,twist),
                              (a,zero,ia),a*a,first_height=w*ia)


def verify_resultant(rows):
    D,V,U = rows
    L = 4*(A+w*w-a**4-y)
    assert not red(D.derivative(5)-L*ia**4)
    assert D.derivative(4).derivative(4) == -8*ia**4
    numerator = red(-a**4*D.subs({"w3":0}))

    def transport(poly):
        return y*poly.derivative(2)+b*poly.derivative(3)

    numbers = [numerator]
    for j in range(1,3):
        f = numbers[-1]
        numbers.append(red(L*transport(f)+numerator*f.derivative(4)-j*transport(L)*f))
    E = red(V-ia**2*ds(ds(D))/3)
    J = red(U+w*ia**2*ds(ds(ds(D)))/3+w*ds(E))

    def cleared(row,power):
        groups = {}
        for key,c in row.to_dict().items():
            indices = key[5:8]
            assert not any(key[8:10])
            assert sum((j+1)*e for j,e in enumerate(indices)) <= power
            rest = key[:5]+(0,0,0)+key[8:]
            groups.setdefault(indices,{})[rest] = c
        return red(sum((ring.from_dict(terms)*L**(power-sum((j+1)*e for j,e in enumerate(key)))*
                        prod(f**e for f,e in zip(numbers,key) if e) for key,terms in groups.items()),zero))

    degrees = ((10,9,4,1),(16,13,10,5,2))
    heads = ((64*A*ia**6+424*ia**2,208*ia**6,1600*ia**2,384*ia**2),
             (288*ia**6,2624*ia**6,-2048*ia**6,1536*ia**2,-2048*ia**2))
    for row,power,bounds,expected in zip((E,J),(2,3),degrees,heads):
        full = cleared(row,power)
        assert max(key[4] for key in full.to_dict()) == len(bounds)-1
        result = full.subs({"w1":0})
        found = [{} for _ in bounds]
        for key,c in result.to_dict().items():
            wp,bp = key[2],key[4]
            assert bp<len(bounds) and wp<=bounds[bp]
            if wp == bounds[bp]:
                found[bp][key[:2]+(0,0,0)+key[5:]] = c
        assert all(ring.from_dict(group)==q for group,q in zip(found,expected))
    assert 13*4+18*3-4*3*4-2 == 56


def verify_pole_balance(rows):
    lam,d = sp.symbols("lambda d")
    equations = []
    for row,degree,power in zip(rows[:2],(6,8),(2,3)):
        values = {}
        for key,c in row.to_dict().items():
            jet = key[2:10]
            order = sum(j*n for j,n in enumerate(jet))
            weight = sum(jet)+order
            assert weight <= degree
            if not equations:
                assert order <= 4
            if weight == degree:
                assert key[0]-key[1] == -2*power and not any(key[10:])
                values[jet] = sp.Rational(str(c))
        at_two = sum(c*prod((factorial(j)*lam**j)**v for j,v in enumerate(jet) if v)
                     for jet,c in values.items())
        equations.append(sp.Poly(at_two,lam))
        if len(equations)==1:
            constant_weight = [key for key in values if not any(key[1:])]
            assert len(constant_weight)==1 and values[constant_weight[0]] == -1
            upper = sum(c*prod((lam**j*prod(1+k*(d-1) for k in range(j)))**v
                               for j,v in enumerate(jet) if v)
                        for jet,c in values.items() if sum(j*n for j,n in enumerate(jet))==4)
            assert not sp.expand(upper+4*lam**4*d*(3*d-1))
    assert not sp.expand(equations[0].gcd(equations[1]).monic().as_expr()-(lam-1)**2)


if __name__ == "__main__":
    rows = physical_rows()
    verify_resultant(rows)
    verify_pole_balance(rows)
    print("Constant curvature: degree-56 extremal resultant and all infinite shear balances verified.")
