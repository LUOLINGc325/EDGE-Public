"""Transverse jets of the cubic-contact boundary over the full curve and profile field."""

from flint import fmpq, fmpq_mpoly_ctx

from spatial_null_cubic_endpoint import L, S, r, along, endpoint
from spatial_null_regular_exclusion import truncated_local_length


jet = fmpq_mpoly_ctx.get(("a","ia","s","chi","n0","n1","n2","n3"))
a, ia, s, chi, *normals = jet.gens()
zero, one = jet.constant(0), jet.constant(1)
coefficients = fmpq_mpoly_ctx.get(("a","s","chi"))


def truncate(poly, order):
    """Reduce a*ia=1 and the (order+1)-st power of the transverse maximal ideal."""
    terms = {}
    for e,c in poly.to_dict().items():
        if sum(e[4:]) > order:
            continue
        key = list(e)
        common = min(key[:2])
        key[0] -= common
        key[1] -= common
        key = tuple(key)
        terms[key] = terms.get(key,0)+c
    return jet.from_dict(terms)


def curve_coordinates(curve, field):
    """Return the tangent coordinate index, its scale, and the center in the physical frame."""
    if curve in ("W=-1","W=1"):
        sign = 1 if curve == "W=1" else -1
        return 2, 1, [sign*one,zero,a,2+sign*a,4*(a+sign),s,chi,*([zero]*5)]
    if curve == "chi=0":
        return 0, 1, [a,zero,zero,2*one,4*a,s,zero,*([zero]*5)]

    # On U=0 use a=2L-1. Only the first graph needs a reciprocal.
    length = (a+1)/2
    scale = fmpq(1,16) if curve == "minus shifted" else 0
    if curve == "plus":
        sign = 1
        radial = truncate(s*length*(2*length-4*chi+1)*ia/16,0)
    elif curve == "minus":
        sign = -1
        radial = s*(2*length-4*chi+1)/32
    elif curve == "minus shifted":
        sign = -1
        radial = s*(4*length-8*chi+3)/64
    else:
        raise ValueError(curve)
    beta = 2*(length+1) + sign*radial + scale*s*length
    center = [-one,length,radial,beta,zero,s,chi,*([zero]*5)]
    beta_formula = 2*(L+1) + sign*r + scale*S*L
    angle = along(beta_formula,field) + (2*r-2*(L+1))*beta_formula
    center[4] = truncate(angle.compose(*center),0)
    return 1, 2, center


def normal_jets(curve, order, field, residual, last_derivative=8):
    tangent, tangent_scale, center = curve_coordinates(curve, field)
    transverse = tuple(i for i in range(5) if i != tangent)
    images = list(center)
    for i, n in zip(transverse, normals):
        images[i] += n
    rates = [truncate(f.compose(*images),order) for f in field]
    da = tangent_scale*rates[tangent]
    base_rates = (da,truncate(-ia**2*da,order),rates[5],zero)
    def center_velocity(poly):
        return sum((poly.derivative(j)*v for j,v in enumerate(base_rates) if v),zero)

    normal_rates = [truncate(rates[i]-center_velocity(center[i]),order) for i in transverse]
    assert not any(truncate(v,0) for v in normal_rates)

    def bands(poly):
        groups = [{} for _ in range(order+1)]
        for e,c in poly.to_dict().items():
            groups[sum(e[4:])][e] = c
        return [jet.from_dict(group) for group in groups]

    velocities = [bands(f) for f in (*base_rates,*normal_rates)]
    rows = [truncate(residual.compose(*images),order)]
    assert not truncate(rows[0],0)
    for _ in range(last_derivative):
        out = [zero]*(order+1)
        for weight, part in enumerate(bands(rows[-1])):
            for i, speed in enumerate(velocities):
                derivative = part.derivative(i)
                if not derivative:
                    continue
                shift = weight-int(i>=4)
                for j, v in enumerate(speed):
                    if v and shift+j<=order:
                        out[shift+j] += v*derivative
        rows.append(sum((truncate(f,order) for f in out),zero))

    # A row-wise power of the curve parameter clears the sole possible denominator.
    result = []
    for row in rows:
        terms = row.to_dict()
        offset = max((e[1] for e in terms), default=0)
        groups = {}
        for e,c in terms.items():
            groups.setdefault(tuple(map(int,e[4:])),{})[(e[0]+offset-e[1],e[2],e[3])] = c
        result.append({e:coefficients.from_dict(group) for e,group in groups.items()})
    return result


if __name__ == "__main__":
    flow, residual = endpoint()
    cases = (("W=-1",5,14), ("W=1",4,7), ("minus",1,2), ("minus shifted",1,2),
             ("plus",4,11), ("chi=0",1,3))
    for curve, order, expected in cases:
        # At the plus graph the first four equations already generate a
        # differential ideal in the truncated transverse ring. Compare with
        # the fifth equation to verify closure under the physical derivation.
        stable = curve == "plus"
        rows = normal_jets(curve, order, flow, residual, 4 if stable else 8)
        length = truncated_local_length(rows, order, (2,3), coefficients, verify_stability=stable)
        assert length == expected, (curve, length)
    print("The cubic endpoint boundary accounts for 102 degrees generically and 104 at chi=0.")
