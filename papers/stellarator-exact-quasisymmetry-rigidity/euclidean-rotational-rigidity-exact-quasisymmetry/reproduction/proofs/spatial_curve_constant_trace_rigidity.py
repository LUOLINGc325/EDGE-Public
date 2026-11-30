"""Exact compatibility of a constant-speed rotation of a nonconstant transverse Gram matrix."""
import sympy as sp

import characteristic_certificate as cc
from morse_axis_certificate import Conic
from flint import fmpz_mpoly_ctx


class RotatingFrame(Conic):
    def __init__(self, omega):
        super().__init__(1)
        self.omega = omega
        self.rotation = cc.scalar(cc.C/2 + cc.A*(omega-cc.n))

    def derivative(self, value):
        result = cc.Series()
        for (i, j, power, parity), coefficient in value.items():
            if power:
                factor = 2*self.omega*power*coefficient
                result += cc.monomial(i,j,power-1,parity,factor)*cc.cross_term
            if parity:
                factor = 2*self.omega*coefficient
                result += cc.monomial(i,j,power,0,factor)*(cc.scalar(cc.A)-cc.z)
        return result

    def arclength(self, vector):
        tangent, first, second = vector
        return (
            self.derivative(tangent)-first,
            self.derivative(first)+cc.z*tangent+self.omega*second
            -self.rotation*(cc.cross_term*first+cc.z*second),
            self.derivative(second)-cc.cross_term*tangent-self.omega*first
            +self.rotation*(self.h11*first+cc.cross_term*second),
        )


def select_rotation_ratio():
    rotation_ratio = cc.quartic[4]
    frame = RotatingFrame(cc.n*rotation_ratio)
    cc.Series.order = 2
    second = cc.residuals(2,cc.p,cc.homogeneous([cc.a,cc.b,cc.d]),cc.scalar(0),cc.k,cc.w,frame=frame)[2]
    assert second[1,0,0,1] == -3*cc.n*cc.b
    assert second[1,0,1,0] == 3*cc.n*(cc.a-cc.d-2*rotation_ratio)
    # The quadratic cross coefficient has been fixed to zero, so its symbol is available.
    beta, nu = cc.b, cc.n
    cc.Series.order = 4
    rows = cc.residuals(4,cc.p,cc.homogeneous([cc.d+2*beta,0,cc.d]),
                        cc.homogeneous([cc.e,cc.f,cc.g,0]),cc.k,cc.w,
                        cc.homogeneous(cc.quartic[:5]),cc.quartic[5],frame=RotatingFrame(nu*beta))
    x, y = rows[3][0,2,1,0], rows[3][2,0,1,0]
    z = rows[4][0,3,1,1]
    assert 3*z - nu**2*(2*beta-1)*(beta*x-y) == -4*nu**3*(beta-1)**2*(2*beta-1)
    print("Fourth-order identity forces the rotation ratio to 1 or 1/2.",flush=True)


def half_rotation_equations():
    frame = RotatingFrame(cc.n/2)
    cc.Series.order = 3
    rows = cc.residuals(3,cc.p,cc.homogeneous([cc.a,cc.b,cc.d]),cc.homogeneous([cc.e,cc.f,cc.g,0]),
                        cc.k,cc.w,frame=frame)
    shape = {cc.b_s:0, cc.a_s:cc.d_s+1}
    second = {key:sp.expand(cc.expression(q).subs(shape)) for key,q in rows[2].items()}
    values, rem = cc.fit(second,(cc.ps,cc.d_s),[(1,0,0,0),(1,0,-1,0)])
    assert not any(rem.values())
    pressure, d = [cc.encode(values[q]) for q in (cc.ps,cc.d_s)]
    third = {key:sp.factor(cc.expression(q).subs(shape).subs(values,simultaneous=True))
             for key,q in rows[3].items()}
    cubic = (cc.e_s,cc.f_s,cc.g_s,cc.ks,cc.ws)
    keys = [(0,2,0,0),(0,2,0,1),(0,2,1,0),(2,0,-1,0),(2,0,1,0)]
    values, rem = cc.fit(third,cubic,keys)
    equations = [q for q in rem.values() if q]
    assert len(equations) == 1
    e, f, g, spin, omega = [cc.encode(values[q]) for q in cubic]
    cc.Series.order = 4
    c2, c3 = cc.homogeneous([d+1,0,d]), cc.homogeneous([e,f,g,0])
    fourth = cc.residuals(4,pressure,c2,c3,spin,omega,cc.homogeneous(cc.quartic[:5]),cc.quartic[5],frame=frame)
    keys = [(0,3,0,0),(0,3,0,1),(0,3,1,0),(1,2,0,0),(1,2,1,0),(3,0,1,0)]
    values, rem = cc.fit({key:cc.expression(q) for key,q in fourth[4].items()},cc.quartic_symbols,keys)
    equations.extend(rem[key] for key in sorted(rem) if rem[key])
    assert len(equations) == 3
    fixed = [cc.encode(values[q]) for q in cc.quartic_symbols]
    cc.Series.order = 5
    free = (cc.a,cc.b,cc.d,cc.e,cc.f,cc.g,cc.k)
    fifth = cc.residuals(5,pressure,c2,c3,spin,omega,cc.homogeneous(fixed[:5]),fixed[5],
                         cc.homogeneous([*free[:5],0]),free[5],free[6],frame=frame)
    keys = [(0,4,0,0),(0,4,0,1),(0,4,1,0),(1,3,0,1),(1,3,1,0),(2,2,1,0),(4,0,1,0)]
    check = [(2,2,0,0),(4,0,-2,0),(4,0,-1,0),(4,0,0,0)]
    new_profiles = (cc.a_s,cc.b_s,cc.d_s,cc.e_s,cc.f_s,cc.g_s,cc.ks)
    _, rem = cc.fit({key:cc.expression(fifth[5][key]) for key in keys+check},new_profiles,keys)
    equations.extend(rem[key] for key in check)
    print("Seven residuals reconstructed from the second through fifth transverse orders.",flush=True)
    return equations


def dimensionless(equation, coordinates):
    K, t, N = coordinates
    A, n, C = cc.As, cc.ns, cc.Cs
    num, den = sp.fraction(sp.cancel(equation))
    assert all(q in (A,n) for q,multiplicity in sp.factor_list(den)[1])
    terms = sp.Poly(num,A,n,C).terms()
    parity = sum(terms[0][0][1:])%2
    transformed = []
    for (i,j,k), value in terms:
        assert (j+k)%2 == parity
        order = (j+k-parity)//2
        transformed.append((i+k-order,k,order,value))
    a0 = min(a for a,_,_,_ in transformed)
    n0 = min(v for _,_,v,_ in transformed)
    assert all((a-a0)%2 == 0 for a,_,_,_ in transformed)
    poly = sum(c*K**((a-a0)//2)*t**k*N**(v-n0) for a,k,v,c in transformed)
    factors = [q for q,multiplicity in sp.factor_list(poly)[1] if q not in (K,K-1,N)]
    return sp.Poly(sp.prod(factors),K,t,N).clear_denoms(convert=True)[1].primitive()[1].as_expr()


def same_up_to_a_constant(first, second):
    target = second.to_dict()
    key = next(iter(target))
    coefficient = first.to_dict().get(key,0)
    return bool(coefficient) and first*target[key] == second*coefficient


def exclude_half(equations):
    K, t, N = sp.symbols("K t N")
    ring = fmpz_mpoly_ctx.get(("N","t","K"))
    _, angle, aspect = ring.gens()
    rows = []
    for q in equations:
        poly = sp.Poly(dimensionless(q,(K,t,N)), N,t,K,domain=sp.ZZ)
        rows.append(ring.from_dict({powers:int(value) for powers,value in poly.terms()}))

    def without_known_factors(poly):
        assert poly
        result = ring.constant(1)
        for factor, multiplicity in poly.factor_squarefree()[1]:
            result *= factor
        for factor in (aspect,aspect-1):
            while not divmod(result,factor)[1]:
                result //= factor
        return result

    projected = [without_known_factors(rows[0].resultant(q,0)) for q in rows[1:]]
    common = projected[0]
    for q in projected[1:]:
        common = common.gcd(q)
    assert same_up_to_a_constant(common,aspect*(angle-1)**2+1)
    # This common component has no real point when K>1.
    projected = [q//common for q in projected]
    last = ring.constant(0)
    for q in projected[1:]:
        last = last.gcd(projected[0].resultant(q,1))
    expected = aspect**72*(aspect-1)**11*(16*aspect+1)*(64*aspect+9)
    assert same_up_to_a_constant(last,expected)
    print("The common bivariate factor is K(t-1)²+1.",flush=True)
    print("Final integer gcd has factors K^72, (K-1)^11, 16K+1, 64K+9. All exclude K>1.",flush=True)


if __name__ == "__main__":
    select_rotation_ratio()
    exclude_half(half_rotation_equations())
