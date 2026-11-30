"""Exact radial and shape stationarity tests in the leading forced null system."""

from flint import fmpq_mpoly_ctx

from planar_axis_certificate import names, ring as physical_ring
from spatial_contact_certificate import physical_strain_rows, torsion_index
from spatial_null_first_correction import framed
from spatial_null_valuation_certificate import weight_part


def verify_drift(rows, *, fixed_shape):
    ring = fmpq_mpoly_ctx.get(("x", "ix", "W", "L", "rho", "k"))
    x, ix, W, L, rho, k = ring.gens()
    zero = ring.constant(0)
    numerator, denominator = L*(W+x), 4*L+W-x
    graph = rho*denominator+(1-k)*numerator

    def reduced(poly):
        return poly % (x*ix-1)

    if fixed_shape:
        radial = rho
        beta = rho+2*(L+x)
        radial_rate = graph/2-2*rho*rho
    else:
        radial = zero
        beta = 2*(L+x)+(1-k)*numerator*ix
        radial_rate = zero
    field = (2*x*(W-L), -2*ix*(W-L), W*W+x*x+2*x*L, L*(radial-beta),
             radial_rate, -2*radial*k)

    def along(poly):
        return reduced(sum((poly.derivative(j)*rate for j, rate in enumerate(field)), zero))

    c = reduced(radial_rate+radial*radial+beta*beta)
    sigma_d = reduced(along(beta)+2*radial*beta)
    e = reduced(along(c)+radial*c+beta*sigma_d)
    sigma_f = reduced(along(sigma_d)+beta*c+radial*sigma_d)
    coordinates = (W,L,L,radial,beta,zero,c,sigma_d,e,sigma_f)
    residuals = []
    for row, height in zip(rows[:2], (4, 5)):
        parts = [zero, zero]
        for shift in (0, 2):
            poly, den = framed(weight_part(row, height-shift), shift == 0)
            for ex, coeff in poly.to_dict().items():
                power = int(ex[0])-den
                phase = (-power+ex[3]-ex[5]-ex[8]-ex[10]) % 4
                term = ring.constant(coeff)*(-1)**(phase//2)*(x if power >= 0 else ix)**abs(power)
                if shift:
                    term *= k
                for degree, coord in zip(ex[1:], coordinates):
                    if degree:
                        term = reduced(term*coord**int(degree))
                parts[phase % 2] += term
        # The row phases are fixed; both conjugate characteristics satisfy the same zeros.
        real, imaginary = (reduced(q) for q in parts)
        assert not real or not imaginary
        residuals.append(real+imaginary)
    assert not residuals[0]
    if fixed_shape:
        assert not reduced(residuals[1]-72*(x-W)*graph)
    else:
        predicted = 8*L**2*(W+x)**3*(k-1)**2*(4*L*(k-1)-x)*ix**3
        assert not reduced(residuals[1]-predicted)
        # On 4L(k-1)=x, the logarithmic rate of L/x is -7(W+x)/4.
        rate = reduced(radial-beta-2*(W-L))
        assert not reduced(rate+7*(W+x)/4-(W+x)*ix*(4*L*(k-1)-x)/4)


if __name__ == "__main__":
    # The lowest characteristic source is eta times a universal polynomial.
    # The profile m=1, h03=0 extracts it with eta=1.
    substitution = [physical_ring.constant(int(name == "m")) if 9 <= j < torsion_index else gen
                    for j, (name, gen) in enumerate(zip(names, physical_ring.gens()))]
    physical = [q.compose(*substitution) for q in physical_strain_rows()]
    verify_drift(physical, fixed_shape=True)
    verify_drift(physical, fixed_shape=False)
    print("Both stationary characteristic drifts force the previously excluded endpoint graph.")
