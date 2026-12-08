#!/usr/bin/env python3
"""Finite exact-arithmetic diagnostics for STOCHASTIC_SPECTRUM.md.

All calculations use fractions.Fraction. These checks cover the allocation and
statistical constants, not the analytic Stieltjes construction or universal
validity of the research theorems. No Monte Carlo samples are used.
"""

from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from pathlib import Path
import json


ROOT = Path(__file__).resolve().parents[1]
COUNTS = {}


def require(group, condition):
    if not condition:
        raise AssertionError(group)
    COUNTS[group] = COUNTS.get(group, 0) + 1


def floor_q(x):
    return x.numerator // x.denominator


vectors = [
    (Q(1),),
    (Q(1), Q(-1)),
    (Q(1), Q(2)),
    (Q(1, 3), Q(-5, 7), Q(2)),
    (Q(0), Q(-2, 5), Q(9, 4), Q(1, 11)),
    (Q(3, 2), Q(-2, 3), Q(4, 5), Q(-5, 7), Q(6, 11)),
]
budgets = [Q(1, 3), Q(1), Q(5, 2), Q(10), Q(100)]

for a in vectors:
    active = [x for x in a if x]
    ell = sum(map(abs, active), Q(0))
    for budget in budgets:
        tau = [budget * abs(x) / ell for x in active]
        variance = sum((x * x / t for x, t in zip(active, tau)), Q(0))
        require("optimal_precision_total", sum(tau, Q(0)) == budget)
        require("optimal_precision_variance", variance == ell * ell / budget)
        for raw_weights in [
            [Q(1) for _ in active],
            [Q(j + 1) for j in range(len(active))],
            [Q((j + 1) ** 2) for j in range(len(active))],
        ]:
            denom = sum(raw_weights, Q(0))
            other_tau = [budget * x / denom for x in raw_weights]
            other_var = sum(
                (x * x / t for x, t in zip(active, other_tau)), Q(0)
            )
            require("other_allocations_not_better", other_var >= ell * ell / budget)

    n = len(a)
    ell_all = sum(map(abs, a), Q(0))
    for total in sorted({n + 1, n + 2, 2 * n, 5 * n + 3, 100}):
        counts = [1 + floor_q(Q(total - n) * abs(x) / ell_all) for x in a]
        require("integer_counts_within_budget", sum(counts) <= total)
        require("integer_counts_positive", all(k >= 1 for k in counts))
        require(
            "integer_counts_lower_bound",
            all(Q(k) >= Q(total - n) * abs(x) / ell_all for x, k in zip(a, counts)),
        )
        for sigma_sq in [Q(1, 4), Q(2), Q(9, 4)]:
            variance = sigma_sq * sum((x * x / k for x, k in zip(a, counts)), Q(0))
            bound = sigma_sq * ell_all * ell_all / (total - n)
            require("integer_allocation_variance", variance <= bound)
            if 2 * n <= total:
                require(
                    "integer_half_budget_bound",
                    variance <= 2 * sigma_sq * ell_all * ell_all / total,
                )

    # Perfect-square prices allow every weighted-optimal quantity to stay rational.
    for budget in budgets:
        indexed = [(j, x) for j, x in enumerate(a, start=1) if x]
        weighted_ell = sum((abs(x) * (j + 1) for j, x in indexed), Q(0))
        tau = [budget * abs(x) / ((j + 1) * weighted_ell) for j, x in indexed]
        cost = sum(((j + 1) ** 2 * t for (j, _), t in zip(indexed, tau)), Q(0))
        variance = sum((x * x / t for (_, x), t in zip(indexed, tau)), Q(0))
        require("weighted_cost_exact", cost == budget)
        require("weighted_variance_exact", variance == weighted_ell * weighted_ell / budget)

# delta_B = 1/(3 sqrt(1+B)); mean difference bound squared is 1/[4(1+B)].
for budget in budgets + [Q(1, 1000), Q(10**8)]:
    d_sq = Q(1, 4) / (1 + budget)
    kl_bound = budget * d_sq / 2
    tv_sq_bound = kl_bound / 2
    require("gaussian_kl_constant", kl_bound <= Q(1, 8))
    require("pinsker_tv_constant_squared", tv_sq_bound <= Q(1, 16))
    for gap in [Q(1, 100), Q(1, 4), Q(1, 2), Q(1)]:
        require("absolute_loss_constant", gap * Q(1, 2) * Q(3, 4) == Q(3, 8) * gap)
        require("squared_loss_constant", gap**2 * Q(1, 4) * Q(3, 4) == Q(3, 16) * gap**2)

# Finite probability laws and measurable estimators: direct integration of S.12.
probabilities = [
    tuple(Q(x, 4) for x in triple)
    for triple in product(range(5), repeat=3)
    if sum(triple) == 4
]
outputs = list(product([Q(0), Q(1, 2), Q(1)], repeat=3))
theta_plus, theta_minus = Q(3, 4), Q(1, 4)
gap = theta_plus - theta_minus
for plus in probabilities:
    for minus in probabilities:
        tv = sum((abs(p - q) for p, q in zip(plus, minus)), Q(0)) / 2
        overlap = sum((min(p, q) for p, q in zip(plus, minus)), Q(0))
        require("overlap_tv_identity", overlap == 1 - tv)
        for estimate in outputs:
            for power in (1, 2):
                risk_plus = sum(
                    (p * abs(z - theta_plus) ** power for p, z in zip(plus, estimate)), Q(0)
                )
                risk_minus = sum(
                    (p * abs(z - theta_minus) ** power for p, z in zip(minus, estimate)), Q(0)
                )
                bound = gap**power * overlap / (2**power)
                require("finite_two_point_loss_p" + str(power), max(risk_plus, risk_minus) >= bound)

# The chosen spectral depth has K^n <= B^(1/4). Check exact boundary instances
# B=K^(4n), where both sides of the noise algebra can be rationally evaluated.
for k in (2, 3, 5, 7):
    for n in range(1, 8):
        budget = Q(k ** (4 * n))
        sqrt_budget = Q(k ** (2 * n))
        amplitude = Q(k**n)
        require("truncation_sd_power", amplitude / sqrt_budget == Q(1, k**n))
        require("truncation_variance_power", amplitude**2 / budget == Q(1, k ** (2 * n)))

exponents = []
for c in [Q(1, 4), Q(1, 2), Q(1), Q(3, 2), Q(2)]:
    for p in (1, 2):
        exponent = 2 * c * p
        expected = (2 * c) if p == 1 else (4 * c)
        require("loss_exponent_bookkeeping", exponent == expected)
        exponents.append({"c": str(c), "loss_power": p, "log_risk_power": str(-exponent)})

# S.25: pi > 3 yields a strictly positive universal atom-mass margin.
require("fixed_moment_atom_margin", 1 - Q(2, 3) - Q(1, 4) == Q(1, 12))

# Direct spectral sampling: exact Bernoulli minimax constant-risk arithmetic.
# Perfect-square N keeps sqrt(N) rational; quantified proof is in the report.
for root_n in range(1, 10):
    total = root_n**2
    for theta in [Q(j, 20) for j in range(21)]:
        numerator = total * theta * (1 - theta) + Q(total, 4) * (1 - 2 * theta) ** 2
        risk = numerator / (total + root_n) ** 2
        require("bernoulli_constant_risk", risk == Q(1, 4 * (root_n + 1) ** 2))

# Negative controls: these tempting simplifications must fail.
signed = (Q(1), Q(-1))
correct = sum(map(abs, signed), Q(0)) ** 2
incorrect = sum(signed, Q(0)) ** 2
require("negative_control_signed_norm_rejected", correct == 4 and incorrect == 0 and correct != incorrect)
unequal = (Q(1), Q(2))
optimal = sum(map(abs, unequal), Q(0)) ** 2
uniform = sum((x*x / Q(1, 2) for x in unequal), Q(0))
require("negative_control_uniform_not_optimal", optimal == 9 and uniform == 10 and uniform > optimal)

report = ROOT / "paper.en.md"
script = Path(__file__).resolve()
result = {
    "status": "PASS_FINITE_EXACT_ARITHMETIC",
    "arithmetic": "Python standard-library fractions.Fraction",
    "monte_carlo_used": False,
    "assertions": sum(COUNTS.values()),
    "groups": COUNTS,
    "loss_exponent_examples": exponents,
    "coverage": [
        "Finite rational allocation and integer-rounding cases",
        "Weighted precision identities with perfect-square prices",
        "KL, Pinsker and two-point numerical constants",
        "Three-point probability-law two-point risk inequalities",
        "Logarithmic truncation power bookkeeping",
        "Fixed-moment atom positivity margin using pi > 3",
        "Classical Bernoulli constant-risk identity",
        "Two negative controls",
    ],
    "not_verified_by_this_script": [
        "The analytic Stieltjes or outer-function constructions",
        "Universal mathematical correctness or research value",
        "Any actual instrument's Gaussian noise assumptions",
        "Lean formal verification",
    ],
    "report_sha256": sha256(report.read_bytes()).hexdigest(),
    "script_sha256": sha256(script.read_bytes()).hexdigest(),
}
out = ROOT / "reproduction" / "stochastic_checks.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(json.dumps({"status": result["status"], "assertions": result["assertions"], "groups": len(COUNTS), "result": str(out)}, ensure_ascii=False))
