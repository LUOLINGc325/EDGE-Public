"""Exact differential eliminations on the ordinary homogeneous spatial-axis phase."""

from itertools import combinations

from flint import fmpq_mpoly_ctx, nmod_mpoly_ctx
from spatial_contact_certificate import grading, physical_strain_rows, torsion_index
from spatial_homogeneous_certificate import build_system


def common_resultant(polys, variable):
    resultants = [a.resultant(b,variable) for a,b in combinations(polys,2)]
    common = resultants[0]
    for row in resultants[1:]:
        common = common.gcd(row)
    return common


def constant_shear(field, constraint):
    ctx = fmpq_mpoly_ctx.get(("a","b","g","Y"))
    a,b,g,Y = ctx.gens()
    one,zero = ctx.constant(1),ctx.constant(0)
    L,M = (a+b)/2,(1-a*b)/2
    q = a-b
    radial = q-b*g
    state = (one,a,L,M,radial,g,Y,zero,zero,zero,zero)
    rate = [v.compose(*state)-q*(2 if i == 6 else 1)*state[i] for i,v in enumerate(field[:7])]
    assert not rate[1]
    B = -(1+b*b)*g
    assert 2*rate[2] == B and 2*rate[3] == -a*B
    angular_force = rate[5]-Y
    assert not angular_force.derivative(3) and rate[6].degrees()[3] == 1
    C = constraint.compose(*state)
    assert C.degrees()[3] == 2

    steady_y = -angular_force.compose(a,b,zero,zero)
    steady = [row.compose(a,b,zero,steady_y) for row in (rate[4],rate[6],C)]
    assert common_resultant(steady,1) == (a*a+1)**3

    N = -rate[4]-(1+g)*B
    y_num = N-b*angular_force

    def tangent(poly):
        return b*B*poly.derivative(1)+N*poly.derivative(2)

    def insert_angle(poly):
        degree = poly.degrees()[3]
        return sum((ctx.term(coeff,ex[:3]+(0,))*y_num**int(ex[3])*b**int(degree-ex[3])
                    for ex,coeff in poly.to_dict().items()),zero)

    E = insert_angle(C)
    H = b*tangent(y_num)-b*B*y_num-b*b*insert_angle(rate[6])
    equations = (E,H,tangent(E))
    sample = [poly.compose(a,one,g,zero) for poly in equations]
    assert [poly.degrees()[2] for poly in equations] == [4,3,5]
    assert [poly.degrees()[2] for poly in sample] == [4,3,5]
    assert common_resultant(sample,2) == 1


def fixed_coordinate_rows(physical, fixed, coordinate):
    """Reduce the raw rows with one shape quantity frozen and the other free."""
    ctx = fixed.context()
    _,w,x,u,v,h = ctx.gens()
    zero = ctx.constant(0)
    L,M = (w-fixed,x) if coordinate == "slope" else (x,fixed)
    q = 2*(w-L)
    F = w*w-1+2*M-q*w

    def along(poly):
        return F*poly.derivative(1)+u*poly.derivative(2)+v*poly.derivative(3)+h*poly.derivative(4)

    first, second = [L], [M]
    for j in range(1,4):
        first.append(along(first[-1])+j*q*first[-1])
        second.append(along(second[-1])+j*q*second[-1])
    rows = []
    for raw,height in zip(physical,(4,5,7)):
        row = zero
        for ex,coeff in raw.to_dict().items():
            if grading(ex)[2] != 2*height:
                continue
            term = coeff*w**int(ex[2])
            for j in range(4):
                term *= first[j]**int(ex[3+j])*second[j]**int(ex[torsion_index+j])
            row += term
        rows.append(row)

    D = rows[0]
    assert D.derivative(4) == -16*x and not D.derivative(5)
    N = D/16+x*v

    def tangent(poly):
        return x*F*poly.derivative(1)+x*u*poly.derivative(2)+N*poly.derivative(3)

    third = tangent(N)-u*N

    def substitute(poly):
        degree = max(int(ex[4]+2*ex[5]) for ex in poly.to_dict())
        result = zero
        for ex,coeff in poly.to_dict().items():
            a,b = int(ex[4]),int(ex[5])
            result += ctx.term(coeff,ex[:4]+(0,0))*x**(degree-a-2*b)*N**a*third**b
        while result and not result % x:
            result = result/x
        return result

    P,Q = map(substitute,rows[1:])
    return (P,Q,tangent(P),tangent(Q)),N


def zero_slope(physical):
    ctx = fmpq_mpoly_ctx.get(("fixed","w","M","u","v","h"))
    _,w,M,_,_,_ = ctx.gens()
    zero = ctx.constant(0)
    equations,N = fixed_coordinate_rows(physical,zero,"slope")
    assert N.compose(zero,w,zero,zero,zero,zero) == (w*w-2)/2
    assert [row.degrees()[3] for row in equations] == [3,4,4,5]
    assert common_resultant(equations,3) == M**4*(w*w+M*M)


def constant_slope(physical):
    ctx = fmpq_mpoly_ctx.get(("k","w","x","u","v","h"))
    k,w,x,_,_,_ = ctx.gens()
    zero = ctx.constant(0)
    eq,N = fixed_coordinate_rows(physical,k,"slope")
    on_axis = N.compose(k,w,zero,zero,zero,zero)
    assert on_axis.derivative(1).derivative(1).derivative(1) == -24*k
    assert on_axis.compose(zero,w,zero,zero,zero,zero) == (w*w-2)/2
    J = x*x+(w-k)**2
    eliminants = [eq[0].resultant(f,3)/(x**4*J) for f in eq[1:]]
    assert [f.degrees()[2] for f in eliminants] == [18,18,24]

    rational = fmpq_mpoly_ctx.get(("k","x"))
    kr,xr = rational.gens()
    zr = rational.constant(0)
    first = [f.compose(kr,rational.constant(1),xr,zr,zr,zr) for f in eliminants[:2]]
    assert first[0].resultant(first[1],1).degrees()[0] == 458
    prime = 1009
    source = nmod_mpoly_ctx.get(("k","w","x"),prime)
    section = nmod_mpoly_ctx.get(("k","x"),prime)
    kp,xp = section.gens()
    mod = [source.from_dict({ex[:3]:int(c.p)*pow(int(c.q),-1,prime)%prime
                             for ex,c in f.to_dict().items()}) for f in eliminants]
    scalars = []
    for point,count in ((1,2),(2,1)):
        rows = [f.compose(kp,section.constant(point),xp) for f in mod]
        assert [f.degrees()[1] for f in rows] == [18,18,24]
        scalars.extend(rows[0].resultant(f,1) for f in rows[1:1+count])
    assert [f.degrees()[0] for f in scalars] == [458,582,458]
    assert scalars[0].gcd(scalars[1]) == (kp-1)**6
    assert scalars[0].gcd(scalars[1]).gcd(scalars[2]) == 1


def constant_torsion(physical):
    ctx = fmpq_mpoly_ctx.get(("k","w","x","u","v","h"))
    k,w,x,_,_,_ = ctx.gens()
    zero = ctx.constant(0)
    equations,N = fixed_coordinate_rows(physical,k,"torsion")
    assert N.compose(k,w,zero,zero,zero,zero) == -k*k*(5*k+18*w*w-2)/2
    divisor = x**4*(x*x+k*k)
    rows = [equations[0].resultant(f,3)/divisor for f in equations[1:]]
    assert [row.degrees()[2] for row in rows] == [18,18,24]
    rational = fmpq_mpoly_ctx.get(("k","x"))
    kr,xr = rational.gens()
    zr = rational.constant(0)
    sample = [f.compose(kr,rational.constant(1),xr,zr,zr,zr) for f in rows]
    assert [row.degrees()[1] for row in sample] == [18,18,24]
    first,second = [sample[0].resultant(f,1) for f in sample[1:]]
    assert first.degrees()[0] == 486 and second.degrees()[0] == 600
    assert first.gcd(second) == kr**138
    at_zero,_ = fixed_coordinate_rows(physical,zero,"torsion")
    assert [f.degrees()[3] for f in at_zero] == [2,4,3,5]
    assert common_resultant(at_zero,3) == x**6


if __name__ == "__main__":
    field,rows = build_system(0)
    constant_shear(field,rows[0])
    physical = physical_strain_rows()
    zero_slope(physical)
    constant_slope(physical)
    constant_torsion(physical)
    print("Verified that normalized shear, curvature slope and torsion all vary on every ordinary projective orbit.")
