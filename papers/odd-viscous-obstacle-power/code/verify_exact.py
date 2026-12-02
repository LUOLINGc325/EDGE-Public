#!/usr/bin/env python3
"""Exact rational checks for the stated layered Stokes constitutive problem.

Uses the 2-by-2 real traction matrices directly, independently of the
manuscript's complex-admittance formula. This is a reproducibility check,
not a proof assistant, a PDE discretization, or an academic-value decision.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
checks = []


def check(name, condition):
    if not condition:
        raise AssertionError(name)
    checks.append(name)


def madd(a, b):
    return tuple(tuple(a[i][j] + b[i][j] for j in range(2)) for i in range(2))


def mscale(s, a):
    return tuple(tuple(s * a[i][j] for j in range(2)) for i in range(2))


def mv(a, v):
    return tuple(sum(a[i][j] * v[j] for j in range(2)) for i in range(2))


def inverse(a):
    d = a[0][0] * a[1][1] - a[0][1] * a[1][0]
    if d == 0:
        raise ZeroDivisionError("singular traction or compliance matrix")
    return ((a[1][1] / d, -a[0][1] / d),
            (-a[1][0] / d, a[0][0] / d))


def solve(layers, delta=(F(1), F(0))):
    """layers: (thickness, even viscosity, odd/even ratio), exact Fractions."""
    compliance = ((F(0), F(0)), (F(0), F(0)))
    matrices = []
    for length, eta, q in layers:
        assert length > 0 and eta > 0
        m = ((eta, -eta * q), (eta * q, eta))
        matrices.append(m)
        compliance = madd(compliance, mscale(length, inverse(m)))
    traction = mv(inverse(compliance), delta)
    slopes = [mv(inverse(m), traction) for m in matrices]
    reconstructed = tuple(sum(layer[0] * slope[j]
                              for layer, slope in zip(layers, slopes))
                          for j in range(2))
    power = sum(length * eta * sum(t * t for t in slope)
                for (length, eta, _), slope in zip(layers, slopes))
    work = sum(traction[j] * delta[j] for j in range(2))
    assert reconstructed == delta, "boundary mismatch"
    assert power == work, "mechanical energy identity failed"
    assert all(mv(m, s) == traction for m, s in zip(matrices, slopes))
    return power, traction, slopes


def inner3(a, b):
    return sum(a[i][j] * b[i][j] for i in range(3) for j in range(3))


def odd_rotation(s):
    return ((F(0), F(0), -s[1][2]),
            (F(0), F(0), s[0][2]),
            (-s[1][2], s[0][2], F(0)))


def gain_bound(p, A):
    if p <= F(1, 2):
        return p*(1+A*A)
    if (2*p-1)*A*A <= 1:
        return p*(1+A*A)/(1+(2*p-1)**2*A*A)
    return 1+(1-p)*A*A


def optimal_layers(p, A):
    r = 1-p
    retained = [(p, F(1), A)]
    if p <= F(1, 2):
        f = (1+p/r)/2
        deleted = [(r*f, F(1), -A)]
        if f < 1:
            deleted.append((r*(1-f), F(1), A))
    elif (2*p-1)*A*A <= 1:
        deleted = [(r, F(1), -A)]
    else:
        q0 = -(1+r*A*A)/(p*A)
        assert abs(q0) <= A
        deleted = [(r, F(1), q0)]
    return retained, deleted


def run():
    tensors = []
    for k in range(1, 7):
        v = [F((k * (i + 2)) % 11 - 5, i + 1) for i in range(6)]
        tensors.append(((v[0], v[3], v[4]),
                        (v[3], v[1], v[5]),
                        (v[4], v[5], v[2])))
    for i, s in enumerate(tensors):
        rs = odd_rotation(s)
        check(f"tensor_zero_odd_work_{i}", inner3(s, rs) == 0)
        for j, t in enumerate(tensors):
            check(f"tensor_skew_{i}_{j}",
                  inner3(rs, t) == -inner3(s, odd_rotation(t)))
            check(f"tensor_relative_bound_{i}_{j}",
                  inner3(rs, t)**2 <= inner3(s, s) * inner3(t, t))

    sharp = []
    for A in map(F, [0, F(1, 5), F(1, 2), 1, 2, 5]):
        before, traction, slopes = solve([(F(1), F(1), -A),
                                           (F(1), F(1), A)], (F(2), F(0)))
        after = sum(solve([(F(1), F(1), q)])[0] for q in (-A, A))
        check(f"sharp_power_{A}", before == 2 * (1 + A*A) and after == 2)
        check(f"sharp_ratio_{A}", before == (1 + A*A) * after)
        check(f"sharp_traction_{A}", traction == (1 + A*A, F(0)))
        check(f"sharp_velocity_slopes_{A}", slopes == [(F(1), A), (F(1), -A)])
        # Each exterior wall supplies positive work, not a signed difference.
        lower_wall_work = (-traction[0]) * F(-1)
        upper_wall_work = traction[0] * F(1)
        check(f"two_wall_work_{A}", lower_wall_work + upper_wall_work == before)
        for delta in (F(1, 16), F(1, 4), F(3, 4)):
            solid_after = sum(solve([(1-delta, F(1), q)])[0] for q in (-A, A))
            check(f"finite_slab_ratio_{A}_{delta}",
                  before / solid_after == (1-delta) * (1+A*A))
            check(f"finite_slab_reduction_condition_{A}_{delta}",
                  (solid_after < before) == (delta < A*A/(1+A*A)))
        sharp.append({"A": str(A), "before": str(before), "after": str(after),
                      "ratio": str(before/after)})

    before = solve([(F(1), F(1), F(1)), (F(1, 4), F(1), F(-1))])[0]
    after = solve([(F(1), F(1), F(1))])[0]
    check("single_wall_20_over_17", before == F(20, 17))
    check("single_wall_15_percent", 1-after/before == F(3, 20))
    for A, h in [(F(1, 2), F(1, 10)), (F(3, 5), F(1, 20)),
                 (F(1), F(1, 4)), (F(2), F(1, 2)), (F(0), F(1, 2))]:
        p = solve([(F(1), F(1), A), (h, F(1), -A)])[0]
        expected = (1+A*A)*(1+h)/((1+h)**2 + A*A*(1-h)**2)
        check(f"single_wall_two_layer_formula_{A}_{h}", p == expected)
        check(f"single_wall_reduction_iff_{A}_{h}",
              (p > 1) == (3*A*A > 1 and h < (3*A*A-1)/(1+A*A)))

    # Exhaustive finite profile checks corroborate, but do not prove, the
    # manuscript's all-measurable-profile iff theorem.
    lengths = [F(1, 3), F(1, 2), F(2, 5), F(3, 7)]
    etas = [F(1), F(2), F(3, 2), F(1, 2)]
    safe_intervals = [(F(-1, 2), F(1, 2)), (F(0), F(1)),
                      (F(2), F(3)), (F(-3), F(-2))]
    profile_count = 0
    for a, b in safe_intervals:
        check(f"safe_interval_criterion_{a}_{b}", 1+2*a*b >= max(a*a, b*b))
        for qs in product((a, (a+b)/2, b), repeat=4):
            layers = list(zip(lengths, etas, qs))
            powers = [solve(layers[:k])[0] for k in range(1, 5)]
            check(f"profile_{profile_count}_nonincrease",
                  all(powers[i+1] <= powers[i] for i in range(3)))
            profile_count += 1

    # Explicit crossed-corner counterexamples outside the criterion.
    for a, b in [(F(-1), F(1)), (F(0), F(2)), (F(1), F(4))]:
        r, s = (a, b) if 1-a*a+2*a*b < 0 else (b, a)
        check(f"unsafe_corner_{a}_{b}", 1-r*r+2*s*r < 0)
        p0 = solve([(F(1), F(1), r)])[0]
        p1 = solve([(F(1), F(1), r), (F(1, 100), F(1), s)])[0]
        check(f"unsafe_interval_finite_counterexample_{a}_{b}", p1 > p0)

    position_examples = []
    for p in [F(1, 5), F(1, 2), F(13, 25), F(3, 5), F(5, 8),
              F(4, 5), F(9, 10), F(19, 20)]:
        for A in [F(0), F(1, 5), F(1, 2), F(1), F(2), F(5), F(10)]:
            retained, deleted = optimal_layers(p, A)
            gain = solve(retained+deleted)[0]/solve(retained)[0]
            bound = gain_bound(p, A)
            check(f"fixed_position_attainment_{p}_{A}", gain == bound)
            threshold = (1-p)/p if p <= F(1, 2) else 1/(4*p-1)
            check(f"fixed_position_reduction_iff_{p}_{A}",
                  (gain > 1) == (A*A > threshold))
            position_examples.append({"p": str(p), "A": str(A),
                                      "gain": str(gain),
                                      "retained_layers": [[str(x) for x in t] for t in retained],
                                      "deleted_layers": [[str(x) for x in t] for t in deleted]})
    fixed_competitors = 0
    for p in [F(1, 4), F(5, 8), F(4, 5), F(19, 20)]:
        for A in [F(1, 4), F(1), F(2), F(5)]:
            for q1, q2, q3, q4 in product((-A, F(0), A), repeat=4):
                retained = [(p/3, F(1), q1), (2*p/3, F(1), q2)]
                deleted = [((1-p)/2, F(1), q3), ((1-p)/2, F(1), q4)]
                gain = solve(retained+deleted)[0]/solve(retained)[0]
                check(f"fixed_position_competitor_{fixed_competitors}", gain <= gain_bound(p, A))
                fixed_competitors += 1
    equal_endpoints = solve([(F(4, 5), F(1), F(2)),
                             (F(1, 5), F(1), F(-2))])[0] / F(5, 4)
    check("high_amplitude_equal_endpoints_not_optimal", equal_endpoints == F(100, 61) < F(9, 5))

    result = {
        "schema": "odd-obstacle-exact-checks-v1", "status": "PASS",
        "method": "Python fractions.Fraction; direct real traction matrices",
        "scope": "finite rational constitutive, boundary, work and ratio checks",
        "not_established": ["all-profile proof by execution", "Lean verification",
                            "finite-Reynolds-number stability", "academic value"],
        "assertion_count": len(checks), "safe_profiles_checked": profile_count,
        "fixed_position_competitors_checked": fixed_competitors,
        "fixed_position_attainment_examples": position_examples,
        "sharp_examples": sharp,
        "single_wall_example": {"before": "20/17", "after": "1", "saving": "3/20"},
        "checks": checks,
    }
    out = ROOT / "results" / "exact_checks.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(f"PASS: {len(checks)} exact checks; {profile_count} finite profiles; {out}")


if __name__ == "__main__":
    run()
