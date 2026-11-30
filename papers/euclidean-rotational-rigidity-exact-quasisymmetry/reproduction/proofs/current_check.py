"""Recompute a flux-surface obstruction from the published Cartesian field.

Uses python-flint (Arb) for certified enclosures of field and curl components.
"""
from flint import acb, arb, ctx


def strength_and_current(sigma, endpoint, epsilon, axis_parameter, vertical_scale):
    h = (4 * sigma**2 + epsilon**2).sqrt()
    a = ((h - epsilon) / 2).sqrt()
    b = ((h + epsilon) / 2).sqrt()
    imaginary = acb(0, 1)
    omega, branch = (acb(a), acb(b)) if endpoint == "x" else (imaginary*b, -imaginary*a)
    argument = omega*branch + arb.pi()/2 - axis_parameter
    sine, cosine = argument.sin(), argument.cos()
    horizontal = imaginary*sine/(2*branch)
    vertical = cosine.real/vertical_scale

    # Differentiate the Cartesian fields before restricting the three positions to z=0.
    dh, dv = [], []
    for omega_derivative in [acb(1), imaginary]:
        branch_derivative = omega.conjugate()*omega_derivative.conjugate()/branch
        argument_derivative = omega_derivative*branch + omega*branch_derivative
        dh.append(imaginary*(cosine*argument_derivative/branch -
                             sine*branch_derivative/branch**2)/2)
        dv.append((-sine*argument_derivative).real/vertical_scale)
    horizontal_z = -imaginary*vertical_scale*horizontal
    curl = [dv[1] - horizontal_z.imag, horizontal_z.real - dv[0],
            dh[0].imag - dh[1].real]
    field = [horizontal.real, horizontal.imag, vertical]
    return sum(v*v for v in field), sum(a*b for a,b in zip(field, curl))


def verify():
    ctx.prec = 160
    epsilon, center, scale = arb(2), arb(1), arb(1)
    radius = arb(1)/20
    angle = radius.asin()
    points = [(center+angle, "x"), (center+angle, "y"), (center-angle, "x")]
    (q0, u0), (q1, u1), (q2, u2) = [
        strength_and_current(s, end, epsilon, center, scale) for s, end in points]
    determinant = (q1-q0)*(u2-u0)-(q2-q0)*(u1-u0)
    assert not determinant.contains(0)
    print(f"2*psi = 1/400, Cartesian determinant = {determinant.str(18)}")


if __name__ == "__main__":
    verify()
