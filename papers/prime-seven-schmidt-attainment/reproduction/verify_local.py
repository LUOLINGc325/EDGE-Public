#!/usr/bin/env python3
"""Exact Gaussian-integer Taylor checks of the original cyclic Weyl objective.

These finite checks supplement, and do not prove, the universal analytic result.
No numerical differentiation or cyclotomic floating point is used.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import permutations
from pathlib import Path
import json
import random

G = tuple[int, int]
ZERO: G = (0, 0)
ONE: G = (1, 0)


def add(a: G, b: G) -> G:
    return a[0] + b[0], a[1] + b[1]


def mul(a: G, b: G) -> G:
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def conj(a: G) -> G:
    return a[0], -a[1]


def scale(c: int, a: G) -> G:
    return c * a[0], c * a[1]


def mod2(a: G) -> int:
    return a[0] * a[0] + a[1] * a[1]


def matmul(a, b):
    n = len(a)
    return [[
        (sum(mul(a[i][k], b[k][j])[0] for k in range(n)),
         sum(mul(a[i][k], b[k][j])[1] for k in range(n)))
        for j in range(n)] for i in range(n)]


def transpose(a):
    return [list(t) for t in zip(*a)]


def diag(w):
    return [[(w[i], 0) if i == j else ZERO for j in range(len(w))]
            for i in range(len(w))]


def taylor_state(w, k, l):
    """D + t B + t² E for exp(tK) D exp(tL^T).

    Even Gaussian-integer generator entries make E integral.
    """
    n = len(w)
    d = diag(w)
    lt = transpose(l)
    kd, dlt = matmul(k, d), matmul(d, lt)
    b = [[add(kd[i][j], dlt[i][j]) for j in range(n)] for i in range(n)]
    k2d = matmul(k, kd)
    kdlt = matmul(kd, lt)
    dlt2 = matmul(dlt, lt)
    e = []
    for i in range(n):
        row = []
        for j in range(n):
            v = add(add(k2d[i][j], scale(2, kdlt[i][j])), dlt2[i][j])
            if v[0] % 2 or v[1] % 2:
                raise RuntimeError("The fixture has nonintegral quadratic Taylor coefficients")
            row.append((v[0] // 2, v[1] // 2))
        e.append(row)
    return [[(d[i][j], b[i][j], e[i][j]) for j in range(n)] for i in range(n)]


def poly_mul(a, b):
    out = [ZERO, ZERO, ZERO]
    for i in range(3):
        if a[i] == ZERO:
            continue
        for j in range(3 - i):
            if b[j] != ZERO:
                out[i+j] = add(out[i+j], mul(a[i], b[j]))
    return tuple(out)


def poly_conj(a):
    return tuple(conj(x) for x in a)


def cube_taylor(coeffs):
    """Return exact coefficients t⁰,t¹,t² of F via complex autocorrelations."""
    p = len(coeffs)
    coords = [(i, j) for i in range(p) for j in range(p)]
    total = [0, 0, 0]
    for a, b in coords:
        for c, d in coords:
            corr = [ZERO, ZERO, ZERO]
            for i, j in coords:
                factors = [
                    coeffs[i][j],
                    poly_conj(coeffs[(i+a) % p][(j+b) % p]),
                    poly_conj(coeffs[(i+c) % p][(j+d) % p]),
                    coeffs[(i+a+c) % p][(j+b+d) % p],
                ]
                prod = (ONE, ZERO, ZERO)
                for f in factors:
                    prod = poly_mul(prod, f)
                    if prod == (ZERO, ZERO, ZERO):
                        break
                for t in range(3):
                    corr[t] = add(corr[t], prod[t])
            c0, c1, c2 = corr
            total[0] += mod2(c0)
            total[1] += 2 * mul(c0, conj(c1))[0]
            total[2] += mod2(c1) + 2 * mul(c0, conj(c2))[0]
    return total


def h_and_gradient(w):
    p = len(w)
    val, grad = 0, [0] * p
    for a in range(p):
        for v in range(p):
            c, dc = 0, [0] * p
            for j in range(p):
                ids = [j, (j+a) % p, (j+v) % p, (j+a+v) % p]
                prod = 1
                for t in ids:
                    prod *= w[t]
                c += prod
                for pos, t in enumerate(ids):
                    pp = 1
                    for k, u in enumerate(ids):
                        if k != pos:
                            pp *= w[u]
                    dc[t] += pp
            val += c*c
            for j in range(p):
                grad[j] += 2*c*dc[j]
    return val, grad


def h_value(w):
    p = len(w)
    return sum(
        sum(w[j]*w[(j+a) % p]*w[(j+v) % p]*w[(j+a+v) % p]
            for j in range(p))**2
        for a in range(p) for v in range(p)
    )


def best_affine(w):
    # The exhaustive quotient used only here has prime p.
    p = len(w)
    reps = [(0, 1) + q for q in permutations(range(2, p))]
    val, perm = max((h_value([w[i] for i in q]), q) for q in reps)
    return [w[i] for i in perm], val, perm, len(reps)


def random_antihermitian(p, rng):
    k = [[ZERO for _ in range(p)] for _ in range(p)]
    for i in range(p):
        k[i][i] = (0, 2*rng.randrange(-2, 3))
        for j in range(i+1, p):
            z = (2*rng.randrange(-2, 3), 2*rng.randrange(-2, 3))
            k[i][j] = z
            k[j][i] = (-z[0], z[1])
    return k


def predicted_hessian(w, k, l):
    p = len(w)
    _, grad = h_and_gradient(w)
    off = 0
    for j in range(p):
        for q in range(j+1, p):
            alpha = grad[j]*w[j] + grad[q]*w[q]
            beta = grad[j]*w[q] + grad[q]*w[j]
            z, u = k[j][q], l[j][q]
            off += -alpha*(mod2(z)+mod2(u)) + 2*beta*mul(z, u)[0]
    theta = [k[j][j][1] + l[j][j][1] for j in range(p)]
    phase = 0
    for a in range(p):
        for v in range(p):
            weights = [
                w[j]*w[(j+a) % p]*w[(j+v) % p]*w[(j+a+v) % p]
                for j in range(p)
            ]
            q = [theta[j]-theta[(j+a) % p]-theta[(j+v) % p]
                 +theta[(j+a+v) % p] for j in range(p)]
            phase -= sum(weights[j]*weights[t]*(q[j]-q[t])**2
                         for j in range(p) for t in range(p))
    return off + phase, off, phase


def validate_fixture(label, w, k, l):
    coeffs = cube_taylor(taylor_state(w, k, l))
    h, _ = h_and_gradient(w)
    pred, off, phase = predicted_hessian(w, k, l)
    if coeffs[0] != h or coeffs[1] != 0 or 2*coeffs[2] != pred:
        raise RuntimeError((label, coeffs, h, pred))
    return {
        "fixture": label,
        "integer_spectrum": w,
        "normalizing_s": sum(x*x for x in w),
        "original_cube_objective_t0": coeffs[0],
        "original_cube_objective_t1": coeffs[1],
        "original_cube_objective_second_derivative": 2*coeffs[2],
        "predicted_off_diagonal": off,
        "predicted_phase": phase,
        "exact_hessian_residual": 2*coeffs[2]-pred,
    }


def main():
    rng = random.Random(20261125)
    fixtures = []
    swap_checks = []
    for label, w0 in [
        ("p7_distinct_full_support", [9, 7, 6, 4, 3, 2, 1]),
        ("p7_repeated_full_support", [5, 5, 3, 3, 1, 1, 1]),
        ("p7_flat_full_support", [1]*7),
    ]:
        w, value, perm, nr = best_affine(w0)
        h, grad = h_and_gradient(w)
        minimum_slack = None
        checked = 0
        for j in range(7):
            for k in range(j+1, 7):
                if w[j] == w[k]:
                    continue
                t = w.copy()
                t[j], t[k] = t[k], t[j]
                gap = h-h_value(t)
                curvature_product = (grad[j]-grad[k])*(w[j]-w[k])
                slack = curvature_product-gap
                if gap < 0 or slack <= 0:
                    raise RuntimeError(("swap certificate", label, j, k, gap, slack))
                minimum_slack = slack if minimum_slack is None else min(minimum_slack, slack)
                checked += 1
        swap_checks.append({
            "fixture": label, "affine_representatives": nr,
            "best_permutation_labels": list(perm), "maximum_integer_objective": value,
            "unequal_pair_checks": checked,
            "minimum_strict_convexity_slack": minimum_slack,
        })
        k = random_antihermitian(7, rng)
        l = random_antihermitian(7, rng)
        fixture = validate_fixture(label, w, k, l)
        if fixture["original_cube_objective_second_derivative"] >= 0:
            raise RuntimeError(("Expected strictly negative nonvertical direction", label))
        fixtures.append(fixture)
    # Pure gauge: K D + D L^T = 0 for the flat spectrum and L=bar(K).
    k = random_antihermitian(7, rng)
    l = [[conj(x) for x in row] for row in k]
    fixture = validate_fixture("p7_flat_stabilizer_gauge", [1]*7, k, l)
    if fixture["original_cube_objective_second_derivative"] != 0:
        raise RuntimeError("The flat-spectrum stabilizer-gauge direction must vanish")
    fixtures.append(fixture)
    # Material boundary: a relative phase on rank two is physically nonzero but flat.
    k = [[ZERO for _ in range(7)] for _ in range(7)]
    l = [[ZERO for _ in range(7)] for _ in range(7)]
    k[0][0] = (0, 2)
    k[1][1] = (0, -2)
    fixture = validate_fixture("p7_rank_two_relative_phase", [3, 2, 0, 0, 0, 0, 0], k, l)
    if fixture["original_cube_objective_second_derivative"] != 0:
        raise RuntimeError("The rank-two relative-phase boundary direction must vanish")
    fixtures.append(fixture)
    result = {
        "status": "PASS_FINITE_EXACT_CHECKS",
        "arithmetic": "Python unbounded integers on Gaussian-integer Taylor coefficients",
        "original_objective": "Full complex autocorrelation identity on Z_p^2, all shifts and base points",
        "scope": "Finite independent algebra checks; universal conclusions rely on LOCAL_MAXIMUM.md",
        "fixture_count": len(fixtures),
        "fixtures": fixtures,
        "permutation_and_strict_exchange_checks": swap_checks,
        "kernel_verification": False,
    }
    out = Path(__file__).with_name("local_certificate.json")
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "fixtures": len(fixtures),
                      "unequal_pair_checks": sum(r["unequal_pair_checks"] for r in swap_checks),
                      "output": str(out)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
