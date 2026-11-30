"""First physical correction at the generic complex zero-strain direction."""

from itertools import combinations

from flint import fmpq_mpoly_ctx, nmod_mpoly_ctx

from planar_axis_certificate import k1, m, names, ring as physical_ring, w as shear
from spatial_contact_certificate import physical_strain_rows, strain_derivative, torsion_index
from spatial_homogeneous_certificate import (
    c, d, e, f, l, m as M, o, r, ring as frame, strain_norm, w, z,
)
from spatial_null_valuation_certificate import weight_part
from spatial_real_boundary_certificate import det


def framed(poly, divide):
    """Return the numerator in the free moving frame and its Z-denominator exponent."""
    first = (l, r*l-o*M, c*l-d*M, e*l-f*M)
    second = (M, o*l+r*M, d*l+c*M, f*l+e*M)
    terms = poly.to_dict()
    padding = max([0]+[(int(ex[1])-int(ex[0]))//2 for ex in terms])
    result = frame.constant(0)
    for ex, coeff in terms.items():
        assert not any(ex[7:torsion_index]) and not any(ex[torsion_index+4:])
        power = int(ex[0]-ex[1])
        assert power % 2 == 0
        term = coeff*z**(padding+power//2)*w**int(ex[2])
        for j in range(4):
            term *= first[j]**int(ex[3+j])*second[j]**int(ex[torsion_index+j])
        result += term
    return (result/strain_norm if divide else result), padding


def equivalent_rows(rows):
    D, F, T = rows
    return D, F+k1*D, T+k1*shear*strain_derivative(D)


def regular_section(rows):
    """Construct the k=0 invariant section through first order for every profile."""
    equivalent = equivalent_rows(rows)
    base = fmpq_mpoly_ctx.get(("x", "W", "L", "inv", "s"))
    x, W, L, inv, s = base.gens()
    zero = base.constant(0)
    relation = inv*(4*L+W-x)-1

    def reduced(poly):
        return (poly % (s*s)) % relation

    numer = L*(W+x)
    rho = reduced(-numer*inv+4*s*numer*inv*inv/3)
    beta = rho+2*(L+x+s)
    dx, dw, dl = 2*x*(W-L), W*W+x*x+2*x*L, -2*L*(L+x+s)
    rates = (dx, dw, dl, -inv*inv*(4*dl+dw-dx), zero)

    def along(poly):
        return reduced(sum((poly.derivative(i)*a for i, a in enumerate(rates)), zero))

    cc, dd = reduced(along(rho)+rho*rho+beta*beta), reduced(along(beta)+2*rho*beta)
    ee, ff = reduced(along(cc)+rho*cc+beta*dd), reduced(along(dd)+beta*cc+rho*dd)
    coordinates = (W, L, L, rho, beta, base.constant(1), cc, dd, ee, ff)
    for raw, modified, height in zip(rows, equivalent, (4, 5, 7)):
        top = framed(weight_part(raw, height), True)
        regular = framed(weight_part(modified, height-1)/m, True)
        pad = max(top[1], regular[1])
        parts = [zero, zero]
        for (poly, den), phase_shift, prefactor in ((top, 0, base.constant(1)), (regular, -1, s)):
            for ex, coefficient in poly.to_dict().items():
                assert not ex[6]
                power = int(ex[0])-den
                phase = -power+int(ex[3]-ex[5]-ex[8]-ex[10])+phase_shift
                term = reduced(coefficient*prefactor*x**(pad+power))
                for n, coord in zip(ex[1:], coordinates):
                    if n:
                        term = reduced(term*coord**int(n))
                parts[phase % 2] += (-1)**((phase % 4)//2)*term
        assert all(not reduced(value) for value in parts)


endpoint_ring = fmpq_mpoly_ctx.get(
    ("Z","invZ","W","L","rho","omega","Y","k","c","d","e","f","eps","sigma")
)


def endpoint_reduce(poly):
    Z, iZ, *_, eps, sigma = endpoint_ring.gens()
    return ((poly % (eps*eps)) % (Z*iZ-1)) % (sigma*sigma+1)


def endpoint_derivative(poly, field):
    terms = (poly.derivative(j)*rate for j, rate in enumerate(field) if rate)
    return endpoint_reduce(sum(terms, endpoint_ring.constant(0)))


def resolved_endpoint_system(rows, profile, *, leading_only=False):
    """Resolve D,D',F at N=0 and return the physical field and third-row residual."""
    ring = endpoint_ring
    Z, iZ, W, L, rho, omega, Y, k, cc, dd, ee, ff, eps, sigma = ring.gens()
    zero = ring.constant(0)

    def sub(poly, values):
        return endpoint_reduce(poly.compose(*(values.get(j, g) for j, g in enumerate(ring.gens()))))

    images = list(physical_ring.gens())
    for j in range(9, torsion_index):
        images[j] = physical_ring.constant(profile.get(names[j], 0))
    mass, h03 = profile.get("m", 0), profile.get("h03", 0)
    eta_inverse = (mass**2+3*sigma*h03)/(mass**4+9*h03**2)
    coordinates = (Z,W,L,sigma*L,rho,omega,Y,cc,dd,ee,ff)

    def at_null(poly, divide):
        numerator, den = framed(poly, divide)
        out = zero
        for ex, coeff in numerator.to_dict().items():
            term = ring.constant(coeff)
            for power, coord in zip(ex, coordinates):
                if power:
                    term *= coord**int(power)
            out += term
        return endpoint_reduce(out*iZ**den)

    equations = []
    for raw, height in zip(equivalent_rows(rows), (4, 5, 7)):
        physical = raw.compose(*images)
        top = at_null(weight_part(physical, height), True)
        singular = at_null(weight_part(physical, height-2), False)
        equation = top+k*eta_inverse*singular
        if not leading_only:
            regular = at_null(weight_part(physical, height-1), True)
            mixed = at_null(weight_part(physical, height-3), False)
            equation += eps*(regular+k*eta_inverse*mixed)
        equations.append(endpoint_reduce(equation))
    D, F, T = equations
    field = [2*Z*(W-L), -2*iZ*(W-L), W*W-Z*Z+2*Z*sigma*L, L*(rho-sigma*omega),
             cc-rho*rho+omega*omega, dd-2*rho*omega, zero, -2*rho*k,
             ee-rho*cc+omega*dd, ff-omega*cc-rho*dd, zero, zero, zero, zero]
    assert D.derivative(8) == -16
    c0 = sub(D, {8:zero})/16
    dD = endpoint_derivative(D, field)
    assert dD.derivative(10) == -16 and F.derivative(11) == 16
    e0 = sub(dD, {8:c0,10:zero})/16
    f0 = -sub(F, {8:c0,10:e0,11:zero})/16
    solved = {8:c0,10:e0,11:f0}
    shift = endpoint_reduce(2*rho*omega+((W+L)*omega+(3*W+16*L-7*rho)*sigma*L+9*Z*W-28*Z*L)/2)
    field = [sub(rate, solved) for rate in field]
    field[6] = endpoint_reduce(field[9]-endpoint_derivative(shift, field))
    field = [sub(rate, {9:Y+shift}) for rate in field[:8]]+[zero]*6
    remainder = sub(-iZ*sub(T, solved)/32, {9:Y+shift})
    return field, remainder


def resolved_endpoint_rows(rows, profile, order=5, *, leading_only=False):
    """Prolong the third-row residual through first order in epsilon."""
    field, remainder = resolved_endpoint_system(rows, profile, leading_only=leading_only)
    residuals = [remainder]
    for _ in range(order):
        residuals.append(endpoint_derivative(residuals[-1], field))
    return residuals


def generic_slope(rows):
    """Bound the common-root length by an exact modular specialization."""
    prime, sigma = 1009, 469
    assert (sigma*sigma+1) % prime == 0

    def inv(n):
        return pow(n, -1, prime)

    residuals = resolved_endpoint_rows(rows, {"m": 1})
    line = nmod_mpoly_ctx.get(("k",), prime)
    kk, = line.gens()
    # x=σZ=1, W=2, L=1 on the existing characteristic family.
    rr = -3*inv(5)*(1-kk)
    beta = rr+4
    angle = (15-5*rr-4*rr*rr-3*kk)*inv(2)
    iunit = (-sigma) % prime
    values = [line.constant(a) for a in (iunit, inv(iunit), 2, 1)]
    values += [rr, -sigma*beta, -sigma*angle, kk]+[line.constant(0)]*5
    values.append(line.constant(sigma))
    powers = {}

    def evaluate(poly):
        out = line.constant(0)
        for ex, coefficient in poly.to_dict().items():
            term = line.constant(int(coefficient.p)*inv(int(coefficient.q)) % prime)
            for j, power in enumerate(ex):
                if power:
                    key = (j, int(power))
                    if key not in powers:
                        powers[key] = values[j]**int(power)
                    term *= powers[key]
                    if not term:
                        break
            out += term
        return out

    assert all(not evaluate(row) for row in residuals)
    matrix = [[evaluate(row.derivative(j)) for j in (12,4,5,6)] for row in residuals]
    minors = [det([matrix[i] for i in indices], line.constant(1)) for indices in combinations(range(6),4)]
    assert minors[0] % (kk*kk) == 655*kk and minors[0].degrees() == (7,)
    common = minors[0]
    for other in minors[1:]:
        common = common.gcd(other)
    assert common == kk*(kk-1)**2
    print("The regular variation vanishes, the mixed slope is nonzero, and the six-row endpoint gcd is k(k-1)^2.")


if __name__ == "__main__":
    physical = physical_strain_rows()
    regular_section(physical)
    generic_slope(physical)
