"""Exact rational certificate for one physical sharpness-family instance.

Only fractions and integer comparisons are used in the acceptance checks.
The certificate relies on the written all-source scalar-optimum theorems.
"""
from fractions import Fraction as F
from pathlib import Path
import json


def quadratic_nonnegative(c0, c1, c2):
    assert c2 >= 0
    endpoints = c0 >= 0 and c0 + c1 + c2 >= 0
    vertex = not (c2 > 0 and -2*c2 < c1 < 0) or 4*c2*c0-c1*c1 >= 0
    return endpoints and vertex


def run(output=None):
    e, A, C = F(1, 10000), F(1), F(21, 10)
    q, al, be = 1-A*e, 1-e, e-C*e*e
    kap2 = (1-al)*(1-be)
    a, b, k2 = (1+q)/2, (1-q)/2, q*q*kap2
    u0, u1, v0, v1 = a*be, b*(1-be), b*(1-al), a*al
    a0, a1 = u0+v0, u1+v1
    determinant = k2-a0*a1
    den = 10**13
    de_lo, de_hi = F(5009, den), F(5010, den)
    dm_lo, dm_hi = F(2535, den), F(2536, den)
    ne_lo, ne_hi = F(9823, den), F(9824, den)
    nm_lo, nm_hi = F(5071, den), F(5072, den)

    def endpoint_delta_residual(z):
        return determinant-2*z*(a0+a1)-4*z*z

    def qcoef(eta, reverse=False):
        r, s, t, u = (u1, u0, v1, v0) if reverse else (u0, u1, v0, v1)
        return (r+2*eta)*(t+2*eta), s*(t+2*eta)+u*(r+2*eta)-k2, s*u

    def midpoint_lower(eta, x):
        return (u0+u1*x+2*eta)*(v0+v1*x+2*eta)-k2*x < 0

    def root_sign(n):
        aa = (n+a*al)*(n+a*be)
        bb = (n+b*(1-be))*(n+b*(1-al))
        gap = k2-aa-bb
        if gap < 0:
            return 1
        residual = gap*gap-4*aa*bb
        return -1 if residual > 0 else (1 if residual < 0 else 0)

    def endpoint_n_sign(n):
        gap = determinant-n*(a0+a1)
        if gap < 0:
            return -1
        residual = gap*gap-4*n*n*k2
        return 1 if residual > 0 else (-1 if residual < 0 else 0)

    checks = {
        "physical_CPTP": 0<q<1 and 0<al<1 and 0<be<1 and kap2==(1-al)*(1-be),
        "forward_endpoint_non_EB": determinant>0,
        "delta_endpoint_lower": endpoint_delta_residual(de_lo)>0,
        "delta_endpoint_upper": endpoint_delta_residual(de_hi)<0,
        "delta_midpoint_upper_branch0": quadratic_nonnegative(*qcoef(dm_hi)),
        "delta_midpoint_upper_branch1": quadratic_nonnegative(*qcoef(dm_hi, True)),
        "delta_midpoint_lower": midpoint_lower(dm_lo,F(21,200000)),
        "delta_ratio_exceeds_1_97": de_lo>F(197,100)*dm_hi,
        "negativity_endpoint_lower": endpoint_n_sign(ne_lo)>0,
        "negativity_endpoint_upper": endpoint_n_sign(ne_hi)<0,
        "negativity_midpoint_lower": root_sign(nm_lo)<0,
        "negativity_midpoint_upper": root_sign(nm_hi)>0,
        "negativity_ratio_exceeds_1_93": ne_lo>F(193,100)*nm_hi,
        "raw_midpoint_below_classical_floor": -A*e+2*C*e*e-2*A*C*e**3<0,
    }
    assert all(checks.values()), checks
    report = {"arithmetic": "Python fractions.Fraction; every acceptance comparison is exact",
              "parameters": {"A": str(A), "C": str(C), "epsilon": str(e), "q": str(q),
                             "alpha": str(al), "beta": str(be), "kappa_squared": str(kap2)},
              "strict_bounds": {"delta_endpoint": list(map(str,[de_lo,de_hi])),
                                "delta_midpoint": list(map(str,[dm_lo,dm_hi])),
                                "negativity_endpoint": list(map(str,[ne_lo,ne_hi])),
                                "negativity_midpoint": list(map(str,[nm_lo,nm_hi]))},
              "checks": checks,
              "scope": "Exact finite-instance certificate conditional on the written all-source optimization theorems; not Lean kernel verification."}
    path=Path(output) if output else Path(__file__).resolve().parents[1]/"results"/"exact_ratio_certificate.json"
    print(json.dumps(report, indent=2))
    print(json.dumps(report,indent=2))


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", help="Optional report path; no certificate inputs are changed.")
    args = parser.parse_args()
    run(output=args.output)
