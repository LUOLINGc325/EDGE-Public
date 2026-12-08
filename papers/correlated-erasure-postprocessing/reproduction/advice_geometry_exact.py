"""Exact rational certificate for the three-bit order-variance example.

This checks only a finite convex-program certificate. It is not a machine
proof of the asymptotic coding theorem and does not replace its written proof.
"""

from fractions import Fraction as Q
import json
from pathlib import Path


def as_text(value):
    if isinstance(value, Q):
        return str(value)
    if isinstance(value, dict):
        return {str(k): as_text(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [as_text(v) for v in value]
    return value


p = [Q(47, 100) if i in (1, 6) else Q(1, 100) for i in range(8)]
potential = [Q(0), Q(46, 25), Q(1), Q(71, 25), Q(1), Q(71, 25), Q(2), Q(96, 25)]
edges = [(s, a) for s in range(8) for a in range(8) if a != s and a & s == a]
flow = {
    (6, 2): Q(47, 284), (6, 4): Q(47, 284),
    (2, 0): Q(24, 284), (4, 0): Q(24, 284),
    (7, 3): Q(24, 284), (7, 5): Q(24, 284),
    (3, 1): Q(47, 284), (5, 1): Q(47, 284),
}

assert sum(p) == 1
assert all(potential[s] - potential[a] >= 1 for s, a in edges)
assert sum(flow.values()) == 1
assert all(e in edges and f > 0 for e, f in flow.items())
assert all(potential[s] - potential[a] == 1 for s, a in flow)

mean = sum(p[i] * potential[i] for i in range(8))
centered = [g - mean for g in potential]
variance = sum(p[i] * centered[i] ** 2 for i in range(8))
divergence = [Q(0) for _ in range(8)]
for (s, a), f in flow.items():
    divergence[s] += f
    divergence[a] -= f

assert sum(divergence) == 0
assert all(divergence[i] == p[i] * centered[i] / variance for i in range(8))
norm_squared = sum(divergence[i] ** 2 / p[i] for i in range(8))
assert variance * norm_squared == 1
assert mean == Q(48, 25)
assert variance == Q(71, 625)
assert norm_squared == Q(625, 71)
for s, a in edges:
    assert divergence[s] / p[s] - divergence[a] / p[a] >= norm_squared

cardinality = [Q(i.bit_count()) for i in range(8)]
cardinality_mean = sum(p[i] * cardinality[i] for i in range(8))
cardinality_variance = sum(p[i] * (cardinality[i] - cardinality_mean) ** 2 for i in range(8))
assert cardinality_variance == Q(29, 100)
assert variance < cardinality_variance

result = {
    "scope": "exact finite primal-dual certificate only",
    "passed": True,
    "support": "all eight subsets of a three-element set",
    "p": p,
    "strict_comparable_edges_checked": len(edges),
    "potential": potential,
    "potential_mean": mean,
    "centered_potential": centered,
    "potential_variance": variance,
    "active_flow": {f"{s}->{a}": f for (s, a), f in flow.items()},
    "flow_total": sum(flow.values()),
    "flow_divergence": divergence,
    "mahalanobis_norm_squared": norm_squared,
    "physical_cardinality_variance": cardinality_variance,
    "asymptotic_theorem_machine_proved": False,
}
target = Path(__file__).with_name("advice_geometry_exact.json")
target.write_text(json.dumps(as_text(result), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(json.dumps({"passed": True, "strict_edges": len(edges), "sigma_squared": str(variance), "output": str(target)}))
