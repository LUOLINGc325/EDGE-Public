"""Exact transport of the first unequal characteristic strain at M=infinity."""
from collections import defaultdict
from functools import lru_cache

from flint import fmpq, fmpq_mpoly_ctx
import sympy as sp

from planar_axis_certificate import names, relation
from spatial_contact_certificate import physical_strain_rows, torsion_index
from spatial_null_first_correction import equivalent_rows


profile_names = tuple(names[9:torsion_index])
jet_ring = fmpq_mpoly_ctx.get(("z","iz","w","M","M1","M2","M3","n","n1","n2","n3","sigma",*profile_names))
ring = fmpq_mpoly_ctx.get(("z","iz","w","k","u","v","E","N","H","sigma","du","dv","ddu",*profile_names))
z, iz, w, k, u, v, E, N, H, sigma, du, dv, ddu, *profile = variables = ring.gens()
zero, one = ring.constant(0), ring.constant(1)


def reduce(poly, depth=None):
    """Use z*iz=1, sigma^2=-1 and N*H=E^2; optionally keep a total jet."""
    terms = defaultdict(fmpq)
    for powers, coefficient in poly.to_dict().items():
        if depth is not None and sum(powers[6:9]) > depth:
            continue
        a = list(powers)
        common = min(a[0], a[1])
        a[0] -= common
        a[1] -= common
        common = min(a[7], a[8])
        a[7] -= common
        a[8] -= common
        a[6] += 2*common
        if a[9]//2 % 2:
            coefficient = -coefficient
        a[9] %= 2
        terms[tuple(a)] += coefficient
    return ring.from_dict(terms)


@lru_cache(None)
def characteristic_rows():
    """Change physical L^(j) to sigma*M^(j)+n^(j) before taking limits."""
    a, ia, b, *tail = jet_ring.gens()
    second, difference, sign, parameters = tail[:4], tail[4:8], tail[8], tail[9:]
    images = (a, ia, b, *second, *(sign*m+n for m,n in zip(second,difference)), sign, *parameters)
    result = []
    for original in equivalent_rows(physical_strain_rows()):
        terms = defaultdict(fmpq)
        for p, coefficient in (original % relation).to_dict().items():
            z_power = (p[0]-p[1])//2
            terms[(max(z_power,0),max(-z_power,0),p[2],*p[torsion_index:torsion_index+4],
                   *p[3:7],0,*p[9:torsion_index])] += coefficient
        result.append(jet_ring.from_dict(terms).compose(*images) % (sign*sign+1))
    return result


def physical_chart(keep):
    m2, m3 = v+2*k*k, dv+7*k*v+6*k**3
    n2 = du+u*(u+k)
    n3 = ddu+3*(u+k)*du+u*v+(u+2*k)*u*(u+k)
    images = (z,iz,w,one,sigma*k,-m2,-sigma*m3,one,sigma*u,-n2,-sigma*n3,sigma,*profile)
    rows = []
    for original, height in zip(characteristic_rows(), (3,4,6)):
        groups = defaultdict(dict)
        for p, coeff in original.to_dict().items():
            count = sum(p[7:11])
            weight = sum((j+1)*a for j,a in enumerate(p[3:7]))+sum(j*a for j,a in enumerate(p[7:11]))
            degrees = (height-weight-count+1,count-1,0) if count else (height-weight-1,0,1)
            assert min(degrees) >= 0
            if keep(*degrees):
                groups[degrees][p] = coeff
        row = sum((E**a*N**b*H**c*jet_ring.from_dict(terms).compose(*images)
                   for (a,b,c),terms in groups.items()), zero)
        rows.append(reduce(row))
    return rows


def fraction_substitution(poly, index, numerator, denominator):
    """Clear the common denominator after one scalar substitution."""
    buckets = defaultdict(dict)
    degree = int(poly.degrees()[index])
    for p, coefficient in poly.to_dict().items():
        a = list(p)
        exponent = a[index]
        a[index] = 0
        buckets[exponent][tuple(a)] = coefficient
    return reduce(sum((ring.from_dict(terms)*numerator**j*denominator**(degree-j)
                       for j,terms in buckets.items()), zero))


def check_E_zero(keep_N):
    """Both components of E=0 have identically zero terminal residual."""
    D,F,T = physical_chart(lambda e,n,h: e==0 and (h==0 if keep_N else n==0))
    dz = -2*z*(one-sigma*(N if keep_N else zero))
    rates = (dz,-iz**2*dz,-2*sigma*z,v,du,dv,zero,(u-k)*N,-(u+k)*H,zero,ddu)
    derivative_D = reduce(sum((D.derivative(i)*rate for i,rate in enumerate(rates) if rate), zero))
    pivot = D.derivative(10)
    numerator = reduce(pivot*du-D)
    assert pivot and not pivot.derivative(10) and not numerator.derivative(10)
    F,derivative_D,T = (fraction_substitution(q,10,numerator,pivot) for q in (F,derivative_D,T))
    pivot = derivative_D.derivative(12)
    numerator = reduce(pivot*ddu-derivative_D)
    assert pivot and not pivot.derivative(12) and not numerator.derivative(12)
    F,T = (fraction_substitution(q,12,numerator,pivot) for q in (F,T))
    pivot = F.derivative(11)
    numerator = reduce(pivot*dv-F)
    assert pivot and not pivot.derivative(11) and not numerator.derivative(11)
    assert not fraction_substitution(T,11,numerator,pivot)


def first_band():
    """Eliminate the two unit pivots modulo (E,N,H)^2."""
    D,F,T = physical_chart(lambda e,n,h: e+n+h<=1)
    def at(q, values):
        return reduce(q.compose(*(values.get(i,x) for i,x in enumerate(variables))), 1)
    def origin(q):
        return at(q, {6:zero,7:zero,8:zero})
    def inverse(q):
        base = origin(q)
        data = list(base.to_dict().items())
        assert len(data)==1
        powers, coeff = data[0]
        assert sum(powers)==powers[9] and powers[9] <= 1
        item = (-sigma if powers[9] else one)/coeff
        assert reduce(base*item)==one
        return reduce(item*(2-q*item),1)
    us = reduce(-at(D,{10:zero})*inverse(D.derivative(10)),1)
    dz = -2*z*(one-sigma*N+sigma*E*w)
    dw = -sigma*(2*z+E*(profile[0]+w*w-z*z))
    rates = (dz,-iz**2*dz,dw,v,us,dv,-k*E,(u-k)*N,-(u+k)*H)
    uus = reduce(sum((us.derivative(i)*rate for i,rate in enumerate(rates)),zero),1)
    F = at(F,{10:us,12:uus})
    vs = reduce(-at(F,{11:zero})*inverse(F.derivative(11)),1)
    T = at(T,{10:us,11:vs,12:at(uus,{11:vs})})
    hh = k+u
    assert origin(us)+v == hh*(2-k-hh)
    expected_v = -2*hh*k*k-2*hh*k-2*hh*v+4*hh-2*k**3-4*k*k-4*k*v-2*v
    assert origin(vs)==expected_v
    def equation(h,k,v):
        return (h*h*k*k+h*h*k+h*h*v-2*h*h+4*h*k*k-6*h*k+2*h*v+8*h
                +k**4-2*k**3+2*k*k*v-22*k*k-k*v-20*k+v*v-16*v+16)
    assert T==64*sigma*z*E*equation(hh,k,v)
    return equation


def stationary_values(equation):
    kg,hg,vg = sp.symbols("k h v")
    rates = (vg, hg*(2-kg-hg), -2*hg*kg**2-2*hg*kg-2*hg*vg+4*hg-2*kg**3-4*kg**2-4*kg*vg-2*vg)
    def derivative(f):
        return sp.expand(sum(f.diff(x)*a for x,a in zip((kg,hg,vg),rates)))
    shape = equation(hg,kg,vg)
    first = derivative(shape)
    basis = sp.groebner((shape,first,derivative(first)), vg,kg,hg, order="grevlex", domain=sp.QQ, method="f5b")
    assert basis.is_zero_dimensional
    for center, expected in ((0,kg+2),(2-kg,1)):
        images = {hg:center,vg:0}
        assert sp.Poly(sp.gcd(shape.subs(images),rates[2].subs(images)),kg).monic().as_expr()==expected


if __name__=="__main__":
    check_E_zero(False)
    check_E_zero(True)
    stationary_values(first_band())
    print("Both components of E=0 vanish. The divided physical row forces k=-2, u=2, v=0.")
