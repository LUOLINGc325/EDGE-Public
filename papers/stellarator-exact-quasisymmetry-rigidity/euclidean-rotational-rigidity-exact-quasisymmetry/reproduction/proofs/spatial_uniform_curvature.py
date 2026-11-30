"""Physical compactification and the positive upper-curvature floor for closed axes."""

import argparse
import subprocess

from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx, fmpq_poly

import spatial_homogeneous_certificate as homogeneous
from spatial_contact_certificate import grading, physical_strain_rows, torsion_index
from spatial_ordinary_exclusion import exclude_torsion_chart
from spatial_phase_poles import verify_large_slope_angular_limit, verify_large_slope_chart
from spatial_torsion_escape import physical_center, section_basis


def polar_terms(raw_rows):
    """A pole of the raw third row only contracts the third jet radially."""
    h = homogeneous
    first = (h.l, h.r*h.l-h.o*h.m, h.c*h.l-h.d*h.m, h.e*h.l-h.f*h.m)
    second = (h.m, h.r*h.m+h.o*h.l, h.c*h.m+h.d*h.l, h.e*h.m+h.f*h.l)
    poles = []
    for row, height in zip(raw_rows, (4, 5, 7)):
        pole = h.zero
        for ex, coefficient in row.to_dict().items():
            defect = height-grading(ex)[2]//2
            order = defect+(int(ex[0])-int(ex[1]))//2
            if defect:
                assert order >= (2 if height == 4 else 1)
            elif order < 0:
                assert order == -1 and ex[2] >= 2
                term = coefficient*h.w**int(ex[2])
                for k in range(4):
                    term *= first[k]**int(ex[3+k])*second[k]**int(ex[torsion_index+k])
                pole += term
        poles.append(pole)
    assert not poles[0] and poles[1] and poles[2]
    assert not poles[1].derivative(9) and not poles[1].derivative(10)
    assert not poles[2].derivative(10)


def torsion_center_signs():
    ctx = fmpq_mpoly_ctx.get(("W", "r"))
    w, r = ctx.gens()
    curvature = -w*w/2-13*w*r/10
    angular = 21*w*w/8+5*w*w/2+13*w*r/4-4*w*w+7*w*r-8*r*r
    assert w*w+2*curvature-r*w+angular == 9*w*w/8+133*w*r/20-8*r*r
    cubic = w*(395*w*w-330*w*w+1517*w*r-1040*w*r+1456*r*r)/20
    assert 20*cubic == w*(65*w*w+477*w*r+1456*r*r)
    assert 477**2-4*65*1456 < 0


def shear_section(rows, singular):
    ctx = fmpq_mpoly_ctx.get(("t", "r", "o", "y"))
    t, r, o, y = ctx.gens()
    zero, one = ctx.constant(0), ctx.constant(1)
    state = (zero, one, one, t, r, o, y, zero, zero, zero, zero)
    source = ",".join(str(row.compose(*state)) for row in rows[:8])
    commands = [
        "ring base=0,(t,r,o,y),dp;", "option(redSB,intStrategy);", 'LIB "modstd.lib";',
        "ideal I="+source+";", "ideal G=modStd(I,1);",
        "ideal H=(r-1)*(5*r+1),6*t^2-5*(r-1),10*o^2-27*(r-1),125*y^2-1944*(r-1);",
        'if(size(reduce(H,G))==0){print("SHEAR_VERIFIED");}', "quit;",
    ]
    run = subprocess.run([singular, "--no-stdlib", "-q"], input="\n".join(commands)+"\n",
                         capture_output=True, text=True, check=True)
    assert "SHEAR_VERIFIED" in run.stdout.splitlines(), run.stdout+run.stderr


def stable_shear_chart(field, rows):
    h = homogeneous
    state = tuple(h.ring.constant(i) for i in (0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0))
    def value(poly):
        return poly.compose(*state).to_dict().get((0,)*len(state), 0)
    gradients = [[value(row.derivative(k)) for k in (2, 4, 3, 5, 6)] for row in rows[:2]]
    assert gradients == [
        [fmpq(369,8), -fmpq(7,8), 0, 0, 0], [fmpq(2917,16), fmpq(717,16), 0, 0, 0]]
    assert fmpq_mat([row[:2] for row in gradients]).det()
    ids = (3, 5, 6)
    block = fmpq_mat([[value((field[i]-weight*h.ring.gens()[i]*field[1]).derivative(k))
                       for k in ids] for i, weight in zip(ids, (1, 1, 2))])
    assert block == fmpq_mat([[0, 1, 0], [6, 0, 1], [-78, -fmpq(79,2), -fmpq(23,2)]])
    x = fmpq_poly([0, 1])
    assert block.charpoly() == (x+fmpq(9,2))*(x*x+7*x+2)
    shape = (2, 3, 4, 5, 6)
    full = fmpq_mat([[value((field[i]-weight*h.ring.gens()[i]*field[1]).derivative(k))
                      for k in shape] for i, weight in zip(shape, (1, 1, 1, 1, 2))])
    assert full.charpoly() == block.charpoly()*(x*x+fmpq(5,2)*x-fmpq(5,2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--singular", default="Singular")
    executable = parser.parse_args().singular
    physical = physical_strain_rows()
    polar_terms(physical)
    physical_center(physical)
    verify_large_slope_chart(physical)
    field, constraints = homogeneous.build_system(7)
    verify_large_slope_angular_limit(constraints)
    exclude_torsion_chart(field, constraints)
    section_basis(constraints, executable)
    torsion_center_signs()
    shear_section(constraints, executable)
    stable_shear_chart(field, constraints)
    print("Verified the full physical boundary charts, curvature-maximum signs and stable shear dynamics.")
