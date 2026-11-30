"""Nonzero real strain in the weak-curvature transition of the physical axis equations."""

import argparse
import subprocess

from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx

from planar_axis_certificate import h03, m, ring as physical_ring, torsions
from spatial_contact_certificate import forcing, grading, physical_strain_rows, slope_jets, torsion_index
from spatial_real_boundary_certificate import det


frame = fmpq_mpoly_ctx.get(("Z", "iZ", "W", "rho", "omega", "Y", "K", "c", "d", "e", "f", "U", "V", "t"))
z, iz, w, rho, omega, y, forced, c, d, e, f, u, v, t = frame.gens()
zero, one = frame.constant(0), frame.constant(1)


def reduce_frame(poly):
    return (poly % (t*t)) % (z*iz-1)


def substitute(poly, replacements):
    return reduce_frame(poly.compose(*(replacements.get(i, a) for i, a in enumerate(frame.gens()))))


def differentiate(poly, field):
    return reduce_frame(sum((poly.derivative(i)*rate for i, rate in enumerate(field) if rate), zero))


def in_frame(poly, linear):
    """Quadratic invariants use the frame of B. Linear sources use B/|B|²."""
    first = (u, rho*u-omega*v, c*u-d*v, e*u-f*v) if linear else (one, rho, c, e)
    second = (v, omega*u+rho*v, d*u+c*v, f*u+e*v) if linear else (zero, omega, d, f)
    result = zero
    for ex, coefficient in poly.to_dict().items():
        assert not any(ex[7:torsion_index]) and not any(ex[torsion_index+4:])
        power = int(ex[0]-ex[1])
        assert power % 2 == 0
        term = coefficient*(z if power >= 0 else iz)**abs(power//2)*w**int(ex[2])
        for j in range(4):
            term *= first[j]**int(ex[3+j])*second[j]**int(ex[torsion_index+j])
        result += term
    return reduce_frame(result)


def physical_first_correction(rows):
    """Extract every term of order sqrt(epsilon) with the full profile symbolic."""
    equations = []
    for raw, height, quadratic in zip(rows, (4, 5, 7), forcing(rows)):
        coefficients = {}
        for ex, coefficient in raw.to_dict().items():
            count, _, double_weight = grading(ex)
            order = 2*(height-3)-double_weight+3*count
            assert order >= 0
            if order == 1:
                assert count == 1
                coefficients[ex] = coefficient
        linear = physical_ring.from_dict(coefficients)
        images = list(physical_ring.gens())
        images[physical_ring.names().index("m")] = physical_ring.constant(1)
        images[physical_ring.names().index("h03")] = physical_ring.constant(0)
        unit = linear.compose(*images)
        rotated = sum((slope_jets[j]*unit.derivative(torsion_index+j) -
                       torsions[j]*unit.derivative(3+j) for j in range(4)), physical_ring.constant(0))
        assert linear == m*m*unit+3*h03*rotated
        equations.append(in_frame(quadratic, False)+t*in_frame(unit, True))
    equations[0] += 16*forced
    equations[1] = reduce_frame(equations[1]-80*forced*(z+w*w*iz)/3)
    return equations


def base_field():
    return [2*z*w, -2*iz*w, w*w-z*z, c-rho*rho+omega*omega, d-2*rho*omega,
            zero, -2*rho*forced, e-rho*c+omega*d, f-omega*c-rho*d, zero, zero,
            -rho*u-omega*v, omega*u-rho*v, zero]


def solve_field(equations, field):
    """Use the fixed unperturbed Y translation for all first variations."""
    D, F, T = equations
    assert D.derivative(7) == -16
    c0 = substitute(D, {7: zero})/16
    dD = differentiate(D, field)
    assert dD.derivative(9) == -16 and F.derivative(10) == 16
    e0 = substitute(dD, {7: c0, 9: zero})/16
    f0 = -substitute(F, {7: c0, 9: e0, 10: zero})/16
    solved = {7: c0, 9: e0, 10: f0}
    quadratic = reduce_frame(-iz*substitute(T, solved)/32)
    base = substitute(quadratic, {13: zero})
    assert base.derivative(8).derivative(8) == 2
    shift = -substitute(base.derivative(8), {8: zero})/2
    field = [substitute(rate, solved) for rate in field]
    field[5] = field[8]-differentiate(shift, field)
    return [substitute(rate, {8: y+shift}) for rate in field], substitute(quadratic, {8: y+shift})


def physical_field(rows):
    return solve_field(physical_first_correction(rows), base_field())


normal = fmpq_mpoly_ctx.get(("x", "r", "q", "b", "k"))
x, r, q, b, k = normal.gens()
h = (1+x*x)/2
rates = (-2*h, -2*r*r-3*x*r-q+k, b-3*x*q-2*r*q+r-x*k,
         -(r*r+q*q-h*k)-(4*x+2*r)*b, -(4*x+2*r)*k+3*b/2)


def along(poly):
    return sum((poly.derivative(i)*rate for i, rate in enumerate(rates)), normal.constant(0))


def normal_constraints(field, constraint):
    nzero, unit = normal.constant(0), normal.constant(1)
    beta = q+2
    normalized_k = k-3*(x*r+q)/2
    normalized_y = b+r-3*x/2-3*x*q/2-2*r*q-x*k
    values = [unit, unit, x, r, beta, normalized_y, normalized_k]+[nzero]*7
    for j, (coord, degree) in enumerate(((x, 1), (r, 1), (beta, 1),
                                         (normalized_y, 2), (normalized_k, 2)), 2):
        assert along(coord) == field[j].compose(*values)-2*degree*x*coord
    rows = [constraint.compose(*values)]
    for _ in range(4):
        rows.append(along(rows[-1]))
    branch = (x, -x, h-1, nzero, h)
    assert all(not row.compose(*branch) for row in rows)
    assert all(not (along(coord)-rate).compose(*branch) for coord, rate in zip(branch, rates))
    point = (0, 0, fmpq(-1, 2), 0, fmpq(1, 2))
    jac = fmpq_mat([[row.derivative(j)(*point) for j in range(1, 5)] for row in rows[:4]])
    assert jac.det() == fmpq(-2477475, 32768)
    return rows


def exact_section(rows, singular):
    """Verify both ideal inclusions over Q at x=0 using Singular."""
    section = fmpq_mpoly_ctx.get(("r", "q", "b", "k"))
    values = (section.constant(0), *section.gens())
    source = ",".join(str(row.compose(*values)).replace(" ", "") for row in rows)
    commands = [
        "ring base=0,(r,q,b,k),dp;", "option(redSB,intStrategy);",
        "ideal I="+source+";", "ideal H=b,2*k^2-k,2*q*k+k,r*k,2*r^2+2*q^2-k;",
        'if(size(reduce(H,std(I)))==0 && size(reduce(I,std(H)))==0){print("SECTION_VERIFIED");}',
        "quit;",
    ]
    run = subprocess.run([singular, "--no-stdlib", "-q"], input="\n".join(commands)+"\n",
                         capture_output=True, text=True, check=True)
    assert "SECTION_VERIFIED" in run.stdout.splitlines(), run.stdout+run.stderr


def lift_obstruction(field, first):
    rows = [first]
    for _ in range(6):
        rows.append(differentiate(rows[-1], field))
    line = fmpq_mpoly_ctx.get(("x",))
    ratio, = line.gens()
    unit, nil = line.constant(1), line.constant(0)
    invariant = 1+ratio*ratio
    branch = (unit, unit, ratio, -ratio, 1+invariant/2, -3*ratio-ratio*invariant/4,
              5*invariant/4, nil, nil, nil, nil, nil, nil, nil)
    assert all(not row.compose(*branch) for row in rows)
    jac = [[row.derivative(j).compose(*branch) for j in (3, 4, 5, 6)]+
           [row.derivative(13).derivative(j).compose(*branch) for j in (11, 12)] for row in rows]
    consecutive = det(jac[:6], unit)
    alternate = det(jac[:5]+[jac[6]], unit)
    assert consecutive(0) == fmpq(-2763441812175, 67108864)
    assert consecutive.gcd(alternate) == invariant**17
    print("Seven physical jets exclude lifting the nonzero forced branch for every real W/Z.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--singular", metavar="BINARY", default="Singular")
    args = parser.parse_args()
    field, constraint = physical_field(physical_strain_rows())
    exact_section(normal_constraints(field, constraint), args.singular)
    lift_obstruction(field, constraint)
