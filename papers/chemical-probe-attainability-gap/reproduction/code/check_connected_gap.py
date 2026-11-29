#!/usr/bin/env python3
"""Finite author-side checks for CONNECTED_BOUNDED_RATE_GAP.md.

Exact rational geometry and Jacobian checks are distinguished from floating
rate-construction diagnostics. These checks do not replace the all-N proof.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib
import json
import math

exact_checks = 0


def check(condition, label):
    global exact_checks
    if not condition:
        raise AssertionError(label)
    exact_checks += 1


def in_r0(u, v):
    return ((0 < u < 1 and 0 < v < 1-u)
            or (1 < u < 2 and 1-u < v < 0)
            or (u == 1 and v == 0))


V = [(F(1, 8), F(1, 16)), (F(1, 8), F(13, 16)),
     (F(15, 8), -F(1, 16)), (F(15, 8), -F(13, 16))]
for j, (u, v) in enumerate(V):
    check(in_r0(u, v), f"V[{j}] in exact attainable cell")

area_q = abs(sum(V[i][0]*V[(i+1) % 4][1]
                 - V[i][1]*V[(i+1) % 4][0]
                 for i in range(4)))/2
check(area_q == F(21, 16), "Q exact shoelace area")
check(area_q > 1, "Q exceeds exact attainable area")
check(1/area_q == F(16, 21), "volume factor")

eta = F(1, 1024)
U_corners = []
for u, v in V:
    for du, dv in product((-eta, eta), repeat=2):
        a, b = u+du, v+dv
        U_corners.append((a, b))
        check(in_r0(a, b), "U corner in same open attainable triangle")
        check(0 < a < 2 and 0 < a+b < 2, "U exponential exponents bounded")
        check(F(1, 17) < abs(b) < 1, "U y exponential lower margin")
        check(abs(a+b-1) > F(1, 17), "U assembly affinity lower margin")
        check(min(a, 2-a) >= F(127, 1024), "U X reservoir denominator margin")
check(F(31*1024, 127) < 256, "uniform numerator denominator box bound")
check(16*eta**2 == F(1, 65536), "nonzero U area")
check(F(1, 18) > F(1, 32), "U k3 lower box bound")
check(F(1, 7) > F(1, 32), "U k1/k4 lower box bound")

# Exact local kinetic algebra for signed residuals. These particular rational
# concentrations are supplementary witnesses, not the exponential Q vertices.
for x, y, k1, k2, k3, k4 in [
    (F(3, 2), F(5, 4), F(1), F(1), F(2), F(1, 10)),
    (F(8, 3), F(9, 10), F(1), F(4), F(1), F(31, 20)),
]:
    # Here ratios are (1,1,2,4), i.e. rescale the log unit to log 2.
    fx = k1*(1-x)+k4*(4-x)+k3*(2-x*y)
    fy = k2*(1-y)+k3*(2-x*y)
    check(fx == 0 and fy == 0, "rational bimolecular equilibrium witness")

# The D compensation identity is checked exactly on many signed loads; the
# algebraic identity is proved for arbitrary real D in the derivation.
for d in [F(k, 7) for k in range(-28, 29)]:
    check(-max(d, 0)-1+max(-d, 0)+1+d == 0,
          "positive reservoir compensation identity")

# Verify the full concentration Jacobian column formula on exact rational
# positive inputs for several genuinely coupled path graphs.
for n in range(1, 9):
    size = 2*n
    J = [[F(0) for _ in range(size)] for _ in range(size)]
    k1 = [F(i+2, 3) for i in range(n)]
    k2 = [F(i+3, 4) for i in range(n)]
    k3 = [F(i+4, 5) for i in range(n)]
    k4 = [F(i+5, 6) for i in range(n)]
    x = [F(i+3, i+2) for i in range(n)]
    y = [F(i+4, i+3) for i in range(n)]
    for i in range(n):
        a, b = 2*i, 2*i+1
        J[a][a] -= k1[i]+k4[i]+k3[i]*y[i]
        J[a][b] -= k3[i]*x[i]
        J[b][a] -= k3[i]*y[i]
        J[b][b] -= k2[i]+k3[i]*x[i]
    for i in range(n-1):
        g = F(i+2, i+1)
        a, b = 2*i, 2*(i+1)
        J[a][a] -= g
        J[b][b] -= g
        J[a][b] += g
        J[b][a] += g
    for i in range(n):
        a, b = 2*i, 2*i+1
        ca = J[a][a] + sum(abs(J[r][a]) for r in range(size) if r != a)
        cb = J[b][b] + sum(abs(J[r][b]) for r in range(size) if r != b)
        check(ca == -(k1[i]+k4[i]), "full X Jacobian l1 column cancellation")
        check(cb == -k2[i], "full Y Jacobian l1 column cancellation")

# Floating diagnostic: enumerate all possible path-local configurations when
# coordinates are Q vertices. It covers an isolated node, an endpoint, and an
# interior node. Uniform proof for every point of U^N is analytic, not sampled.
diag_count = 0
max_residual = 0.0
observed_min_rate = float("inf")
observed_max_rate = 0.0
points_float = [(math.exp(float(u)), math.exp(float(v))) for u, v in V]
for degree in range(3):
    for labels in product(range(4), repeat=degree+1):
        x, y = points_float[labels[0]]
        k2 = abs(math.e-x*y)
        k3 = abs(1-y)
        exchange = sum(points_float[j][0]-x for j in labels[1:])
        d = k3*(math.e-x*y)+exchange
        k1 = (max(d, 0)+1)/(x-1)
        k4 = (max(-d, 0)+1)/(math.e**2-x)
        rates = [k1, k2, k3, k4, 1.0]
        if not all(1/32 < r < 256 for r in rates):
            raise AssertionError((degree, labels, rates))
        fx = k1*(1-x)+k4*(math.e**2-x)+k3*(math.e-x*y)+exchange
        fy = k2*(1-y)+k3*(math.e-x*y)
        residual = max(abs(fx), abs(fy))
        if residual > 1e-11:
            raise AssertionError((degree, labels, residual))
        diag_count += 1
        max_residual = max(max_residual, residual)
        observed_min_rate = min(observed_min_rate, *rates)
        observed_max_rate = max(observed_max_rate, *rates)

here = Path(__file__).resolve().parent
proof = here.parent.parent / "paper.md"
result = {
    "kind": "finite_geometry_and_kinetics_checks",
    "proof_sha256": hashlib.sha256(proof.read_bytes()).hexdigest(),
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "exact_rational_checks_passed": exact_checks,
    "exact_values": {
        "Q_area": str(area_q), "attainable_one_module_area": "1",
        "volume_fraction_upper_factor": str(1/area_q),
        "U_area": str(16*eta**2),
        "rate_box_lower": "1/32", "rate_box_upper": "256",
        "all_models_concentration_l1_contraction_rate_lower": "1/32",
    },
    "floating_diagnostics": {
        "local_path_configurations": diag_count,
        "max_absolute_steady_equation_residual": max_residual,
        "observed_min_constructed_rate": observed_min_rate,
        "observed_max_constructed_rate": observed_max_rate,
        "certificate": False,
    },
    "scope": "Exact finite rational identities and geometry plus explicitly separated floating construction diagnostics. The all-N theorem, exponential inequalities, existence, and compactness rely on the written proof; no Lean validation or independent final review is claimed.",
}
(here.parent / "results/connected_gap_checks.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(result, indent=2))
