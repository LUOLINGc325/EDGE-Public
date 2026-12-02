#!/usr/bin/env python3
"""Exact rational geometry and high-precision diagnostics for atomization.

The algebraic assertions use Fraction. Entropy/KL diagnostics use mpmath
at 90 decimal digits and are not interval certificates or analytic proofs.
SLSQP is an actual floating-point solve, followed by an exactly feasible
rational mass vector and a high-precision primal/dual gap diagnostic.
"""

from __future__ import annotations

from bisect import bisect_left
from fractions import Fraction as F
import json
import math
from pathlib import Path
import platform
import sys

import mpmath as mp
import numpy as np
import scipy
from scipy.optimize import minimize

mp.mp.dps = 90
TOL = mp.mpf("1e-75")
COUNTS = {"exact_rational_assertions": 0, "high_precision_assertions": 0}


def exact(ok: bool, label: str) -> None:
    if not ok:
        raise AssertionError(label)
    COUNTS["exact_rational_assertions"] += 1


def numeric(ok: bool, label: str) -> None:
    if not ok:
        raise AssertionError(label)
    COUNTS["high_precision_assertions"] += 1


def m(x) -> mp.mpf:
    if isinstance(x, F):
        return mp.mpf(x.numerator) / x.denominator
    return mp.mpf(x)


def textnum(x) -> str:
    return mp.nstr(x, 55)


def fs(x: F) -> str:
    return str(x)


def xlogx(x):
    return x * mp.log(x) if x > 0 else mp.mpf(0)


def make_grid(knots: list[F], d: F, A: F = F(1)) -> list[F]:
    points = set()
    for b in knots:
        for k in range(math.ceil(-b / d), math.floor((A - b) / d) + 1):
            points.add(b + k * d)
    grid = sorted(points)
    exact(grid[0] == 0 and grid[-1] == A, "grid endpoints")
    exact(len(grid) <= len(knots) * (math.floor(A / d) + 1),
          "general candidate support bound")
    for g in grid:
        for sign in (-1, 1):
            y = g + sign * d
            exact(not (0 <= y <= A) or y in points, "translation closure")
    return grid


def kernel(x: F, grid: list[F]) -> dict[F, F]:
    i = bisect_left(grid, x)
    if i < len(grid) and grid[i] == x:
        return {x: F(1)}
    a, b = grid[i - 1], grid[i]
    out = {a: (b - x) / (b - a), b: (x - a) / (b - a)}
    exact(sum(out.values(), F(0)) == 1, "local probability")
    exact(sum(y * p for y, p in out.items()) == x, "local first moment")
    exact(all(p >= 0 for p in out.values()), "local nonnegativity")
    return out


def project(mu: dict[F, F], grid: list[F]) -> dict[F, F]:
    out = {g: F(0) for g in grid}
    for x, p in mu.items():
        for g, w in kernel(x, grid).items():
            out[g] += p * w
    exact(sum(out.values(), F(0)) == 1, "projection mass")
    exact(sum(x * p for x, p in mu.items()) ==
          sum(x * p for x, p in out.items()), "projection mean")
    exact(all(p >= 0 for p in out.values()), "projection nonnegative")
    return {x: p for x, p in out.items() if p}


def output_steps(mu: dict[F, F], d: F, noise: list[F]):
    ends = sorted({x + k * d for x in mu
                   for k in range(len(noise) + 1)})
    cells = []
    for a, b in zip(ends, ends[1:]):
        mid = (a + b) / 2
        density = sum(
            p * ak / d
            for x, p in mu.items()
            for k, ak in enumerate(noise)
            if x + k * d < mid < x + (k + 1) * d
        )
        cells.append((a, b, density))
    exact(sum((b - a) * q for a, b, q in cells) == 1,
          "exact output mass")
    return cells


def density_at(cells, x: F) -> F:
    for a, b, q in cells:
        if a < x < b:
            return q
    return F(0)


def integrate_density(cells, a: F, b: F) -> F:
    return sum(max(F(0), min(b, right) - max(a, left)) * q
               for left, right, q in cells)


def information(cells, d: F, noise: list[F]):
    hout = -sum(m(b - a) * xlogx(m(q)) for a, b, q in cells)
    hnoise = mp.log(m(d)) - sum(xlogx(m(ak)) for ak in noise)
    return hout - hnoise


def relative_entropy(first, second):
    ends = sorted({x for cells in (first, second)
                   for a, b, _ in cells for x in (a, b)})
    total = mp.mpf(0)
    for a, b in zip(ends, ends[1:]):
        x = (a + b) / 2
        p, q = density_at(first, x), density_at(second, x)
        exact(p == 0 or q > 0, "projected output covers original output")
        if p:
            total += m(b - a) * m(p) * mp.log(m(p / q))
    return total


def finite_matrix(grid: list[F], d: F, noise: list[F]):
    ends = sorted({g + k * d for g in grid
                   for k in range(len(noise) + 1)})
    rows = []
    for a, b in zip(ends, ends[1:]):
        mid = (a + b) / 2
        row = []
        for g in grid:
            v = sum(ak for k, ak in enumerate(noise)
                    if g + k * d < mid < g + (k + 1) * d)
            row.append((b - a) * v / d)
        rows.append(row)
    for i in range(len(grid)):
        exact(sum(row[i] for row in rows) == 1, "finite channel column sum")
    exact(all(v >= 0 for row in rows for v in row), "finite channel positive")
    return ends, rows


def cost_fn(knots: list[F], values: list[F], heights: list[F]):
    def cost(x: F) -> F:
        if x == knots[-1]:
            return values[-1]
        j = next(j for j in range(len(knots) - 1)
                 if knots[j] <= x < knots[j + 1])
        a, b = knots[j], knots[j + 1]
        line = values[j] + (x - a) * (values[j + 1] - values[j]) / (b - a)
        return line + heights[j] * (x - a) * (b - x)
    return cost


def grid_law(grid: list[F]) -> dict[F, F]:
    weights = [F(i + 1) for i in range(len(grid))]
    if len(weights) > 2:
        weights[1] = F(0)
    total = sum(weights)
    return {x: w / total for x, w in zip(grid, weights)}


def verify_one(name, knots, values, heights, d, noise, mu, label):
    grid = make_grid(knots, d)
    c = cost_fn(knots, values, heights)
    rounded = project(mu, grid)
    original_cost = sum(p * c(x) for x, p in mu.items())
    rounded_cost = sum(p * c(x) for x, p in rounded.items())
    exact(rounded_cost <= original_cost, "concave-cell cost nonincrease")
    q, qhat = output_steps(mu, d, noise), output_steps(rounded, d, noise)
    ends, W = finite_matrix(grid, d, noise)
    for a, b in zip(ends, ends[1:]):
        average = integrate_density(q, a, b) / (b - a)
        exact(average == density_at(qhat, (a + b) / 2),
              "output-cell averaging commutes with projection")
    old, new = information(q, d, noise), information(qhat, d, noise)
    kl = relative_entropy(q, qhat)
    defect = abs(new - old - kl)
    numeric(defect < TOL, "information gain equals output KL")
    off_grid = any(p and x not in grid for x, p in mu.items())
    if off_grid:
        numeric(new - old > 0, "strict information gain off grid")
    else:
        exact(rounded == {x: p for x, p in mu.items() if p}, "grid law fixed")
        numeric(abs(new - old) < TOL, "grid equality")
    return {
        "cost": name, "input": label, "d": fs(d),
        "noise": [fs(a) for a in noise], "grid_nodes": len(grid),
        "grid": [fs(g) for g in grid],
        "original_cost": fs(original_cost), "projected_cost": fs(rounded_cost),
        "original_information": textnum(old), "projected_information": textnum(new),
        "gain": textnum(new - old), "kl": textnum(kl),
        "identity_absolute_error": textnum(defect),
        "strict_off_grid": off_grid,
    }


def finite_information(W, p):
    q = [sum(m(w) * pi for w, pi in zip(row, p)) for row in W]
    hi = [-sum(xlogx(m(row[i])) for row in W)
          for i in range(len(p))]
    return -sum(xlogx(qh) for qh in q) - sum(pi * h for pi, h in zip(p, hi)), q


def finite_divergences(W, q):
    return [sum(m(row[i]) * mp.log(m(row[i]) / qh)
                for row, qh in zip(W, q) if row[i])
            for i in range(len(W[0]))]


def sharp_examples():
    rows = []
    for K in range(1, 7):
        knots = [F(j, K) for j in range(K + 1)]
        node_cost = [F(j * (j + 1), K * (K + 1)) for j in range(K + 1)]
        slopes = [F(2 * j, K + 1) for j in range(1, K + 1)]
        for d in (F(1), F(3, 2), F(2)):
            lam = mp.mpf("0.7")
            cdf = [1 / (1 + mp.exp(-lam * m(d) * m(s))) for s in slopes]
            p = [cdf[0]] + [cdf[j] - cdf[j - 1] for j in range(1, K)] + [1 - cdf[-1]]
            numeric(all(pi > 0 for pi in p), "sharp family all atoms positive")
            numeric(abs(sum(p) - 1) < TOL, "sharp family normalized")
            grid = make_grid(knots, d)
            exact(grid == knots, "d>=A support set is original knots")
            _, W = finite_matrix(grid, d, [F(1)])
            info, q = finite_information(W, p)
            divs = finite_divergences(W, q)
            scores = [v - lam * m(ci) for v, ci in zip(divs, node_cost)]
            score_span = max(scores) - min(scores)
            numeric(score_span < TOL, "sharp family exact KKT equalities")
            B = sum(pi * m(ci) for pi, ci in zip(p, node_cost))
            numeric(0 < B < mp.mpf("0.5"), "sharp family active budget")
            rows.append({
                "K": K, "d": fs(d), "lambda": textnum(lam),
                "support_count": len(p), "masses": [textnum(pi) for pi in p],
                "budget": textnum(B), "information": textnum(info),
                "minimum_mass": textnum(min(p)), "kkt_score_span": textnum(score_span),
            })
    return rows


def slsqp_example():
    d, b, B = F(2, 5), F(1, 3), F(1, 60)
    knots = [F(0), b, F(1)]
    grid = make_grid(knots, d)
    oldgrid = make_grid([F(0), F(1)], d)
    costs = [abs(g - b) for g in grid]
    exact(len(grid) == 8 and len(oldgrid) == 6, "example grid cardinalities")
    exact(b not in oldgrid and b in grid, "new breakpoint is essential")
    exact(min(abs(g - b) for g in oldgrid) == F(1, 15),
          "old support minimum cost")
    exact(min(ci for ci in costs if ci) == F(1, 15),
          "new support positive cost gap")
    exact(B < F(1, 15), "old six-point support entirely infeasible")
    _, W = finite_matrix(grid, d, [F(1)])
    Wn = np.asarray([[float(x) for x in row] for row in W])
    cn = np.asarray([float(c) for c in costs])
    conditional_h = -np.sum(
        np.where(Wn > 0, Wn * np.log(np.maximum(Wn, 1e-300)), 0), axis=0)
    ib = grid.index(b)
    p0 = np.full(len(grid), 0.01 / len(grid))
    p0[ib] += 0.99
    exact(sum(F(str(x)) * ci for x, ci in zip(p0, costs)) < B,
          "numerical initial point strictly feasible")

    def objective(p):
        q = Wn @ p
        return float(np.sum(q * np.log(np.maximum(q, 1e-300)))
                     + np.dot(p, conditional_h))

    def jacobian(p):
        q = Wn @ p
        return Wn.T @ (np.log(np.maximum(q, 1e-300)) + 1) + conditional_h

    sol = minimize(
        objective, p0, jac=jacobian, method="SLSQP",
        bounds=[(0, 1)] * len(grid),
        constraints=[
            {"type": "eq", "fun": lambda p: np.sum(p) - 1,
             "jac": lambda p: np.ones(len(p))},
            {"type": "ineq", "fun": lambda p: float(B) - cn @ p,
             "jac": lambda p: -cn},
        ],
        options={"maxiter": 4000, "ftol": 1e-14, "disp": False},
    )
    # Preserve SLSQP's real status. A single local high-precision correction
    # resolves its tiny active-constraint/line-search residual when possible.
    refinement = {"attempted": True, "converged": False,
                  "scope": "Local high-precision KKT root; not interval-certified"}
    raw_p = [F(str(max(0.0, float(x)))) for x in sol.x]
    try:
        mp_initial = [m(x) for x in raw_p]
        initial_info, initial_q = finite_information(W, mp_initial)
        initial_divs = finite_divergences(W, initial_q)
        fit = np.linalg.lstsq(
            np.column_stack((cn, np.ones(len(grid)))),
            np.asarray([float(v) for v in initial_divs]), rcond=None)[0]
        lam0, nu0 = m(str(max(0.0, fit[0]))), m(str(fit[1]))

        def equations(*z):
            pv, lv, nv = list(z[:-2]), z[-2], z[-1]
            _, qv = finite_information(W, pv)
            dv = finite_divergences(W, qv)
            return tuple(di - lv * m(ci) - nv for di, ci in zip(dv, costs)) + (
                sum(pv) - 1, sum(pi * m(ci) for pi, ci in zip(pv, costs)) - m(B))

        root = mp.findroot(
            equations, tuple(mp_initial + [lam0, nu0]),
            tol=mp.mpf("1e-76"), maxsteps=25, verify=True)
        root_values = list(root)
        root_p = root_values[:-2]
        residual = max(abs(x) for x in equations(*root_values))
        numeric(all(pi > 0 for pi in root_p) and root_values[-2] > 0,
                "local KKT correction positive probabilities and multiplier")
        numeric(residual < mp.mpf("1e-70"), "local KKT correction residual")
        raw_p = [F(mp.nstr(pi, 78)) for pi in root_p]
        refinement.update({
            "converged": True, "maximum_residual": textnum(residual),
            "lambda": textnum(root_values[-2]), "nu": textnum(root_values[-1]),
            "masses": [textnum(pi) for pi in root_p],
        })
    except (ValueError, ZeroDivisionError, TypeError) as exc:
        refinement["error"] = repr(exc)
    total = sum(raw_p)
    rational_p = [pi / total for pi in raw_p]
    cost = sum(ci * pi for ci, pi in zip(costs, rational_p))
    if cost > B:
        theta = B / cost
        rational_p = [theta * pi for pi in rational_p]
        rational_p[ib] += 1 - theta
    # A tiny exactly feasible full-support mixture ensures positive dual Q.
    eps = F(1, 10**40) if refinement["converged"] else F(1, 10**12)
    positive_feasible = [F(1, 800)] * len(grid)
    positive_feasible[ib] += F(99, 100)
    exact(sum(positive_feasible) == 1, "positive feasible auxiliary mass")
    exact(sum(ci * pi for ci, pi in zip(costs, positive_feasible)) < B,
          "positive feasible auxiliary budget")
    rational_p = [(1 - eps) * pi + eps * ui
                  for pi, ui in zip(rational_p, positive_feasible)]
    actual_cost = sum(ci * pi for ci, pi in zip(costs, rational_p))
    exact(sum(rational_p) == 1 and min(rational_p) > 0,
          "postprocessed primal exactly normalized and positive")
    exact(actual_cost <= B, "postprocessed primal exact budget feasibility")
    exact(rational_p[ib] >= F(3, 4),
          "grid-supported feasible input must put >=3/4 at breakpoint")
    lower, q = finite_information(W, [m(pi) for pi in rational_p])
    divs = finite_divergences(W, q)
    candidates = [mp.mpf(0)]
    for i in range(len(grid)):
        for j in range(i):
            if costs[i] != costs[j]:
                z = (divs[i] - divs[j]) / m(costs[i] - costs[j])
                if z >= 0:
                    candidates.append(z)
    uppers = [(lam * m(B) + max(di - lam * m(ci)
                               for di, ci in zip(divs, costs)), lam)
              for lam in candidates]
    upper, lam = min(uppers, key=lambda z: z[0])
    gap = upper - lower
    numeric(gap >= -TOL, "high precision weak duality")
    # An independent explicit feasible two-point witness.
    witness = {b: F(3, 4), F(2, 5): F(1, 4)}
    wi = information(output_steps(witness, d, [F(1)]), d, [F(1)])
    formula = -(mp.mpf(1) / 6) * (
        mp.mpf(1) / 4 * mp.log(mp.mpf(1) / 4)
        + mp.mpf(3) / 4 * mp.log(mp.mpf(3) / 4))
    numeric(abs(wi - formula) < TOL, "explicit two-point lower witness")
    numeric(lower >= wi - mp.mpf("1e-10"), "solver exceeds explicit witness")
    return {
        "d": fs(d), "breakpoint": fs(b), "budget": fs(B),
        "grid": [fs(g) for g in grid], "old_grid": [fs(g) for g in oldgrid],
        "costs": [fs(ci) for ci in costs],
        "finite_channel_matrix": [[fs(w) for w in row] for row in W],
        "old_grid_minimum_cost": "1/15",
        "old_grid_has_feasible_input": False,
        "breakpoint_mass_lower_bound": "3/4",
        "bound_scope": "Only grid-supported feasible inputs, hence in particular the unique optimum; not every continuum feasible input.",
        "solver": "scipy.optimize.minimize(method='SLSQP')",
        "success": bool(sol.success), "status": int(sol.status),
        "message": str(sol.message), "iterations": int(sol.nit),
        "raw_masses": [float(x) for x in sol.x],
        "raw_cost": float(cn @ sol.x),
        "raw_sum": float(np.sum(sol.x)),
        "high_precision_kkt_refinement": refinement,
        "primal_postprocessing": "Convert selected numerical masses to rational probabilities, normalize, mix with minimum-cost node if needed, then add an exactly feasible full-support mixture.",
        "positive_mixture_weight": fs(eps),
        "exact_feasible_masses": [fs(pi) for pi in rational_p],
        "exact_feasible_cost": fs(actual_cost),
        "breakpoint_mass": textnum(m(rational_p[ib])),
        "lower_nats": textnum(lower), "upper_nats": textnum(upper),
        "primal_dual_gap_nats": textnum(gap),
        "dual_lambda": textnum(lam),
        "dual_output_probabilities": [textnum(qh) for qh in q],
        "exact_dual_output_probabilities": [
            fs(sum(w * pi for w, pi in zip(row, rational_p))) for row in W],
        "explicit_two_point_lower_nats": textnum(wi),
        "certificate_status": "Exact rational feasibility and matrix checks; high-precision primal/dual arithmetic diagnostic, not an outward-rounded interval certificate.",
    }


def main():
    specs = [
        ("affine", [F(0), F(1)], [F(0), F(1)], [F(0)]),
        ("concave_nonmonotone_hump", [F(0), F(1)], [F(0), F(0)], [F(3)]),
        ("v_shaped_piecewise_affine", [F(0), F(1, 3), F(1)],
         [F(1, 3), F(0), F(2, 3)], [F(0), F(0)]),
        ("two_concave_nonmonotone_quadratics", [F(0), F(1, 3), F(1)],
         [F(2, 5), F(0), F(3, 5)], [F(4), F(2)]),
        ("three_concave_quadratics", [F(0), F(1, 4), F(2, 3), F(1)],
         [F(1, 7), F(2, 3), F(1, 8), F(4, 5)],
         [F(2), F(1), F(3, 2)]),
    ]
    widths = [F(1, 7), F(1, 3), F(2, 5), F(3, 7), F(1, 2),
              F(3, 4), F(1), F(4, 3), F(2)]
    laws = [
        ("mixed_rational_with_zero_weight",
         {F(0): F(1, 10), F(1, 11): F(1, 5), F(2, 9): F(0),
          F(7, 15): F(3, 10), F(5, 6): F(1, 4), F(1): F(3, 20)}),
        ("interior_dirac", {F(37, 101): F(1)}),
    ]
    cases = []
    for name, knots, values, heights in specs:
        for d in widths:
            grid = make_grid(knots, d)
            for noise in ([F(1)], [F(1, 3), F(0), F(2, 3)]):
                for label, mu in laws + [("grid_supported_control", grid_law(grid))]:
                    exact(sum(mu.values()) == 1, "test source normalized")
                    cases.append(verify_one(name, knots, values, heights,
                                            d, noise, mu, label))
    sharp = sharp_examples()
    example = slsqp_example()
    report = {
        "schema": "atomization-checks-v1",
        "researcher_role": "coauthor reproduction; not an independent final audit",
        "precision_decimal_digits": mp.mp.dps,
        "diagnostic_tolerance": str(TOL),
        "counts": COUNTS,
        "cases": len(cases),
        "uniform_noise_cases": sum(c["noise"] == ["1"] for c in cases),
        "lattice_step_noise_cases": sum(c["noise"] != ["1"] for c in cases),
        "strict_off_grid_cases": sum(c["strict_off_grid"] for c in cases),
        "grid_equality_controls": sum(not c["strict_off_grid"] for c in cases),
        "sharp_support_examples": len(sharp),
        "all_assertions_passed": True,
        "environment": {
            "python": sys.version.split()[0], "platform": platform.platform(),
            "mpmath": mp.__version__, "numpy": np.__version__, "scipy": scipy.__version__,
        },
        "scope": [
            "Rational probability, mean, grid geometry, cost comparisons, finite-channel columns and exact output averaging identities.",
            "90-digit entropy/KL comparisons including zero weights, resonances, nonresonant widths and d>1.",
            "Actual SLSQP solve and high-precision primal/dual gap for the eight-node breakpoint example.",
            "Sharp K+1 support family for K=1..6 and d=1,3/2,2.",
        ],
        "not_claimed": [
            "Numerical tests are not universal analytic proof.",
            "mpmath and SLSQP diagnostics are not interval-certified entropy bounds.",
            "No Lean source, compilation, axiom check or formal proof is executed.",
        ],
        "projection_checks": cases,
        "sharp_checks": sharp,
        "eight_node_example": example,
    }
    output = Path(__file__).resolve().parents[1] / "results" / "atomization_checks.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                      encoding="utf-8")
    print(json.dumps({k: report[k] for k in (
        "counts", "cases", "uniform_noise_cases", "lattice_step_noise_cases",
        "strict_off_grid_cases", "grid_equality_controls", "sharp_support_examples",
        "all_assertions_passed")}, indent=2))
    print(json.dumps({"example_success": example["success"],
                      "example_gap_nats": example["primal_dual_gap_nats"],
                      "example_lower_nats": example["lower_nats"],
                      "output": str(output)}, indent=2))


if __name__ == "__main__":
    main()
