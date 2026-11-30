"""Physical arclength Taylor test on both generic ramification-three-halves sheets."""

from math import factorial

from flint import nmod_mat, nmod_mpoly_ctx

from planar_axis_certificate import names, ring as physical
from spatial_contact_certificate import grading, physical_strain_rows, torsion_index
from spatial_null_first_correction import framed
from spatial_null_valuation_certificate import weight_part


prime, sigma, scale = 1009, 469, 235
base = nmod_mpoly_ctx.get(("s", "t"), prime)
s, t = base.gens()
zero, one = base.constant(0), base.constant(1)


def inverse_number(n):
    return pow(n, -1, prime)


def coefficient(poly, order):
    return int(poly.to_dict().get((0, order), 0)) % prime


def physical_weights():
    images = list(physical.gens())
    for j in range(9, torsion_index):
        images[j] = physical.constant(int(names[j] == "m"))
    result = []
    for raw, height in zip(physical_strain_rows(), (4, 5, 7)):
        raw = raw.compose(*images)
        lowest = min(grading(ex)[2]//2 for ex in raw.to_dict())
        parts = []
        for j in range(height-lowest+1):
            part = weight_part(raw, height-j)
            if not part:
                continue
            numerator, padding = framed(part, divide=(j < 2))
            terms = []
            for ex, value in numerator.to_dict().items():
                powers = tuple((i, int(n)) for i, n in enumerate(ex) if n)
                terms.append((powers, int(value.p)*inverse_number(int(value.q)) % prime))
            parts.append((j, padding, terms))
        result.append(parts)
    return result


def remainders(rows, initial_n, angular, precision, audit=False, *, endpoint_epsilon=None, last=5):
    """Arclength derivatives with N=normal_scale*n and epsilon²/N regular up to n inverse."""
    s_mod, t_mod = s**(last+2), t**(precision+1)
    if endpoint_epsilon is None:
        epsilon, normal_scale, relative = scale*t*t, t**3, scale*scale*t
    else:
        epsilon, normal_scale, relative = endpoint_epsilon, endpoint_epsilon**2, one

    def red(poly):
        return (poly % s_mod) % t_mod

    def at_s(poly, j):
        return base.from_dict({(0, int(ex[1])): a for ex, a in poly.to_dict().items() if ex[0] == j})

    def inv(poly):
        value = base.constant(inverse_number(int(poly(0, 0))))
        for _ in range((last+precision+4).bit_length()):
            value = red(value*(2-red(poly*value)))
        return value

    Z, W, L, n = 540*one, 2*one, one, initial_n
    rho, omega, d = angular

    def row(which, c, d, e, f):
        M = red(sigma*(L-normal_scale*n))
        coords = (Z, W, L, M, rho, omega, zero, c, d, e, f)
        powers = {}

        def power(i, exponent):
            if (i, exponent) not in powers:
                powers[i, exponent] = red(coords[i]**exponent)
            return powers[i, exponent]

        den, iz = inv(red(n*(2*L-normal_scale*n))), inv(Z)
        value = zero
        for j, padding, terms in rows[which]:
            weight = red(epsilon**j if j < 2 else relative*epsilon**(j-2))
            if not weight:
                continue
            multiplier = red(weight*iz**padding*(den if j >= 2 else one))
            part = zero
            for factors, scalar in terms:
                prod = one
                for i, exponent_i in factors:
                    factor = power(i, exponent_i)
                    if not factor:
                        prod = zero
                        break
                    prod = red(prod*factor)
                part += scalar*prod
            value += red(multiplier*part)
        return red(value)

    c = inverse_number(16)*row(0, zero, zero, zero, zero)
    e, f = zero, zero
    for j in range(last+1):
        M = red(sigma*(L-normal_scale*n))
        rates = (2*Z*(W-L), W*W-Z*Z+2*Z*M, rho*L-omega*M, (rho+sigma*omega)*n,
                 c-rho*rho+omega*omega, d-2*rho*omega)
        step = inverse_number(j+1)*s**(j+1)
        Z,W,L,n,rho,omega = [v+step*at_s(red(rate),j) for v,rate in zip((Z,W,L,n,rho,omega),rates)]
        c = red(inverse_number(16)*row(0, zero, zero, zero, zero))
        e += s**j*at_s(red(c.derivative(0)+rho*c-omega*d), j)
        f += s**j*at_s(red(-inverse_number(16)*row(1,c,d,e,zero)), j)
        d += step*at_s(red(f-omega*c-rho*d), j)
    if audit:
        for residual in (row(0,c,d,e,f), row(1,c,d,e,f),
                         red(c.derivative(0)+rho*c-omega*d-e), red(d.derivative(0)+omega*c+rho*d-f)):
            assert not residual % (s**(last+1))
    last_row = red(-inverse_number(32)*inv(Z)*row(2,c,d,e,f))
    return [factorial(j)*at_s(last_row, j) for j in range(last+1)]


def verify():
    rows = physical_weights()
    # x=σZ=1, L=1, W=2. These are the unshifted (rho,omega,d) at k=N=epsilon=0.
    initial = [q*one for q in (403,827,293)]
    sample_n = 739*one
    original = remainders(rows, sample_n, initial, 1)
    columns = []
    for i in range(3):
        moved = initial.copy()
        moved[i] += t
        new = remainders(rows, sample_n, moved, 1)
        columns.append([coefficient(a-b,1) for a,b in zip(new[:3],original[:3])])
    jac = nmod_mat([list(j) for j in zip(*columns)],prime)
    assert jac == nmod_mat([[495,670,265],[978,63,896],[998,821,884]],prime)
    solve = jac.inv()
    # psi'(0)=-655/911. The leading link gives n0²=scale³ psi'(0)/(2L).
    square = -pow(scale,3,prime)*655*inverse_number(2*911) % prime
    assert {a for a in range(prime) if a*a % prime == square} == {739,270}
    for n0,n2,fail4,fail5 in ((739,61,857,473),(270,948,152,536)):
        n = n0*one+644*t+n2*t*t
        angular = initial.copy()
        for j in range(1,6):
            current = remainders(rows, n, angular, j)
            rhs = nmod_mat([[-coefficient(a,j)] for a in current[:3]],prime)
            correction = solve*rhs
            angular = [a+int(correction[i,0])*t**j for i,a in enumerate(angular)]
        actual = remainders(rows,n,angular,5,audit=True)
        assert actual == [zero,zero,zero,zero,fail4*t**5,fail5*t**5]
    print("Both three-halves sheets fail the fourth and fifth arclength prolongations at order five.")


if __name__ == "__main__":
    verify()
