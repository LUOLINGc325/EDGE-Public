"""Boundary of a nonconstant ordinary integral curve of the homogeneous axis equations."""

from itertools import combinations
from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx, fmpq_poly
from planar_axis_certificate import A, a, p as first_strain, torsions, w as shear
from spatial_contact_certificate import strain_derivative
from spatial_homogeneous_certificate import build_system, ring
from spatial_real_boundary_certificate import det


def stationary_boundary(field, C):
    ctx = fmpq_mpoly_ctx.get(("t","sigma","Y"))
    t,s,Y = ctx.gens()
    one,zero = ctx.constant(1),ctx.constant(0)

    def reduce(poly):
        return poly % (s*s+1)

    def check(W,L,M,r,o,q,expected):
        state = (zero,W,L,M,r,o,Y,zero,zero,zero,zero)
        flow = [reduce(pol.compose(*state)-q*(2 if j == 6 else 1)*state[j])
                for j,pol in enumerate(field[:7])]
        assert not any(flow[:5])
        y0 = Y-flow[5]
        assert not y0.derivative(2)
        common = zero
        for eq in (flow[6],C.compose(*state)):
            row = reduce(eq.compose(t,s,y0))
            parity = {ex[1] for ex in row.to_dict()}
            assert len(parity) <= 1
            rational = ctx.from_dict({(ex[0],0,0):c for ex,c in row.to_dict().items()})
            common = common.gcd(rational)
        if common:
            common = common/common.leading_coefficient()
        assert common == expected

    check(one,one,t,one,zero,one,t)
    check(one,t,s*t,t,-s*(t-1),one,t+one/2)
    check(one,t,s*t,-one/4,5*s/4,one,one)
    check(one,zero,zero,zero,t,one,t)
    check(one,zero,zero,-one/4,t,one,one)
    check(zero,one,t,zero,zero,zero,t*t-1)
    check(zero,one,t,2*one/3,zero,2*one/3,t*t+145*one/117)
    check(zero,zero,one,zero,zero,zero,zero)
    check(zero,one,s,zero,-s*t,-t,t-2)
    check(zero,one,s,t,-s*(3*t-2),2-2*t,one)


def isolated_complex_pair(rows):
    ctx = fmpq_mpoly_ctx.get(("t",))
    t, = ctx.gens()
    one,zero = ctx.constant(1),ctx.constant(0)
    relation = 117*t*t+145
    state = (zero,zero,one,t,2*one/3,zero,-17*t/3,zero,zero,zero,zero)
    matrix = [[row.derivative(j).compose(*state) % relation for j in (0,1,3,4,5,6)]
              for row in rows[:6]]
    assert det(matrix,one) % relation


def exclude_shear_chart(field, C):
    ctx = fmpq_mpoly_ctx.get(("z",))
    z, = ctx.gens()
    one,zero = ctx.constant(1),ctx.constant(0)
    ids = (2,3,4,5,6)
    weights = (1,1,1,1,2)
    origin = (zero,one,one,zero,one,zero,zero,zero,zero,zero,zero)
    def scalar(poly):
        return poly.compose(*origin).to_dict().get((0,),0)
    jac = fmpq_mat([[scalar(field[i].derivative(j)-n*ring.gens()[i]*field[1].derivative(j)
                            -(n*field[1] if i == j else 0)) for j in ids]
                    for i,n in zip(ids,weights)])
    x = fmpq_poly([0,1])
    assert jac.charpoly() == (x+fmpq(9,2))*(x*x+7*x+2)*(x*x+fmpq(5,2)*x-fmpq(5,2))
    state = (z,one,one-3637*z*z/1372,-37*z/14,one-10933*z*z/1372,
             37*z/14,159*z/7,zero,zero,zero,zero)
    q = field[1].compose(*state)
    zdot = field[0].compose(*state)-q*z
    for i,n in zip(ids,weights):
        residual = field[i].compose(*state)-n*q*state[i]-zdot*state[i].derivative(0)
        assert not residual % (z**3)
    assert C.compose(*state) % (z**3) == -11800*z*z/343


def exclude_torsion_chart(field, rows):
    ctx = fmpq_mpoly_ctx.get(("w","l","r"))
    w,l,r = ctx.gens()
    one,zero = ctx.constant(1),ctx.constant(0)
    origin = (zero,zero,zero,one,zero,zero,zero,zero,zero,zero,zero)
    assert [[p.derivative(j).compose(*origin) for j in (5,6,0)] for p in rows[:3]] == [
        [2*one,zero,zero],[zero,2*one,zero],[zero,zero,-10*one]]
    assert not any(rows[3].derivative(j).compose(*origin) for j in (0,1,2,4,5,6))
    z2 = -w*w/2-13*w*r/10
    o2 = 21*w*w/8+5*w*l/2+13*w*r/4-4*l*l+7*l*r-8*r*r
    y1 = -3*w/2-8*l+7*r/2
    state = (z2,w,l,one,r,o2,y1,zero,zero,zero,zero)
    def through(poly,degree):
        return ctx.from_dict({ex:c for ex,c in poly.to_dict().items() if sum(ex) <= degree})
    assert not any(through(row.compose(*state),2) for row in rows[:3])
    force = through(rows[3].compose(*state),3)
    assert force == w*(395*w*w-330*w*l+1517*w*r-1040*l*r+1456*r*r)/20
    q = field[3].compose(*state)
    flow = [through(field[j].compose(*state)-q*state[j],2) for j in (1,2,4)]
    assert flow == [-18*w*r/5,-o2,-3*w*w/4+w*l/2-29*w*r/20+2*l*r-3*r*r]
    a,b,c = [f.compose(one,l,r) for f in flow]
    eq = [force.compose(one,l,r),b-a*l,c-a*r]
    res = [f.resultant(g,1) for f,g in combinations(eq,2)]
    assert res[0].gcd(res[1]).gcd(res[2]) == 1


def closed_axis_kinematics():
    curvature_scale = a*a
    second_strain = torsions[0]
    torsion_shift = curvature_scale-second_strain
    shear_rate = strain_derivative(shear)
    scale_rate = strain_derivative(curvature_scale)
    assert shear_rate == A+shear**2+second_strain**2-torsion_shift**2
    assert scale_rate == 2*curvature_scale*(shear-first_strain)
    assert curvature_scale*shear_rate-shear*scale_rate == curvature_scale*(
        A-curvature_scale**2-shear**2+2*curvature_scale*second_strain+2*shear*first_strain)

    u = fmpq_poly([0,1])
    denominator = 1+u*u
    scale_numerator = fmpq_poly([1])
    shear_numerator = -u
    def derivative_numerator(numerator):
        return numerator.derivative()*denominator-numerator*denominator.derivative()
    assert derivative_numerator(scale_numerator) == 2*scale_numerator*shear_numerator
    assert derivative_numerator(shear_numerator) == shear_numerator**2-scale_numerator**2


if __name__ == "__main__":
    field,rows = build_system(5)
    stationary_boundary(field,rows[0])
    isolated_complex_pair(rows)
    exclude_shear_chart(field,rows[0])
    exclude_torsion_chart(field,rows)
    closed_axis_kinematics()
    print("Verified the ordinary boundary exclusion, closed-axis kinematics and limiting profile.")
