"""Exact algebraic checks for the independently reconstructed RRF modules.

Run from this directory:
    python verify_local_exact.py > LOCAL_EXACT_CERTIFICATE.json

This certificate checks finite symbolic identities for the model in Part B.
"""

from __future__ import annotations

import json
import sympy as S


def require_zero(expr, label):
    reduced = S.factor(expr)
    if reduced != 0:
        raise AssertionError((label, reduced))
    return {"check": label, "result": "exact_zero"}


def require_positive(expr, label):
    reduced = S.factor(expr)
    if not bool(reduced > 0):
        raise AssertionError((label, reduced))
    return {"check": label, "value": str(reduced), "result": "positive"}


def main():
    x, z, w, t = S.symbols("x z w t", positive=True)
    d = lambda q: q**2 * (1 + q) ** 2 + w**2
    a = lambda q: q**2 * (1 + q) / d(q)
    b = lambda q: w * q / d(q)
    f = lambda aa, bb: aa * bb - bb * (aa**2 + bb**2) - w * (aa**2 + bb**2) ** 2
    checks = []
    checks.append(require_zero(f(a(x), b(x)), "single_mode_quartic_boundary"))
    h = a(x) ** 2 + b(x) ** 2
    checks.append(require_zero(
        f(t * a(x), t * b(x))
        - t**2 * (1 - t) * (b(x) * h + (1 + t) * w * h**2),
        "radial_quartic_sign_factorization",
    ))

    tangent = S.diff(a(z), z) * (-b(x) + b(z)) + S.diff(b(z), z) * (a(x) - a(z))
    numerator = (
        w**2 * x + 2 * w**2 * z + w**2 + 2 * x**2 * z**3
        + x**2 * z**2 + x * z**4 + 2 * x * z**3 + x * z**2
    )
    checks.append(require_zero(
        tangent - w * (x - z) ** 2 * numerator / (d(x) * d(z) ** 2),
        "global_supporting_tangent_identity",
    ))
    origin_side = S.diff(a(z), z) * b(z) - S.diff(b(z), z) * a(z)
    checks.append(require_zero(
        origin_side - w * z**2 * (2 * z + 1) / d(z) ** 2,
        "origin_strictly_inside_each_finite_tangent",
    ))
    checks.append(require_zero(
        S.diff(a(x), x)
        - x * ((3*x+2)*w**2 - x**3*(1+x)**2) / d(x) ** 2,
        "vertical_coordinate_unique_maximum_derivative",
    ))
    checks.append(require_zero(
        z * (x**2 * (1+x)**2 + z**3*(1+z))
        - (x*z**3*(1+z) + z*(1+z)*x**2*(1+x))
        - z*(x-z)**2*(x**2+x*z+x+z**2+z),
        "common_clock_supporting_identity",
    ))
    checks.append(require_zero(
        (1/(z**2*(1+z)) - 1/(x**2*(1+x)))
        - (x-z)*(x+z+x**2+x*z+z**2)/(x**2*z**2*(1+x)*(1+z)),
        "budget_deficit_divided_difference",
    ))

    # The common-material multiplier is valid for t>1; its numerator has
    # only positive terms after (t^2-1) is left explicit.
    v, tau = S.symbols("v tau", positive=True)
    rho = (tau*tau+1)/(tau*tau-1)
    y = v*v/tau
    Q = rho*(y+tau)/(1+y*y)-tau
    claimed = ((v-1)**2*((tau*tau-1)*v**3+2*tau*tau*(v*v+v+1))
               /(tau*v*(tau*tau-1)))
    checks.append(require_zero(
        (1+y*y)*((rho-1)*tau/v-Q)-claimed,
        "common_material_ratio_multiplier_positive_factorization",
    ))
    checks.append(require_zero(
        (rho-1)**2/4-(x*y*Q-tau*x*x*y)
        - ((v*x-(rho-1)/2)**2 + x*y*((rho-1)*tau/v-Q)),
        "common_material_ratio_multiplier_square_deficit",
    ))

    rr, zz, dd = S.symbols("R zeta d", positive=True)
    rho_d = (1-dd)*(1+2*zz)
    U_d = (1-dd)*rr*zz*zz
    B_d = rr*(rho_d-1)**2/4
    checks.append(require_zero(
        U_d-B_d - (rr*zz*(1+zz)*dd-rr*(1+2*zz)**2*dd**2/4),
        "all_unequal_clocks_local_budget_deficit",
    ))

    q = S.Rational
    s = S.symbols("s")
    R1, R2 = q(9,2), q(25,24)
    x1, x2 = q(1,3), q(4,5)
    rho1, rho2 = q(33,20), q(1313,500)
    r1, r2 = R1*x1*(1+x1), R2*x2*(1+x2)
    b1, b2 = rho1/(1+x1), rho2/(1+x2)
    B1, B2 = R1*(rho1-1)**2/4, R2*(rho2-1)**2/4
    c = q(40001,40000)
    k10, k20 = q(59799,40000), q(200797,120000)
    delta = q(1,1000)
    k1, k2 = k10-delta, k20-delta
    expected_params = (q(2), q(3,2), q(99,80), q(1313,900), q(1521,3200), q(220323,320000))
    for actual, expected, name in zip(
        (r1,r2,b1,b2,B1,B2), expected_params, ("r1","r2","b1","b2","B1","B2")
    ):
        checks.append(require_zero(actual-expected, "counterexample_parameter_"+name))

    ground1, ground2 = k1-c, k2-c
    gap1, gap2 = k1-B1, k2-B2
    gap_det = gap1*gap2-c*c
    checks.append(require_positive(ground1, "positive_grounding_spring_1"))
    checks.append(require_positive(ground2, "positive_grounding_spring_2"))
    checks.append(require_positive(c, "positive_coupling_spring"))
    checks.append(require_positive(gap1, "local_budget_matrix_first_minor"))
    checks.append(require_positive(gap_det, "local_budget_matrix_determinant"))
    checks.append(require_zero(gap_det-q(161979323,76800000000), "stated_budget_gap_determinant"))

    def characteristic(kk1, kk2):
        return S.Poly(S.expand(
            ((s+kk1)*(s+r1)-b1*r1*s)*((s+kk2)*(s+r2)-b2*r2*s)
            - c*c*(s+r1)*(s+r2)
        ), s)

    P = characteristic(k1,k2)
    P0 = characteristic(k10,k20)
    target = (s**4 + q(40059,20000)*s**3 + q(219960337,40000000)*s**2
              + q(79838147,40000000)*s + q(179800421,40000000))
    target0 = (s*s+1)*(8000000*s*s+16039600*s+36036099)/8000000
    checks.append(require_zero(P.as_expr()-target, "exact_unstable_characteristic_polynomial"))
    checks.append(require_zero(P0.as_expr()-target0, "exact_hopf_factorization"))
    a4,a3,a2,a1,a0 = P.all_coeffs()
    Delta2 = a3*a2-a4*a1
    Delta3 = a3*a2*a1-a4*a1*a1-a3*a3*a0
    checks.append(require_zero(Delta2-q(7214628199883,800000000000), "stated_hurwitz_delta2"))
    checks.append(require_zero(Delta3+q(1057368172166665199,32000000000000000000), "stated_hurwitz_delta3"))
    for ii, coeff in enumerate(P.all_coeffs()):
        checks.append(require_positive(coeff, f"positive_polynomial_coefficient_{4-ii}"))
    checks.append(require_positive(Delta2, "hurwitz_delta2_positive"))
    checks.append(require_positive(-Delta3, "hurwitz_delta3_negative"))

    print(json.dumps({
        "schema": "rrf.local-exact-certificate.v1",
        "arithmetic": "sympy exact rational and polynomial identities; no floating-point inference",
        "sympy_version": S.__version__,
        "checks_passed": len(checks),
        "checks": checks,
        "counterexample": {
            "reference_speed_normalization": "K denotes V_* times physical stiffness; a common V_* is used",
            "R": [str(R1),str(R2)], "x": [str(x1),str(x2)],
            "rho": [str(rho1),str(rho2)], "A": ["1","1"],
            "r": [str(r1),str(r2)], "b": [str(b1),str(b2)],
            "stiffness": [[str(k1),str(-c)],[str(-c),str(k2)]],
            "local_budget": [str(B1),str(B2)],
            "positive_grounding": [str(ground1),str(ground2)],
            "budget_gap_determinant": str(gap_det),
            "polynomial_coefficients": [str(v) for v in P.all_coeffs()],
            "hurwitz_delta2": str(Delta2), "hurwitz_delta3": str(Delta3),
            "routh_first_column_signs": [1,1,1,-1,1],
            "right_half_plane_roots_counted_with_multiplicity": 2,
        },
        "scope": "Finite symbolic identities for the specified linear model in Part B.",
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
