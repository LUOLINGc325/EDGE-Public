"""The leading physical equations and nonconstant quantities of a cubic regular contact."""

from itertools import combinations

from flint import fmpq, fmpq_mpoly_ctx

from spatial_contact_certificate import physical_strain_rows
from spatial_null_contact_jets import physical_row
from spatial_null_first_correction import equivalent_rows


ring = fmpq_mpoly_ctx.get(("W", "L", "r", "beta", "d", "S", "chi", "c", "j", "f", "A", "k1"))
W, L, r, beta, d, S, chi, c, j, f, A, k1 = ring.gens()
zero, one = ring.constant(0), ring.constant(1)


def replace(poly, images):
    return poly.compose(*(images.get(i, g) for i, g in enumerate(ring.gens())))


def along(poly, rates):
    return sum((poly.derivative(i)*v for i, v in enumerate(rates)), zero)


def endpoint():
    """Set m=h03=0, E=N=0, retaining S=Eh before passing to the residue field."""
    rows = []
    for poly, height, phase in zip(equivalent_rows(physical_strain_rows()), (4, 5, 7), (0, 1, 1)):
        full = physical_row(poly, height, phase)
        images = (W, L, one, zero, r, beta, d, c, j, f, one, one,
                  A, zero, k1, 2 + chi/2 + A*k1, zero, zero)
        row = zero
        for degree, factor in ((0, one), (1, S)):
            terms = {e: a for e, a in full.to_dict().items()
                     if not e[3] and not e[13] and not e[16] and e[10] == e[11] == degree}
            assert not any(e[2] for e in terms)
            row += factor * full.context().from_dict(terms).compose(*images)
        assert not row.derivative(10) and not row.derivative(11)
        rows.append(row)

    dx = 2*(W-L)
    rates = [W**2+1+2*L-W*dx, L*(r-beta-dx), zero, d-2*r*beta-dx*beta,
             zero, (-2*r-dx)*S]
    assert rows[0].derivative(7) == -16 and rows[1].derivative(9) == 16
    radial = (rows[0] + 16*c)/16
    assert not any(radial.degrees()[7:])
    rates[2] = radial-r*r-beta*beta-r*dx
    third = along(radial, rates) + (2*dx+r)*radial + beta*d
    jets = {7: radial, 8: third, 9: zero}
    angular = -replace(rows[1], jets)/16
    rates[4] = angular-beta*radial-r*d-2*dx*d
    jets[9] = angular
    return rates, -replace(rows[2], jets)/32


def stationary_shape(rates):
    """beta-r=2(L+1) makes the frozen shape x/[L(W+x)^2] stationary."""
    images = {3: r + 2*(L+1)}
    v = [replace(z, images) for z in rates]
    angle = v[2] + 2*v[1] + (2*r+2*(W-L))*images[3]
    images[4] = angle
    v = [replace(z, images) for z in rates]
    equation = along(angle, v) - v[4]
    resultant = equation.resultant(along(equation, v), 2)
    shape = (8*chi-3)*(W-1)**2 + (48-64*chi)*L
    assert resultant == -fmpq(81, 128)*S*L*(W-1)*(W+1)**2*(W+4*L-1)**2*shape


def boundary_curves(rates, residual):
    """Verify the explicit boundary curves in the two invariant divisors."""
    for sign in (-1, 1):
        base = {1: zero, 3: 2 + sign*r}
        v = [replace(z, base) for z in rates]
        base[4] = sign*v[2] + (2*r+2*W)*base[3]
        v = [replace(z, base) for z in rates]
        angular = along(base[4], v) - v[4]
        third = replace(residual, base)
        for i, value in ((0, sign*one), (2, S*chi*(W+sign)/24)):
            specialize = {i: value}
            assert not replace(v[i]-along(value,v), specialize)
            assert not replace(angular, specialize) and not replace(third, specialize)
            angle = replace(base[4], specialize)
            expected = 4*(r+sign) if i == 0 else 4*W + S*chi*(-sign*W**2+4*W+5*sign)/24
            assert angle == expected
            assert not v[1]

    graphs = ((1, 0, 16*(2*L-1)*r-S*L*(2*L-4*chi+1)),
              (-1, 0, 32*r-S*(2*L-4*chi+1)),
              (-1, fmpq(1,16), 64*r-S*(4*L-8*chi+3)))
    for sign, scale, equation in graphs:
        beta0 = 2*(L+1) + sign*r + scale*S*L
        base = {0: -one, 3: beta0}
        v = [replace(z, base) for z in rates]
        angle = along(beta0, v) + (2*r-2*(L+1))*beta0
        base[4] = angle
        v = [replace(z, base) for z in rates]
        assert not v[0] and not along(equation, v) % equation
        assert not (along(angle, v)-v[4]) % equation and not replace(residual, base) % equation
        assert replace(angle, {2: zero, 5: zero}) == -4*(L+1)**2


def stationary_forcing(rates, residual, projective):
    """Impose X(r-r0)=0, recover beta and d, then eliminate the forcing S."""
    radial_value = L-W if projective else zero
    def fix(z):
        return replace(z, {2: radial_value})

    shear, length, radial, _, angle, scale = rates
    first = fix(radial) - along(radial_value, (shear, fix(length)))
    den = first.derivative(3)
    num = den*beta - first
    assert not den.derivative(3) and not num.derivative(3)
    # At den=0 substitute S=(16L-8)/L or -8/L; multiply the beta-free equation by L.
    singular_num = (16*L if projective else zero) - 8
    def at_singular(poly):
        slope = poly.derivative(5)
        assert not slope.derivative(5)
        return L*(poly-S*slope) + singular_num*slope

    assert not at_singular(den)
    singular = at_singular(num)
    vals = [replace(singular, {0: a*one, 1: b*one}) for a, b in ((2, 1), (3, 1), (4, 2))]
    assert vals[0].gcd(vals[1]).gcd(vals[2]) == one

    # The field multiplied by den differentiates polynomials in W,L,S without denominators.
    length0 = fix(length)
    coeff = length0.derivative(3)
    length_num = den*(length0-beta*coeff) + num*coeff
    def derivative(poly):
        return den*(shear*poly.derivative(0) + fix(scale)*poly.derivative(5)) + length_num*poly.derivative(1)

    angle_num = derivative(num)*den - num*derivative(den) + (2*radial_value+2*(W-L))*num*den**2
    def evaluate(poly):
        bdeg, ddeg = (int(poly.degrees()[i]) for i in (3, 4))
        height = bdeg + 3*ddeg
        groups = {}
        for e, value in poly.to_dict().items():
            key = tuple(0 if i in (3,4) else n for i, n in enumerate(e))
            groups.setdefault((int(e[3]), int(e[4])), {})[key] = value
        total = sum((ring.from_dict(part)*num**a*angle_num**b*den**(height-a-3*b)
                     for (a,b), part in groups.items()), zero)
        return total, height

    angle_rate, height = evaluate(fix(angle))
    observed = derivative(angle_num)*den - 3*angle_num*derivative(den)
    common = max(height, 5)
    eq = observed*den**(common-5) - angle_rate*den**(common-height)
    third, _ = evaluate(fix(residual))
    def remove_den(poly):
        assert poly
        while not poly % den:
            poly //= den
        return poly

    eq, third = map(remove_den, (eq, third))
    constraints = (eq, third, derivative(eq))
    degrees = tuple(int(z.degrees()[5]) for z in constraints)
    assert degrees == (6, 7, 7)
    for i, (wv, lv) in enumerate(((2,1), (3,1))):
        polys = [replace(z, {0: wv*one, 1: lv*one}) for z in constraints]
        assert tuple(int(z.degrees()[5]) for z in polys) == degrees
        u, v, w = (a.resultant(b, 5) for a, b in combinations(polys, 2))
        common_factor = u.gcd(v).gcd(w)
        offset = ((chi+4, chi+fmpq(7,4)) if projective else (chi-15, chi+fmpq(19,4)))[i]
        assert common_factor == offset**(14 if projective and i else 13)


if __name__ == "__main__":
    flow, residual = endpoint()
    stationary_shape(flow)
    boundary_curves(flow, residual)
    for projected in (False, True):
        stationary_forcing(flow, residual, projected)
    print("Physical cubic-contact equations exclude stationary shape and both stationary forcing scales.")
