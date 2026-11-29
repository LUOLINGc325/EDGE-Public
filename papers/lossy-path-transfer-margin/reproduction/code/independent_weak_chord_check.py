"""Independent candidate-level diagnostics; no interval or formal certificate.

Written by workflow_audit after reading the candidate. Does not import author code.
Stable flux formulas are evaluated separately from direct physical nodal residuals.
"""
from __future__ import annotations
import hashlib
import json
import math
from pathlib import Path
from scipy.optimize import brentq, root

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "results"
b, B, A, d0 = 0.01, 0.02, 0.7, 1.1
CHI = 0.8
NMAX = 2048
params = []
for j in range(1, NMAX + 1):
    # A fixed nonperiodic sequence, mirrored on the second arm.
    aj = 1.30 + 0.25 * math.sin(math.sqrt(2) * j)
    delta = 0.45 + 0.06 * math.cos(math.sqrt(5) * j)
    phi = 0.18 + 0.05 * math.sin(math.sqrt(3) * j)
    droop = 1 + 0.2 * math.cos(math.sqrt(7) * j)
    params.append((aj, delta, phi, droop))

def gf(j, z):
    a, delta, phi, _ = params[j]
    theta = delta - phi
    st, ct = math.sin(theta), math.cos(theta)
    dz = z / a
    y = st + dz
    cy = math.sqrt(1 - y * y)
    ratio = (2 * st + dz) / (cy + ct)
    g = z * (math.cos(2 * phi) - math.sin(2 * phi) * ratio)
    f = math.atan2(dz * (ct + st * ratio), cy * ct + y * st)
    return g, f

def physical_h(j, x):
    a, _, phi, _ = params[j]
    return a * (math.sin(x - phi) + math.sin(phi))

def chord_h(x, psi):
    return A * (math.sin(x - psi) + math.sin(psi))

def arm(n, omega, initial):
    z = initial
    zs, fs = [], []
    for j in range(n):
        zs.append(z)
        gj, fj = gf(j, z)
        fs.append(fj)
        z = gj - params[j][3] * omega
    return -z, zs, fs

def state(n, kappa, psi, u, omega):
    v = -u - d0 * omega
    ep, zp, fp = arm(n, omega, u)
    em, zm, fm = arm(n, omega, v)
    D = math.fsum(y - x for x, y in zip(fp, fm))
    loss = 4 * A * math.sin(psi) * math.sin(D / 2) ** 2
    Q = ep + em + kappa * loss
    epsilon = (ep - em) / 2 + kappa * A * math.cos(psi) * math.sin(D)
    return Q, epsilon, D, v, zp, zm, fp, fm

def solved(n, kappa, psi, u):
    if u == 0:
        return 0.0, state(n, kappa, psi, u, 0.0)
    fun = lambda w: state(n, kappa, psi, u, w)[0]
    omega = brentq(fun, -0.0005, 0.0005, xtol=1e-100, rtol=1e-14, maxiter=500)
    return omega, state(n, kappa, psi, u, omega)

def safe_violation(st):
    return max(abs(z) for z in st[4] + st[5]) - b

def curve_endpoint(n, kappa, psi):
    violation = lambda u: safe_violation(solved(n, kappa, psi, u)[1])
    # This computes a candidate branch endpoint, not a global optimization proof.
    if violation(-b) <= 1e-16:
        u = -b
    else:
        u = brentq(violation, -b, 0, xtol=1e-16, rtol=1e-14)
    omega, st = solved(n, kappa, psi, u)
    return u, omega, st

def physical_residuals(n, kappa, psi, omega, st):
    _, epsilon, D, _, zp, zm, fp, fm = st
    residuals = []
    root = d0 * omega
    for z, f in [(zp, fp), (zm, fm)]:
        root += physical_h(0, params[0][1] + f[0]) - physical_h(0, params[0][1])
    residuals.append(root)
    for sign, z, f in [(1, zp, fp), (-1, zm, fm)]:
        for j in range(n):
            delta = params[j][1]
            value = physical_h(j, -delta - f[j]) - physical_h(j, -delta)
            value += params[j][3] * omega
            if j + 1 < n:
                next_delta = params[j + 1][1]
                value += physical_h(j + 1, next_delta + f[j + 1]) - physical_h(j + 1, next_delta)
            else:
                value += kappa * chord_h(sign * D, psi) - sign * epsilon
            residuals.append(value)
    # Reconstruct phases from the original outward angles independently.
    alpha_plus = -math.fsum(params[j][1] + fp[j] for j in range(n))
    alpha_minus = -math.fsum(params[j][1] + fm[j] for j in range(n))
    return max(abs(x) for x in residuals), abs(alpha_plus - alpha_minus - D)

slopes, qmax, cmin, Fmax = [], 0.0, math.inf, 0.0
for j, (aj, delta, phi, _) in enumerate(params):
    slopes.append(math.cos(delta + phi) / math.cos(delta - phi))
    for z in [-B, B]:
        y = math.sin(delta - phi) + z / aj
        cy = math.sqrt(1 - y * y)
        derivative = math.cos(2 * phi) - math.sin(2 * phi) * y / cy
        qmax = max(qmax, derivative)
        cmin = min(cmin, derivative)
        Fmax = max(Fmax, 1 / (aj * cy))

S = [1.0]
for x in slopes:
    S.append(S[-1] * x)

gp, gm, Db = b, -b, 0.0
for j in range(NMAX):
    next_p, phase_p = gf(j, gp)
    next_m, phase_m = gf(j, gm)
    Db += phase_p - phase_m
    gp, gm = next_p, next_m
Cb = (gp - gm) / (2 * S[NMAX])

report = {
    "nature": "independent floating-point candidate technical diagnostics; not interval certification, value review, or final audit",
    "manuscript_sha256": hashlib.sha256((ROOT.parent / "paper.md").read_bytes()).hexdigest(),
    "parameters": {"b": b, "B": B, "A": A, "d0": d0, "chi": CHI},
    "finite_parameter_sanity": {"edges_checked": NMAX, "q_max": qmax, "c_min": cmin, "F_max": Fmax,
        "chord_bound": 2 * B * Fmax / (1 - qmax), "bound_below_chi": 2 * B * Fmax / (1 - qmax) < CHI},
    "truncated_asymptotic_constants": {"terms": NMAX, "C_b": Cb, "D_b": Db},
    "joint_limit_checks": [], "lossless_affine_checks": [], "direct_nodal_solve_checks": [],
}
assert report["finite_parameter_sanity"]["bound_below_chi"]

for n in [8, 16, 32, 64, 128, 256, 512]:
    for name, kappa in [("zero", 0.0), ("product_scale", S[n]), ("slow_decay", 0.08 / n ** 0.25), ("fixed_small", 0.01)]:
        psi = 0.2
        u, omega, st = curve_endpoint(n, kappa, psi)
        Q, epsilon, D, *_ = st
        predicted = Cb * S[n] + A * math.cos(psi) * math.sin(Db) * kappa
        res, phase_res = physical_residuals(n, kappa, psi, omega, st)
        assert safe_violation(st) < 2e-14
        assert abs(D) < CHI
        assert epsilon > 0
        assert abs(Q) < 1e-13
        assert res < 2e-13
        assert phase_res < 2e-12
        report["joint_limit_checks"].append({"N": n, "regime": name, "kappa": kappa,
            "N_kappa": n * kappa, "S_N": S[n], "u": u, "omega": omega,
            "candidate_endpoint_transfer": epsilon, "phase_difference": D,
            "normalized_asymptotic_discrepancy": abs(epsilon - predicted) / (S[n] + kappa),
            "max_direct_physical_node_residual": res, "phase_reconstruction_residual": phase_res})

for n in [1, 5, 16, 64, 256]:
    u0, w0, st0 = curve_endpoint(n, 0, 0)
    e0, D0 = st0[1], st0[2]
    for kappa in [0.001, 0.1, 10, 10000]:
        uk, wk, stk = curve_endpoint(n, kappa, 0)
        expected = e0 + kappa * A * math.sin(D0)
        error = abs(stk[1] - expected) / max(abs(expected), 1e-200)
        assert uk == u0 and wk == w0
        assert error < 2e-14
        report["lossless_affine_checks"].append({"N": n, "kappa": kappa,
            "state_identical": uk == u0 and wk == w0, "relative_affine_error": error})

# Independently solve the original physical nodal equations in edge angles,
# frequency, and transfer; do not use the flux recurrence in this residual.
for n in [1, 3, 6]:
    for kappa in [0.0, 0.01, 0.1]:
        psi, u = 0.2, -b / 2
        def nodal_residual(y):
            xp, xm = y[:n], y[n:2*n]
            omega, epsilon = y[-2:]
            D = math.fsum(xm) - math.fsum(xp)
            out = [d0 * omega + physical_h(0, xp[0]) - physical_h(0, params[0][1])
                   + physical_h(0, xm[0]) - physical_h(0, params[0][1])]
            for sign, xx in [(1, xp), (-1, xm)]:
                for j in range(n):
                    value = params[j][3] * omega + physical_h(j, -xx[j]) - physical_h(j, -params[j][1])
                    if j + 1 < n:
                        value += physical_h(j+1, xx[j+1]) - physical_h(j+1, params[j+1][1])
                    else:
                        value += kappa * chord_h(sign * D, psi) - sign * epsilon
                    out.append(value)
            out.append(physical_h(0, xp[0]) - physical_h(0, params[0][1]) - u)
            return out
        y0 = [params[j][1] for j in range(n)] * 2 + [0.0, 0.0]
        result = root(nodal_residual, y0, tol=1e-11)
        assert result.success, result.message
        w, st = solved(n, kappa, psi, u)
        expected = [params[j][1] + st[6][j] for j in range(n)] + [params[j][1] + st[7][j] for j in range(n)] + [w, st[1]]
        error = max(abs(float(a) - bb) for a, bb in zip(result.x, expected))
        residual = max(abs(float(a)) for a in nodal_residual(result.x))
        assert error < 1e-11 and residual < 1e-12
        report["direct_nodal_solve_checks"].append({"N": n, "kappa": kappa,
            "max_solution_discrepancy": error, "max_direct_nodal_residual": residual,
            "solver_success": bool(result.success)})

report["summary"] = {
    "joint_cases": len(report["joint_limit_checks"]),
    "lossless_cases": len(report["lossless_affine_checks"]),
    "direct_nodal_solve_cases": len(report["direct_nodal_solve_checks"]),
    "maximum_direct_node_residual": max(x["max_direct_physical_node_residual"] for x in report["joint_limit_checks"]),
    "maximum_phase_reconstruction_residual": max(x["phase_reconstruction_residual"] for x in report["joint_limit_checks"]),
    "maximum_affine_relative_error": max(x["relative_affine_error"] for x in report["lossless_affine_checks"]),
    "maximum_direct_solve_discrepancy": max(x["max_solution_discrepancy"] for x in report["direct_nodal_solve_checks"]),
}
output = BASE / "independent_weak_chord_check.json"
output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(report["summary"], indent=2))
for r in report["joint_limit_checks"]:
    if r["regime"] in {"product_scale", "slow_decay"}:
        print(r["N"], r["regime"], "N*kappa", r["N_kappa"], "scaled error", r["normalized_asymptotic_discrepancy"])
