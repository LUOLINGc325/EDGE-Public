"""Highest physical rows for poles of the normalized curvature and torsion derivatives."""

from flint import fmpq_mpoly_ctx

import spatial_homogeneous_certificate as homogeneous
from planar_axis_certificate import a, h03, ia, m, names, p, p1, p2, w as physical_w, zero
from spatial_contact_certificate import grading, physical_strain_rows, torsion_index
from spatial_homogeneous_certificate import build_system, l, o, r, ring as body
from spatial_null_valuation_certificate import at_null, weight_part
from spatial_real_boundary_certificate import verify_unbounded_slope


jets = fmpq_mpoly_ctx.get(("Z","invZ","L","L1","L2","L3","M","M1","M2","M3"))
Z, iZ, L, L1, L2, L3, M, M1, M2, M3 = jets.gens()


def fast_rows(physical):
    dominant, intermediate, bounded = [], [], []
    for row, height, max_order, max_slope in zip(physical, (4,5,7), (2,3,4), (4,4,6)):
        terms = [{}, {}, {}]
        for ex, coeff in row.to_dict().items():
            left, right = ex[3:9], ex[torsion_index:]
            order = sum(j*(n+m) for j,(n,m) in enumerate(zip(left,right)))
            slope = order+sum(left)
            weight = grading(ex)[2]
            assert weight <= 2*height and order <= max_order and slope <= max_slope
            if order == max_order:
                assert weight == 2*height
            if weight != 2*height:
                continue
            top = (slope == max_slope, order == max_order and slope == max_slope, order == max_order)
            if not any(top):
                continue
            assert not any(ex[9:torsion_index]) and not any(left[4:]) and not any(right[4:])
            power = int(ex[0]-ex[1])
            assert power % 2 == 0
            power //= 2
            key = (max(power,0),max(-power,0))+tuple(left[:4])+tuple(right[:4])
            for keep, table in zip(top, terms):
                if keep:
                    table[key] = table.get(key,0)+coeff
        for where, table in zip((dominant,intermediate,bounded), terms):
            where.append(jets.from_dict(table) % (Z*iZ-1))
    return dominant, intermediate, bounded


def exclude_dominant_pole(rows):
    D, _, T = rows
    assert D == -16*(L*L2+L1**2-2*L**2*L1)
    ring = fmpq_mpoly_ctx.get(("Z","invZ","L","s","M","M1","M2","M3"))
    z, iz, l, slope, m0, m1, m2, m3 = ring.gens()
    zero = ring.constant(0)
    rate = l*l*(ring.constant(2)/3+slope)
    field = (-2*z*l,2*iz*l,rate,-3*slope*l*(ring.constant(2)/3+slope),m1,m2,m3,zero)

    def along(poly):
        return sum((poly.derivative(j)*a for j,a in enumerate(field)), zero) % (z*iz-1)

    images = (z,iz,l,rate,along(rate),along(along(rate)),m0,m1,m2,m3)
    polynomial = 18560+65856*slope+22464*slope**2+25056*slope**3+10368*slope**4
    assert not D.compose(*images) % (z*iz-1)
    assert not (81*T.compose(*images)+z*l**6*polynomial) % (z*iz-1)
    assert polynomial.compose(z,iz,l,zero,m0,m1,m2,m3) == 18560
    assert polynomial.compose(z,iz,l,-ring.constant(2)/3,m0,m1,m2,m3) == -20736


def verify_faster_torsion(intermediate, bounded):
    cross = L*M3+L1*M2-L2*M1-L3*M
    for rows, include_torsion_terms in ((intermediate, False), (bounded, True)):
        radial = L*L2+L1**2
        derivative = L*L3+3*L1*L2
        speed = L1*L3+L2**2
        if include_torsion_terms:
            radial += M*M2+M1**2
            derivative += M*M3+3*M1*M2
            speed += M1*M3+M2**2
        assert rows[0] == -16*radial
        assert rows[1] == 16*cross
        assert rows[2] == -32*Z*speed+64*M2*radial+128*M1*derivative


def angular_band(poly, degree):
    return body.from_dict({ex:coeff for ex,coeff in poly.to_dict().items()
                           if ex[4]+ex[5]+2*ex[6] == degree})


def exclude_fast_rotation(rows):
    """After eliminating the universal highest order, pure rotation leaves L*omega^4."""
    first, second = rows[:2]
    combined = second+8*r*first
    assert not angular_band(combined, 5)
    images = list(body.gens())
    images[4] = images[6] = body.constant(0)
    assert angular_band(combined, 4).compose(*images) == l*o**4


def translation_sources(physical):
    """A straight characteristic trajectory admits the first slow variation at every t."""
    ring = fmpq_mpoly_ctx.get(("Z","invZ","W","L","M","q","sigma","t")+tuple(names[9:torsion_index]))
    z, iz, w, base_l, base_m, q, sigma, t, *profile = ring.gens()

    def reduced(poly):
        return (poly % (z*iz-1)) % (sigma*sigma+1)

    def along(poly):
        return reduced(q*(poly.derivative(3)+sigma*poly.derivative(4)))

    sources = []
    for row, height, max_order in zip(physical, (4,5,7), (2,3,4)):
        source = ring.constant(0)
        for ex, coeff in row.to_dict().items():
            if any(ex[5:9]) or any(ex[torsion_index+2:]):
                continue
            if ex[4]+ex[torsion_index+1] != max_order-1:
                continue
            power = int(ex[0]-ex[1])//2
            term = coeff*(z if power >= 0 else iz)**abs(power)*t**(height-grading(ex)[2]//2)
            term *= w**int(ex[2])*base_l**int(ex[3])*q**int(ex[4])
            term *= base_m**int(ex[torsion_index])*(sigma*q)**int(ex[torsion_index+1])
            for n, parameter in zip(ex[9:torsion_index],profile):
                if n:
                    term *= parameter**int(n)
            source += term
        sources.append(reduced(source))
    D, F, T = sources
    constant = base_l+sigma*base_m
    assert not reduced(D-8*q*constant*(w+sigma*z+4*base_l)+q*t**3*iz)
    assert not reduced(F-32*sigma*q**2*constant)
    assert not reduced(T+256*sigma*q**3*constant)
    force_j, force_g = D/8, -sigma*F/8
    force_h = reduced((8*sigma*q*along(D)+T)*iz/16)
    b, v = base_l-sigma*base_m, 2*q
    assert not force_h
    # Choosing the second derivative of the vanishing characteristic correction
    # equal to q*constant solves the first variations of both physical rows.
    assert not reduced(force_g+along(force_j)-4*v*q*constant)
    assert not reduced(v*(along(force_g)+along(along(force_j))-6*force_h)-2*b*along(force_h))


def exclude_fast_translation(rows):
    """The next slow variation after the two implicit eliminations is nonzero on J != 0."""
    ring = fmpq_mpoly_ctx.get(("Z","W","L","M","r","sigma"))
    z, w, base_l, base_m, radial, sigma = ring.gens()
    zero = ring.constant(0)
    images = (z,w,base_l,base_m,radial,sigma*radial,-2*sigma*radial**2,zero,zero,zero,zero)

    def reduced(poly):
        return poly % (sigma*sigma+1)

    def evaluate(poly):
        return reduced(poly.compose(*images))

    top = angular_band(rows[0], 4)
    assert not evaluate(top)
    pivot = evaluate(top.derivative(6))
    assert pivot == -4*sigma*radial**2 and not evaluate(top.derivative(5))
    first_variation = evaluate(angular_band(rows[0], 3))
    angular, numerators = [], []
    for j in range(2):
        combined = rows[j+1]+(8+2*j)*r*rows[j]
        assert not angular_band(combined, 5+j)
        first = angular_band(combined,4+j)
        assert not evaluate(first)
        angular.append(evaluate(first.derivative(5)))
        numerators.append(reduced(pivot*evaluate(angular_band(combined,3+j))
                                  -evaluate(first.derivative(6))*first_variation))
    assert angular[0] == 64*radial**3*(sigma*base_l+base_m)
    assert not reduced(angular[1]+2*radial*angular[0])
    assert not reduced(numerators[1]+2*radial*numerators[0]
                       -pivot*12*radial**4*(base_l-sigma*base_m)**2)
    # The opposite characteristic coordinate stays a unit on M=sigma*L.
    # These are the actual pivot and final obstruction after extending P/J.
    null = (z,w,base_l,sigma*base_l,radial,sigma)
    assert not reduced(angular[0].compose(*null)-128*sigma*base_l*radial**3)
    final = (numerators[1]+2*radial*numerators[0]).compose(*null)
    assert not reduced(final-pivot*48*radial**4*base_l**2)


def verify_fast_null_orders(physical):
    """Extract all three physical sources, including the complex-profile cancellation."""
    source_real = m*m*physical_w+3*h03*a*a
    source_imag = m*m*a*a-3*h03*physical_w
    speed = p*p2+2*p1**2
    predictions = (((-8*p*source_real,-8*p*source_imag),(-ia*ia*p1,zero)),
                   ((-24*p1*source_imag,24*p1*source_real),(zero,ia*ia*p2)),
                   ((-16*a*a*p2*source_real-32*speed*source_imag,
                     -16*a*a*p2*source_imag+32*speed*source_real), (zero,12*ia*ia*p1*p2)))
    profile_free = list(p.context().gens())
    for j in range(9, torsion_index):
        profile_free[j] = p.context().constant(int(names[j] == "m"))
    for row, height, max_order, expected in zip(physical, (4,5,7), (2,3,4), predictions):
        low = [[zero,zero],[zero,zero]]
        for phase, part in enumerate(at_null(row)):
            tables = [{},{}]
            for ex, coeff in part.to_dict().items():
                t_power = height-grading(ex)[2]//2
                e_power = max_order-sum(j*n for j,n in enumerate(ex[3:9]))
                assert (t_power >= 2 and e_power >= 2) or (t_power >= 3 and e_power >= 1)
                for table, pair in zip(tables, ((2,2),(3,1))):
                    if (t_power,e_power) == pair:
                        table[ex] = coeff
            for j, table in enumerate(tables):
                low[j][phase] = part.context().from_dict(table)
        assert tuple(map(tuple,low)) == expected
        real, imag = at_null(weight_part(row, height-2))
        rr, ii = real.compose(*profile_free), imag.compose(*profile_free)
        assert not (real-m*m*rr-3*h03*ii) % (a*ia-1)
        assert not (imag-m*m*ii+3*h03*rr) % (a*ia-1)


def verify_contact_equations(bounded):
    """Linearize the actual fast rows in the vanishing characteristic coordinate."""
    names = tuple(f"{v}{j}" for v in ("ell","f") for j in range(4))
    ctx = fmpq_mpoly_ctx.get(("z","sigma","epsilon","gamma","theta")+names)
    z, sigma, eps, gamma, theta, *coords = ctx.gens()
    ell, ell1, ell2, _, f, f1, _, _ = coords
    zero = ctx.constant(0)

    def along(poly):
        return sum((poly.derivative(5+j)*coords[j+1] for j in (0,1,2,4,5,6)),zero)

    def reduced(poly):
        return poly % (sigma**2+1)

    images = [z,zero]
    images += [coords[j]+eps*coords[4+j]/2 for j in range(4)]
    images += [sigma*(coords[j]-eps*coords[4+j]/2) for j in range(4)]
    d2, f2, t2 = [reduced(row.compose(*images).derivative(2).compose(
        z,sigma,zero,gamma,theta,*coords)) for row in bounded]
    product, cross, speed = ell*f, ell*f1-ell1*f, ell1*f1
    acc = along(along(product))
    assert d2 == -16*acc
    assert f2 == -16*sigma*along(along(cross))
    assert t2 == -32*z*along(along(speed))+64*sigma*ell2*acc+128*sigma*ell1*along(acc)
    force = -gamma*ell-theta*ell1
    source = -32*gamma*z*ell2+64*sigma*gamma*(ell*ell2+2*ell1**2)+192*sigma*theta*ell1*ell2
    assert 64*sigma*ell2*force+128*sigma*ell1*along(force)+source == -32*z*gamma*ell2
    u = ell*f1
    assert 2*along(along(u)) == along(acc)+along(along(cross))
    assert along(force)+3*gamma*ell1+theta*ell2 == 2*gamma*ell1


def verify_large_slope_chart(physical):
    """At W=xi*v the full body constraints agree with their homogeneous rows modulo xi/z."""
    h = homogeneous
    unit = body.constant(1)
    first = (l,r*l-o*h.m,h.c*l-h.d*h.m,h.e*l-h.f*h.m)
    second = (h.m,r*h.m+o*l,h.c*h.m+h.d*l,h.e*h.m+h.f*l)
    boundary = []
    for raw, height in zip(physical,(4,5,7)):
        parts = {}
        for ex, coeff in raw.to_dict().items():
            defect = height-grading(ex)[2]//2
            exponent = (int(ex[0])-int(ex[1]))//2+defect
            if defect:
                assert exponent >= (2 if height == 4 else 1)
            else:
                assert exponent >= 0 or (exponent == -1 and ex[2] >= 2)
            if exponent+ex[2] != int(bool(defect)):
                continue
            assert ex[2] == 0
            key = (defect,tuple(ex[9:torsion_index]))
            term = coeff*unit
            for j in range(4):
                term *= first[j]**int(ex[3+j])*second[j]**int(ex[torsion_index+j])
            parts[key] = parts.get(key,h.zero)+term
        boundary.append(parts)

    D, F, T = boundary
    constant = (0,(0,)*(torsion_index-9))
    J = h.strain_norm
    eq = D[constant]/J
    assert eq.derivative(7) == -16
    c0 = h.specialize(eq,{"c":h.zero})/16
    tangent = h.diff(eq,h.free_field)
    assert tangent.derivative(9) == -16
    e0 = h.specialize(tangent,{"c":c0,"e":h.zero})/16
    assert F[constant].derivative(10) == 16*J
    f0 = -h.specialize(F[constant],{"c":c0,"e":e0,"f":h.zero})/(16*J)
    assert all(not h.specialize(poly,{"c":c0,"e":e0,"f":f0})
               for parts in (F,T) for (defect,_),poly in parts.items() if defect)


def verify_large_slope_angular_limit(rows):
    """At angular infinity the only common direction is the straight characteristic."""
    ctx = fmpq_mpoly_ctx.get(("q","sigma"))
    q, sigma = ctx.gens()
    zero, one = ctx.constant(0), ctx.constant(1)
    images = (zero,zero,one,zero,one,sigma*q,-2*sigma,zero,zero,zero,zero)
    limit = []
    for j in range(2):
        row = rows[j+1]+(8+2*j)*r*rows[j]
        limit.append(angular_band(row,4+j).compose(*images) % (sigma**2+1))
    assert limit == [q**4-18*q*q-32*q+49,11*q**4-24*q**3-38*q*q+232*q-181]
    assert limit[0].gcd(limit[1]) == q-1

    ordinary = list(body.gens())
    ordinary[4] = ordinary[6] = homogeneous.zero
    rotation = [angular_band(rows[j+1]+(8+2*j)*r*rows[j],4+j).compose(*ordinary)
                for j in range(2)]
    assert rotation == [l*o**4, -homogeneous.m*o**5]


if __name__ == "__main__":
    physical = physical_strain_rows()
    first, middle, last = fast_rows(physical)
    exclude_dominant_pole(first)
    verify_faster_torsion(middle, last)
    _, angular_rows = build_system(4)
    exclude_fast_rotation(angular_rows)
    translation_sources(physical)
    exclude_fast_translation(angular_rows)
    verify_fast_null_orders(physical)
    verify_contact_equations(last)
    verify_large_slope_chart(physical)
    verify_large_slope_angular_limit(angular_rows)
    verify_unbounded_slope(angular_rows)
    print("Verified the full-profile large-slope exclusion and the bounded-slope contact equations.")
