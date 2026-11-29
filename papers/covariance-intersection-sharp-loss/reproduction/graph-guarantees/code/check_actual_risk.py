"""Exact finite checks for the analytic CI actual-risk constructions.

These checks do not certify the universal statements. They evaluate explicit
rational instances, the common-covariance lower bound, the induced gains and
the simultaneously attaining diagonal Gaussian coupling. No SDP solver is used.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def ci_risk_from_standard_deviations(stds, weights):
    m, n = len(stds), len(stds[0])
    information = [
        sum(weights[i] / stds[i][j] ** 2 for i in range(m))
        for j in range(n)
    ]
    gains = [
        [weights[i] / stds[i][j] ** 2 / information[j] for j in range(n)]
        for i in range(m)
    ]
    assert all(sum(gains[i][j] for i in range(m)) == 1 for j in range(n))
    actual = sum(
        sum(gains[i][j] * stds[i][j] for i in range(m)) ** 2
        for j in range(n)
    )
    minimax = sum(min(stds[i][j] ** 2 for i in range(m)) for j in range(n))
    report = sum(1 / x for x in information)
    assert actual <= report
    assert minimax <= actual
    return actual, minimax, report


def compositions(total, length):
    if length == 1:
        yield (total,)
    else:
        for first in range(total + 1):
            for tail in compositions(total - first, length - 1):
                yield (first,) + tail


out = {"arithmetic": "fractions.Fraction", "universal_proof_claim": False}

# n+1-source decoy: c is rational, so its risk and KKT gap are exact
# even when its standard deviation is irrational.
decoys = []
for n in (2, 3, 5, 10, 25, 100):
    eps = F(1, 100 * n * n)
    bound = F(n) / (1 + (n - 1) * eps)
    c = bound * (1 - F(1, 100 * n))
    assert 1 < c < bound
    t = 1 + (n - 1) * eps
    gap = n * c - c * c * t
    assert gap > 0
    actual, optimum = n * c, F(n)
    assert actual / optimum == c
    decoys.append({
        "n": n, "m": n + 1, "epsilon": str(eps), "c": str(c),
        "strict_vertex_derivative": str(gap),
        "actual_risk": str(actual), "minimax_risk": str(optimum),
        "actual_ratio": str(c),
    })
out["decoy_instances"] = decoys

# d=s^2 makes t=1+sqrt(d)=1+s rational, allowing exact verification
# of the all-weights family's optimizing parameter and reported/actual risks.
families = []
for s in (2, 3, 4, 6):
    d, t = s * s, F(1 + s)
    stds = [[F(1) if i == j else t for j in range(d)] for i in range(d)]
    weights = [F(1, d)] * d
    actual, optimum, report = ci_risk_from_standard_deviations(stds, weights)
    ratio = F((1 + s) ** 2, 4)
    assert optimum == d
    assert actual == d * ratio
    q = 1 / t
    closed_report = F(d * d) / (1 + (d - 1) * q * q)
    assert report == closed_report
    families.append({
        "n": d, "m": d, "t": str(t),
        "actual_risk": str(actual), "minimax_risk": str(optimum),
        "reported_trace": str(report), "actual_ratio": str(ratio),
    })
out["exact_maximizing_symmetric_instances"] = families

# Finite rational simplex enumerations are diagnostics for the analytic strict
# convexity proof, including zero weights and all simplex vertices.
simplex = []
for d, t, denominator in ((2, F(2), 48), (3, F(3), 24), (4, F(3), 12)):
    stds = [[F(1) if i == j else t for j in range(d)] for i in range(d)]
    baseline, _, base_report = ci_risk_from_standard_deviations(stds, [F(1, d)] * d)
    count = equality = 0
    for comp in compositions(denominator, d):
        weights = [F(x, denominator) for x in comp]
        actual, optimum, report = ci_risk_from_standard_deviations(stds, weights)
        assert optimum == d
        assert actual >= baseline
        assert report >= base_report
        if actual == baseline:
            assert weights == [F(1, d)] * d
            equality += 1
        count += 1
    assert equality == 1
    simplex.append({"d": d, "t": str(t), "denominator": denominator,
                    "weights_checked": count, "equality_weights": equality})
out["simplex_diagnostics"] = simplex

# A source is CI-minimax exactly when every positive-weight source is a
# coordinatewise simultaneous minimum. Check two transparent equality cases
# and a strict complementary case, using rational standard deviations.
equality_cases = [
    ([[F(1), F(2)], [F(2), F(3)]], [F(1), F(0)], True),
    ([[F(1), F(2)], [F(1), F(2)]], [F(2, 7), F(5, 7)], True),
    ([[F(1), F(2)], [F(2), F(1)]], [F(1, 2), F(1, 2)], False),
]
for stds, weights, should_equal in equality_cases:
    actual, optimum, _ = ci_risk_from_standard_deviations(stds, weights)
    assert (actual == optimum) is should_equal
out["equality_diagnostics"] = len(equality_cases)
out["result"] = "PASS"
dest = Path(__file__).resolve().parent.parent / "results" / "actual_risk_exact.json"
dest.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")
print(json.dumps({"result": out["result"], "file": str(dest),
                  "decoy_instances": len(decoys),
                  "symmetric_instances": len(families),
                  "simplex_weights_checked": sum(x["weights_checked"] for x in simplex)}))
