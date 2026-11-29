"""Independent finite-stiffness checks of the author's tree embedding.

Solves all original node equations, including actual transfer terminals that do
not coincide with the retained weak-edge endpoints. No author code is imported.
Numerical checks do not replace the IFT or global uniqueness proof.
"""
from pathlib import Path
import hashlib
import json
import math
import numpy as np
from scipy.optimize import brentq, root

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results"
PHI = math.pi / 6
DELTA = PHI
GAMMA = math.pi / 12
SAFE_ACTIVE = math.pi / 5
C = math.cos(PHI)
S = math.sin(PHI)
LAMBDA = 1 - math.sqrt(3) / 2
GOOD = math.sqrt(3) / 2

def h(x):
    return C * math.sin(x) + 2 * S * math.sin(x / 2) ** 2

def U(y):
    return -h(-y)

def connected_components(n, edges):
    neighbors = [set() for _ in range(n)]
    for i, j in edges:
        neighbors[i].add(j)
        neighbors[j].add(i)
    seen, result = set(), []
    for start in range(n):
        if start in seen:
            continue
        group, stack = set(), [start]
        while stack:
            v = stack.pop()
            if v in group:
                continue
            group.add(v)
            stack.extend(neighbors[v] - group)
        seen |= group
        result.append(group)
    return result

CASES = [
    {"name": "four_node_internal_attachment", "n": 4,
     "active": (0, 1), "passive": (0, 3), "strong": [(0, 2)],
     "positive_terminal": 1, "negative_terminal": 2,
     "droops": [0.7, 2.1, 0.4, 1.6]},
    {"name": "five_node_deep_offpath_edge", "n": 5,
     "active": (1, 2), "passive": (3, 4), "strong": [(1, 0), (1, 3)],
     "positive_terminal": 2, "negative_terminal": 0,
     "droops": [0.25, 1.3, 0.7, 2.4, 0.9]},
    {"name": "five_node_spine_internal_attachment_skew_droops", "n": 5,
     "active": (2, 3), "passive": (1, 4), "strong": [(0, 1), (1, 2)],
     "positive_terminal": 3, "negative_terminal": 0,
     "droops": [10.0, 0.01, 0.7, 1.2, 0.03]},
]

report = {
    "nature": "independent floating-point validation of finite embeddings; not interval certification or a final/value audit",
    "source_sha256": hashlib.sha256((ROOT.parent / "paper.md").read_bytes()).hexdigest(),
    "cases": [],
}

for case in CASES:
    n, strong = case["n"], case["strong"]
    d = np.array(case["droops"], dtype=float)
    e, b = case["active"], case["passive"]
    groups = connected_components(n, strong)
    C0 = next(g for g in groups if e[0] in g)
    C1 = next(g for g in groups if e[1] in g)
    C2 = next(g for g in groups if b[1] in g)
    assert b[0] in C0 and len({tuple(sorted(g)) for g in [C0, C1, C2]}) == 3
    assert case["positive_terminal"] in C1 and case["negative_terminal"] in C0
    D0, D1, D2 = [float(sum(d[v] for v in g)) for g in [C0, C1, C2]]
    ratio = (D0 + D1) / D2
    k = 2 * LAMBDA / (h(GAMMA) + ratio * U(GAMMA))
    WD = lambda y: k * (h(y) + ratio * U(y))
    ybad = brentq(lambda y: WD(y) - LAMBDA, 0, GAMMA, xtol=1e-15)
    r = ybad / 2
    bad = -h(-DELTA) + D1 * k * U(ybad) / D2
    assert 0 < bad < GOOD
    ns = len(strong)
    Bstrong = np.zeros((n, ns))
    for j, (tail, head) in enumerate(strong):
        Bstrong[tail, j] = C
        Bstrong[head, j] = -C
    transfer = np.zeros(n)
    transfer[case["positive_terminal"]] = 1
    transfer[case["negative_terminal"]] = -1
    baseline = np.zeros(n)
    baseline[e[0]] += h(DELTA)
    baseline[e[1]] += h(-DELTA)

    def stable_strong(tau, Y):
        if tau == 0:
            return C * Y
        return C * math.sin(tau * Y) / tau + 2 * S * math.sin(tau * Y / 2) ** 2 / tau

    def nodal(z, tau, epsilon):
        Y, x, y, omega = z[:ns], z[ns], z[ns+1], z[ns+2]
        result = d * omega - baseline - epsilon * transfer
        result[e[0]] += h(x)
        result[e[1]] += h(-x)
        result[b[0]] += k * h(y)
        result[b[1]] += k * h(-y)
        for j, (tail, head) in enumerate(strong):
            result[tail] += stable_strong(tau, Y[j])
            result[head] += stable_strong(tau, -Y[j])
        return result

    def jacobian(z, tau, epsilon):
        J = np.zeros((n, n))
        for j, (tail, head) in enumerate(strong):
            J[tail, j] = math.cos(tau*z[j] - PHI)
            J[head, j] = -math.cos(tau*z[j] + PHI)
        x, y = z[ns], z[ns+1]
        J[e[0], ns] = math.cos(x - PHI)
        J[e[1], ns] = -math.cos(x + PHI)
        J[b[0], ns+1] = k * math.cos(y - PHI)
        J[b[1], ns+1] = -k * math.cos(y + PHI)
        J[:, ns+2] = d
        return J

    case_report = {**case, "components": [sorted(g) for g in [C0, C1, C2]],
        "aggregate_droops": [D0, D1, D2], "passive_strength": k,
        "passive_safe_radius": r, "bad_transfer": bad, "good_transfer": GOOD,
        "tau_zero_checks": [], "finite_A_checks": []}

    for label, epsilon, xseed, yseed, omegaseed in [
        ("baseline", 0, DELTA, 0, 0),
        ("bad", bad, 0, ybad, k * U(ybad) / D2),
        ("nonzero_good", GOOD, -DELTA, 0, 0),
    ]:
        start = np.array([0.0] * ns + [xseed, yseed, omegaseed])
        residual = nodal(start, 0, epsilon)
        Yseed = np.linalg.lstsq(Bstrong, -residual, rcond=None)[0]
        start[:ns] = Yseed
        seed_residual = float(np.max(np.abs(nodal(start, 0, epsilon))))
        seed_sigma = float(np.linalg.svd(jacobian(start, 0, epsilon), compute_uv=False)[-1])
        assert seed_residual < 1e-12 and seed_sigma > 0
        case_report["tau_zero_checks"].append({"label": label, "max_full_nodal_residual": seed_residual,
            "minimum_full_jacobian_singular_value": seed_sigma,
            "strong_scaled_angles": [float(y) for y in Yseed]})
        for A in [50.0, 200.0, 1000.0]:
            tau = 1 / A
            sol = root(nodal, start, args=(tau, epsilon), jac=jacobian, tol=1e-11)
            z = sol.x
            res = float(np.max(np.abs(nodal(z, tau, epsilon))))
            x, y, omega = [float(q) for q in z[-3:]]
            strong_angles = [tau * float(q) for q in z[:ns]]
            safe_slack = min([SAFE_ACTIVE - abs(x), r - abs(y)] + [SAFE_ACTIVE - abs(q) for q in strong_angles])
            wide_slack = min([SAFE_ACTIVE - abs(x), GAMMA - abs(y)] + [SAFE_ACTIVE - abs(q) for q in strong_angles])
            assert res < 1e-11
            assert wide_slack > 0
            if label == "bad":
                assert y > r and safe_slack < 0
            else:
                assert safe_slack > 0

            # Reconstruct phases in gauge theta_0=0, then evaluate original sine
            # laws with strength A, rather than the stable rescaled formula.
            edges = [e, b] + strong
            angles = np.array([x, y] + strong_angles)
            incidence = np.zeros((n-1, n))
            for j, (tail, head) in enumerate(edges):
                incidence[j, tail] = 1
                incidence[j, head] = -1
            theta = np.r_[0.0, np.linalg.solve(incidence[:, 1:], angles)]
            original = d * omega - baseline - epsilon * transfer
            for (tail, head), strength in zip(edges, [1.0, k] + [A] * ns):
                angle = float(theta[tail] - theta[head])
                original[tail] += strength * (math.sin(angle-PHI) + S)
                original[head] += strength * (math.sin(-angle-PHI) + S)
            original_res = float(np.max(np.abs(original)))
            assert original_res < 2e-10
            case_report["finite_A_checks"].append({"label": label, "A": A, "epsilon": epsilon,
                "solver_success": bool(sol.success), "solver_message": str(sol.message),
                "weak_x": x, "weak_y": y, "omega": omega,
                "strong_angles": strong_angles, "safe_slack": safe_slack,
                "wide_slack": wide_slack, "max_scaled_nodal_residual": res,
                "max_original_phase_nodal_residual": original_res})
    report["cases"].append(case_report)

all_checks = [x for c in report["cases"] for x in c["finite_A_checks"]]
report["summary"] = {
    "fixed_tree_examples": len(CASES), "finite_network_witnesses_checked": len(all_checks),
    "all_original_droops_preserved": True,
    "maximum_scaled_node_residual": max(x["max_scaled_nodal_residual"] for x in all_checks),
    "maximum_original_node_residual": max(x["max_original_phase_nodal_residual"] for x in all_checks),
    "minimum_good_safety_slack": min(x["safe_slack"] for x in all_checks if x["label"] != "bad"),
    "minimum_bad_passive_violation": min(-x["safe_slack"] for x in all_checks if x["label"] == "bad"),
    "minimum_bad_wider_box_slack": min(x["wide_slack"] for x in all_checks if x["label"] == "bad"),
}
(OUT / "independent_tree_embedding_check.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(report["summary"], indent=2))
for c in report["cases"]:
    print(c["name"], "aggregate D", c["aggregate_droops"], "bad transfer", c["bad_transfer"])
