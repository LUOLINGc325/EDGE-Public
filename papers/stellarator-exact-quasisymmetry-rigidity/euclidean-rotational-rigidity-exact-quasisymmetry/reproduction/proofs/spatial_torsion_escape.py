"""Exact transverse checks when torsion dominates curvature, shear and slope."""

import argparse
import subprocess

from flint import fmpq, fmpq_mpoly_ctx

from planar_axis_certificate import names
from spatial_contact_certificate import grading, physical_strain_rows, torsion_index
from spatial_homogeneous_certificate import build_system
from spatial_phase_poles import verify_large_slope_angular_limit, verify_large_slope_chart
from spatial_real_boundary_certificate import det


def section_basis(rows, singular):
    section = fmpq_mpoly_ctx.get(("r", "o", "y"))
    r, o, y = section.gens()
    zero, one = section.constant(0), section.constant(1)
    state = (zero, zero, zero, one, r, o, y, zero, zero, zero, zero)
    source = ",".join(str(row.compose(*state)) for row in rows[:7])
    equations = ("48*o*y-49*r+14*y,7*r*y-2*y^2,24*r*o-7*r+2*y,"
                 "49*r^2-4*y^2,1536*y^3+2401*r-686*y,49*o^3+196*o^2+64*y^2+98*o")
    commands = [
        "ring base=0,(r,o,y),dp;", "option(redSB,intStrategy);",
        "ideal I="+source+";", "ideal H="+equations+";",
        'if(size(reduce(H,std(I)))==0 && size(reduce(I,std(H)))==0){print("SECTION_VERIFIED");}',
        "quit;",
    ]
    run = subprocess.run([singular, "--no-stdlib", "-q"], input="\n".join(commands)+"\n",
                         capture_output=True, text=True, check=True)
    assert "SECTION_VERIFIED" in run.stdout.splitlines(), run.stdout+run.stderr


def rotating_roots(rows):
    ctx = fmpq_mpoly_ctx.get(("o", "v", "b"))
    o, v, b = ctx.gens()
    zero, one = ctx.constant(0), ctx.constant(1)
    state = (zero, zero, zero, one, zero, o, zero, zero, zero, zero, zero)
    relation = o*o+4*o+2
    def at(poly):
        return poly.compose(*state) % relation
    matrix = [[at(row.derivative(k)) for k in (4, 5, 6)]
              + [at(row.derivative(0))+v*at(row.derivative(1))+b*at(row.derivative(2))]
              for row in rows[:4]]
    transverse = det(matrix, one) % relation
    assert transverse == 795648*o+445440 and transverse.gcd(relation) == 1


def stationary_root(rows):
    ctx = fmpq_mpoly_ctx.get(("t", "h", "v", "b"))
    t, h, v, b = ctx.gens()
    zero, one = ctx.constant(0), ctx.constant(1)
    # Give the curvature component h weight four, the radial rate t weight one.
    limit = 5
    def truncate(poly):
        return ctx.from_dict({ex: c for ex, c in poly.to_dict().items() if ex[0]+4*ex[1] <= limit})
    def evaluate(poly, state):
        result = zero
        for ex, coeff in poly.to_dict().items():
            term = ctx.constant(coeff)
            for exponent, value in zip(ex, state):
                if exponent:
                    term = truncate(term*value**int(exponent))
            result += term
        return result
    o = y = zero
    for degree in range(1, limit+1):
        state = (h, h*v, h*b, one, t, o, y, zero, zero, zero, zero)
        def correction(row):
            return ctx.from_dict({ex: c/2 for ex, c in evaluate(row, state).to_dict().items()
                                  if ex[0]+4*ex[1] == degree})
        o -= correction(rows[0])
        y -= correction(rows[1])
    state = (h, h*v, h*b, one, t, o, y, zero, zero, zero, zero)
    assert evaluate(rows[0], state) == evaluate(rows[1], state) == zero
    second = evaluate(rows[2], state)
    assert second == 3376*t**4-10*h-13*t*h*v
    third = evaluate(rows[3], state)
    assert third == -46336*t**5-166*t*h
    assert third.compose(t, fmpq(1688, 5)*t**4, v, b) == -fmpq(511888, 5)*t**5


def physical_center(raw_rows):
    """Keep all profile parameters and compute the first transverse physical coefficient."""
    ctx = fmpq_mpoly_ctx.get(("h", "j", "v", "c", "e", "f")+tuple(names[9:torsion_index]))
    h, j, v, c, e, f, *profile = ctx.gens()
    zero, one = ctx.constant(0), ctx.constant(1)
    A, m = profile[:2]
    d = (3*h*v+9*h*h*v)/2
    jets = (zero, zero, -d, -f, one, zero, c, e)

    def truncate(poly):
        return ctx.from_dict({ex: value for ex, value in poly.to_dict().items() if ex[0] <= 2})

    def strain_term(powers, derivative=None):
        powers = list(powers)
        term = one
        if derivative is not None:
            term = powers[derivative]*jets[derivative+1]
            powers[derivative] -= 1
        for power, value in zip(powers, jets):
            if power:
                term = truncate(term*value**int(power))
        return term

    def evaluate(row, height, differentiate=False):
        result = zero
        for ex, value in row.to_dict().items():
            z_power = (int(ex[0])-int(ex[1]))//2
            defect = height-grading(ex)[2]//2
            shear_power = int(ex[2])
            order = defect+z_power+shear_power
            assert order >= 0
            if order > 2:
                continue
            coeff = ctx.constant(value)*j**defect
            for power, parameter in zip(ex[9:torsion_index], profile):
                if power:
                    coeff *= parameter**int(power)
            powers = ex[3:7]+ex[torsion_index:torsion_index+4]
            base = h**order*v**shear_power
            if differentiate:
                # h'=2hW, (jh)'=0 and W'=2h+h²(v²-1+Aj²) at this state.
                rate = 2*z_power*h*v*base
                if shear_power:
                    rate += shear_power*h**order*v**(shear_power-1)*(2+h*(v*v-1+A*j*j))
                term = truncate(rate*strain_term(powers))
                for k, power in enumerate(powers):
                    if power:
                        assert k not in (3, 7)
                        term += truncate(base*strain_term(powers, k))
            else:
                term = truncate(base*strain_term(powers))
            result += coeff*term
        return result

    D = evaluate(raw_rows[0], 4)
    derivative_D = evaluate(raw_rows[0], 4, differentiate=True)
    F = evaluate(raw_rows[1], 5)
    T = evaluate(raw_rows[2], 7)
    state = list(ctx.gens())
    for index, row, pivot in ((3, D, -16), (4, derivative_D, -16), (5, F, 16)):
        assert row.derivative(index) == pivot
        state[index] = zero
        state[index] = truncate(-row.compose(*state)/pivot)
    def correction(poly):
        return poly-poly.compose(h, zero, *ctx.gens()[2:])
    assert [correction(state[i]) for i in (3, 4, 5)] == [
        -h*h*(j*j*A/4+j*m), zero, h*h*(-j*j*A/2+10*j*m)]
    assert not correction(truncate(T.compose(*state)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--singular", default="Singular")
    singular = parser.parse_args().singular
    physical = physical_strain_rows()
    physical_center(physical)
    verify_large_slope_chart(physical)
    _, constraints = build_system(6)
    verify_large_slope_angular_limit(constraints)
    section_basis(constraints, singular)
    rotating_roots(constraints)
    stationary_root(constraints)
    print("Verified the torsion boundary, both transverse roots, the stationary obstruction and the full-profile orders.")
