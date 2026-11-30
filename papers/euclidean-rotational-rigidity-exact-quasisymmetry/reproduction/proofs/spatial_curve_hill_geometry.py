"""Rebuild the physical endpoint identities for the quadratic Hill exclusion."""
from pathlib import Path
import runpy
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
product = HERE
sys.path.insert(0, str(product))


def ordinary_pair():
    from planar_axis_certificate import names
    from spatial_arclength_certificate import reduced_rows

    first, second, _ = reduced_rows()
    tj = names.index("tau")
    jets = [*(range(4, 9)), *(range(tj+1, len(names)))]
    pj1, tj1, pj2, tj2, tj3 = 4, tj+1, 5, tj+2, tj+3

    def patterns(row):
        return {tuple((j, int(e[j])) for j in jets if e[j]) for e in row.to_dict()}

    # Both divided differences have the same differential support as the
    # shear partial derivative. Their highest coefficients are constants.
    d = first.derivative(2)
    f = second.derivative(2)
    assert d.derivative(pj2) == 16
    assert f.derivative(tj3) == -16
    assert patterns(d) == {(), ((pj1, 1),), ((tj1, 1),), ((pj2, 1),)}
    assert patterns(f) == {
        (), ((pj1, 1),), ((tj1, 1),), ((pj1, 2),), ((tj1, 2),),
        ((pj1, 1), (tj1, 1)), ((pj2, 1),), ((tj2, 1),), ((tj3, 1),),
    }
    print("Bounded finite place: the two independent leading coefficients are 16 and -16.",
          flush=True)


def main():
    ordinary_pair()
    runpy.run_path(str(product / "spatial_curve_hill_shear.py"), run_name="__main__")
    from spatial_curve_infinity_polar_time import verify as polar
    polar()
    from spatial_curve_fourth_finite_shear import pole_slots, circle
    pole_slots()
    circle()
    print("Verified the divided differences, the common-slope infinity index, the fourth "
          "physical obstruction and the circular positive control.", flush=True)


if __name__ == "__main__":
    main()
