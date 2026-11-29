#!/usr/bin/env python3
"""Post-recovery independent reimplementation of finite exact certificates.

This is NEW source, not a byte recovery of any of the three lost programs.
All arithmetic is fractions.Fraction. Gaussian elimination solves the stationary
system without taking a claimed stationary vector as an input. Square
certificates handle geometric means; exact positive ratios encode logarithms.

From the case directory:
    python3 code/verify_exact.py --local-only --output results/exact_recovery.json

The historical 8 + 8 + 3 diagnostics belong to earlier audit records. They are
not run counts for this program. Finite examples do not prove the general graph
classification, the continuity theorem, or arbitrary perturbation statements.
"""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timezone
from fractions import Fraction as F
import hashlib
import json
from math import isqrt
from pathlib import Path
import platform
import sys


EXPECTED_MANUSCRIPT_SHA256 = (
    "f1fda4b3c6da1eb393f7afaf6a772bb683fe2476fb865555591e59cd839cf9a3"
)
ZERO = F(0)
ONE = F(1)


class VerificationError(RuntimeError):
    pass


@dataclass(frozen=True)
class Channel:
    label: str
    tail: int
    head: int
    ratio: F


class Audit:
    def __init__(self) -> None:
        self.checks: list[dict] = []
        self.counts: Counter = Counter()

    def check(self, condition: bool, label: str) -> None:
        self.checks.append({"check": label, "passed": bool(condition)})
        if not condition:
            raise VerificationError(label)

    def count(self, label: str, number: int = 1) -> None:
        self.counts[label] += number


def vector(*values) -> tuple[F, ...]:
    return tuple(F(x) for x in values)


def product(values) -> F:
    result = ONE
    for value in values:
        result *= value
    return result


def normalize(values) -> tuple[F, ...]:
    total = sum(values, ZERO)
    if not values or total <= 0 or any(x <= 0 for x in values):
        raise VerificationError("normalization requires nonempty positive weights")
    return tuple(x / total for x in values)


def generator(n: int, channels: tuple[Channel, ...], factors) -> list[list[F]]:
    """Aggregate every labeled physical channel into a row generator."""
    if len(channels) != len(factors) or n < 1:
        raise VerificationError("generator dimensions")
    q = [[ZERO for _ in range(n)] for _ in range(n)]
    for edge, factor in zip(channels, factors):
        if not 0 <= edge.tail < n or not 0 <= edge.head < n:
            raise VerificationError("channel endpoint outside vertex set")
        if edge.tail == edge.head or edge.ratio <= 0 or factor < 0:
            raise VerificationError("loop or invalid thermodynamics/kinetics")
        q[edge.tail][edge.head] += factor * edge.ratio
        q[edge.head][edge.tail] += factor
    for i in range(n):
        q[i][i] = -sum((q[i][j] for j in range(n) if j != i), ZERO)
    return q


def transpose_action(q, x) -> tuple[F, ...]:
    return tuple(
        sum((q[j][i] * x[j] for j in range(len(q))), ZERO)
        for i in range(len(q))
    )


def incidence_action(n: int, channels, currents) -> tuple[F, ...]:
    result = [ZERO for _ in range(n)]
    for edge, current in zip(channels, currents):
        result[edge.tail] -= current
        result[edge.head] += current
    return tuple(result)


def connected_positive_support(q) -> bool:
    seen, pending = {0}, [0]
    while pending:
        i = pending.pop()
        for j in range(len(q)):
            if j not in seen and q[i][j] > 0 and q[j][i] > 0:
                seen.add(j)
                pending.append(j)
    return len(seen) == len(q)


def stationary_by_gaussian_elimination(q):
    """Solve Q^T x=0, sum x=1 using exact Gauss-Jordan elimination.

    No claimed target vector enters this function. The last stationary row is
    replaced by the normalization equation. A nonzero determinant certifies
    uniqueness for this finite matrix; all original equations are checked later.
    """
    n = len(q)
    augmented = [
        [q[j][i] for j in range(n)] + [ZERO] for i in range(n - 1)
    ]
    augmented.append([ONE for _ in range(n)] + [ONE])
    determinant, swaps, pivots = ONE, 0, []
    for column in range(n):
        pivot_row = next(
            (row for row in range(column, n) if augmented[row][column] != 0),
            None,
        )
        if pivot_row is None:
            raise VerificationError("singular normalized stationary system")
        if pivot_row != column:
            augmented[column], augmented[pivot_row] = (
                augmented[pivot_row], augmented[column]
            )
            swaps += 1
        pivot = augmented[column][column]
        determinant *= pivot
        pivots.append(pivot)
        augmented[column] = [value / pivot for value in augmented[column]]
        for row in range(n):
            if row == column:
                continue
            coefficient = augmented[row][column]
            if coefficient:
                augmented[row] = [
                    a - coefficient * b
                    for a, b in zip(augmented[row], augmented[column])
                ]
    determinant *= (-1) ** swaps
    return tuple(row[-1] for row in augmented), {
        "method": "exact Gauss-Jordan; target vector is not an input",
        "replaced_stationary_row": n - 1,
        "pivots_before_row_normalization": pivots,
        "row_swaps": swaps,
        "normalized_system_determinant": determinant,
    }


def channel_forces(channels, weights) -> tuple[F, ...]:
    return tuple(
        edge.ratio * weights[edge.tail] - weights[edge.head]
        for edge in channels
    )


def affinity_ratios(channels, weights) -> tuple[F, ...]:
    """Return exp(A_e), avoiding floating-point logarithms."""
    return tuple(
        edge.ratio * weights[edge.tail] / weights[edge.head]
        for edge in channels
    )


def verify_realization(audit, label, n, channels, factors, raw_target=None,
                       expected_forces=None, expected_currents=None):
    """Build Q first, solve independently, then compare with manuscript data."""
    factors = tuple(F(c) for c in factors)
    audit.check(len(channels) == len(factors), label + ": dimensions")
    audit.check(len({e.label for e in channels}) == len(channels),
                label + ": distinct physical channel identities")
    audit.check(all(c > 0 for c in factors), label + ": every factor positive")
    q = generator(n, channels, factors)
    audit.check(all(sum(row, ZERO) == 0 for row in q), label + ": zero row sums")
    audit.check(all(q[i][j] >= 0 for i in range(n) for j in range(n) if i != j),
                label + ": nonnegative off-diagonals")
    audit.check(connected_positive_support(q), label + ": connected support")
    solved, elimination = stationary_by_gaussian_elimination(q)
    audit.count("stationary_systems_independently_solved")
    audit.check(all(x > 0 for x in solved) and sum(solved, ZERO) == 1,
                label + ": positive normalized solution")
    residual = transpose_action(q, solved)
    audit.check(all(x == 0 for x in residual), label + ": every original Q^T equation")
    if raw_target is not None:
        raw_target = tuple(F(x) for x in raw_target)
        audit.check(solved == normalize(raw_target), label + ": claimed target matched")
        audit.count("claimed_stationary_targets_independently_matched")
    weights = raw_target if raw_target is not None else solved
    forces = channel_forces(channels, weights)
    currents = tuple(c * force for c, force in zip(factors, forces))
    audit.check(incidence_action(n, channels, currents) == transpose_action(q, weights),
                label + ": independent incidence and matrix balances agree")
    audit.check(all(x == 0 for x in incidence_action(n, channels, currents)),
                label + ": current balance")
    if expected_forces is not None:
        audit.check(forces == tuple(expected_forces), label + ": displayed force table")
    if expected_currents is not None:
        audit.check(currents == tuple(expected_currents), label + ": displayed current table")
    rates = []
    for edge, factor in zip(channels, factors):
        forward, reverse = factor * edge.ratio, factor
        audit.check(forward > 0 and reverse > 0, label + ": positive directions " + edge.label)
        audit.check(forward / reverse == edge.ratio, label + ": fixed K " + edge.label)
        rates.append({
            "channel": edge.label, "tail": edge.tail, "head": edge.head,
            "K": edge.ratio, "factor": factor, "forward": forward,
            "reverse": reverse, "forward_over_reverse": forward / reverse,
        })
    audit.count("positive_rate_realizations_checked")
    return solved, {
        "vertices": list(range(n)), "generator": q, "channel_rates": rates,
        "stationary_solution": solved, "stationary_residual": residual,
        "elimination": elimination, "raw_weights_for_current_table": weights,
        "forces": forces, "currents": currents,
        "exp_affinities": affinity_ratios(channels, weights),
        "zero_current_channels_with_positive_rates": [
            edge.label for edge, current in zip(channels, currents) if current == 0
        ],
    }


def exact_positive_square_root(value: F) -> F:
    if value <= 0:
        raise VerificationError("positive square-root domain")
    numerator, denominator = isqrt(value.numerator), isqrt(value.denominator)
    if numerator * numerator != value.numerator or denominator * denominator != value.denominator:
        raise VerificationError("this rational is not a rational square")
    return F(numerator, denominator)


def rational_midpoint_certificate(audit, label, p, q, claimed):
    products = tuple(x * y for x, y in zip(p, q))
    roots = tuple(exact_positive_square_root(value) for value in products)
    midpoint = normalize(roots)
    audit.check(all(root * root == value for root, value in zip(roots, products)),
                label + ": exact positive coordinate square certificates")
    audit.check(midpoint == tuple(claimed), label + ": normalized geometric midpoint")
    common = tuple(r * r / value for r, value in zip(midpoint, products))
    audit.check(len(set(common)) == 1 and common[0] > 0,
                label + ": common positive normalization square")
    audit.count("rational_midpoint_square_certificates")
    return midpoint, {
        "endpoint_coordinate_products": products,
        "positive_rational_square_roots": roots,
        "root_sum": sum(roots, ZERO), "normalized_midpoint": midpoint,
        "midpoint_squared_over_endpoint_product": common,
    }


def cut_certificate(audit, label, channels, weights, source, strict):
    """Compute the coefficients of -sum_{i in S}(Q^T x)_i.

    They are outward forces, one per crossing channel. Their nonnegative signs,
    with at least one strict sign, exclude every positive factor assignment.
    """
    source = set(source)
    audit.check(bool(source) and len(source) < len(weights), label + ": proper nonempty cut")
    rows = []
    for edge, force in zip(channels, channel_forces(channels, weights)):
        if (edge.tail in source) == (edge.head in source):
            continue
        outward = force if edge.tail in source else -force
        rows.append({"channel": edge.label, "outward_force_coefficient": outward})
    coefficients = [row["outward_force_coefficient"] for row in rows]
    audit.check(bool(rows), label + ": nonempty boundary")
    audit.check(
        all(value > 0 for value in coefficients) if strict
        else all(value >= 0 for value in coefficients) and any(value > 0 for value in coefficients),
        label + ": strict source" if strict else label + ": weak source",
    )
    audit.count("strict_cut_certificates" if strict else "weak_cut_certificates")
    return {
        "source_vertices": sorted(source), "strict": strict,
        "boundary": rows,
        "balance_identity": "sum_{i in S}(Q^T x)_i = -sum_e c_e * outward_force_e",
        "excludes_every_strictly_positive_factor_assignment": True,
    }


def rate_interval_certificate(audit, label, channels, factor_lists, scale,
                              expected_minimum, expected_maximum, expected_scaled_minimum):
    directed = tuple(
        rate for factors in factor_lists for edge, factor in zip(channels, factors)
        for rate in (factor * edge.ratio, factor)
    )
    lo, hi = min(directed), max(directed)
    audit.check(lo == expected_minimum and hi == expected_maximum, label + ": exact extrema")
    audit.check(lo * scale == expected_scaled_minimum and hi * scale == 1,
                label + ": exact common scaled interval")
    for factors in factor_lists:
        q = generator(max(max(e.tail, e.head) for e in channels) + 1, channels, factors)
        scaled = generator(len(q), channels, tuple(scale * c for c in factors))
        audit.check(scaled == [[scale * entry for entry in row] for row in q],
                    label + ": time scaling is exactly a scalar generator multiple")
    audit.count("endpoint_rate_interval_certificates")
    return {
        "present_directed_rates_count": len(directed), "minimum": lo, "maximum": hi,
        "common_scale": scale, "scaled_minimum": lo * scale, "scaled_maximum": hi * scale,
        "applies_to": "the two displayed endpoint channel generators only",
    }


def hilbert_certificate(audit, label, channels, midpoint, uniform, peak):
    quotients = tuple(x / r for x, r in zip(uniform, midpoint))
    exp_distance = max(quotients) / min(quotients)
    audit.check(exp_distance == F(3, 2), label + ": exp(d_H(uniform,r))=3/2")
    incident = [edge for edge in channels if peak in (edge.tail, edge.head)]
    audit.check(bool(incident) and all(edge.ratio == 1 for edge in incident),
                label + ": all physical peak channels have K=1")
    neighbor_ratios = tuple(
        midpoint[peak] / midpoint[edge.head if edge.tail == peak else edge.tail]
        for edge in incident
    )
    audit.check(all(value == F(3, 2) for value in neighbor_ratios),
                label + ": each source margin exponent is exactly 3/2")
    audit.count("exact_hilbert_attainment_certificates")
    return {
        "uniform_over_midpoint": quotients, "minimum_quotient": min(quotients),
        "maximum_quotient": max(quotients), "exp_distance": exp_distance,
        "exact_distance": "log(3/2)", "source_neighbor_ratio_margins": neighbor_ratios,
        "scope": "Exact attainment and lower-bound input certificates. The universal Hilbert-ball exclusion argument is the manuscript proof, not numerical optimization over the attainable set.",
    }


def main_witnesses(audit):
    diamond = (
        Channel("01", 0, 1, F(1)), Channel("02", 0, 2, F(8)),
        Channel("03", 0, 3, F(1, 2)), Channel("12", 1, 2, F(1)),
        Channel("23", 2, 3, F(4)),
    )
    cp, cq, cu = vector("1/2", "1/2", "2/5", 1, "1/13"), vector("1/2", "1/62", 1, "1/4", 1), vector(1, "1/7", 2, 1, "1/3")
    raw_p, raw_q = vector(1, 3, 4, 3), vector(4, 3, 1, 3)
    p, rp = verify_realization(audit, "diamond.p", 4, diamond, cp, raw_p,
                              vector(-2, 4, "-5/2", -1, 13), vector(-1, 2, -1, -1, 1))
    q, rq = verify_realization(audit, "diamond.q", 4, diamond, cq, raw_q,
                              vector(1, 31, -1, 2, 1), vector("1/2", "1/2", -1, "1/2", 1))
    u, ru = verify_realization(audit, "diamond.uniform", 4, diamond, cu, vector(1, 1, 1, 1),
                              expected_currents=vector(0, 1, -1, 0, 1))
    r, midpoint = rational_midpoint_certificate(audit, "diamond.midpoint", p, q, normalize(vector(2, 3, 2, 3)))
    cut = cut_certificate(audit, "diamond.cut", diamond, r, {1}, True)
    audit.check([row["outward_force_coefficient"] for row in cut["boundary"]] == [F(1, 10), F(1, 10)],
                "diamond: vertex-1 balance is -(c01+c12)/10")
    exponents = tuple(max(t, 1 / t) for x in (p, q) for t in affinity_ratios(diamond, x))
    audit.check(min(exponents) == F(4, 3), "diamond: exp(min absolute endpoint affinity)=4/3")
    audit.check(F(3, 2) ** 2 > F(4, 3), "diamond: mu > delta/2 by exact exponent comparison")
    d_result = {
        "manuscript_sections": ["2.6-2.10", "5.1", "5.3", "5.4"],
        "p": rp, "q": rq, "uniform": ru, "midpoint": midpoint, "strict_source_cut": cut,
        "endpoint_rates": rate_interval_certificate(audit, "diamond.rate_interval", diamond, (cp, cq),
                                                   F(1, 4), F(1, 62), F(4), F(1, 248)),
        "hilbert": hilbert_certificate(audit, "diamond.hilbert", diamond, r, u, 1),
        "robustness_constants": {
            "exp_absolute_endpoint_affinities": exponents,
            "exp_delta": min(exponents), "delta": "log(4/3)",
            "exp_mu": F(3, 2), "mu": "log(3/2)",
            "epsilon0": "log(4/3)/6",
            "strict_margin_check": "(3/2)^2 > 4/3",
            "scope": "Exact constants only; the universal perturbation-neighborhood proof remains in section 5.3.",
        },
    }
    parallel = (
        Channel("AB_high", 0, 1, F(8)), Channel("AB_low", 0, 1, F(1, 8)),
        Channel("Av", 0, 2, F(1)), Channel("vB", 2, 1, F(1)),
    )
    pcp, pcq, pcu = vector("1/2", "8/31", "1/2", 1), vector("4/31", 16, 4, 2), vector(1, 8, 1, 1)
    pp, prp = verify_realization(audit, "parallel.p", 3, parallel, pcp, vector(1, 4, 3),
                                expected_currents=vector(2, -1, -1, -1))
    pq, prq = verify_realization(audit, "parallel.q", 3, parallel, pcq, vector(1, "1/4", "3/4"),
                                expected_currents=vector(1, -2, 1, 1))
    pu, pru = verify_realization(audit, "parallel.uniform", 3, parallel, pcu, vector(1, 1, 1),
                                expected_currents=vector(7, -7, 0, 0))
    pr, pmidpoint = rational_midpoint_certificate(audit, "parallel.midpoint", pp, pq, normalize(vector(2, 2, 3)))
    pcut = cut_certificate(audit, "parallel.cut", parallel, pr, {2}, True)
    audit.check([row["outward_force_coefficient"] for row in pcut["boundary"]] == [F(1, 7), F(1, 7)],
                "parallel: vertex-v balance is -(cAv+cvB)/7")
    p_result = {
        "manuscript_sections": ["7.3"],
        "p": prp, "q": prq, "uniform": pru, "midpoint": pmidpoint, "strict_source_cut": pcut,
        "endpoint_rates": rate_interval_certificate(audit, "parallel.rate_interval", parallel, (pcp, pcq),
                                                   F(1, 16), F(1, 31), F(16), F(1, 496)),
        "hilbert": hilbert_certificate(audit, "parallel.hilbert", parallel, pr, pu, 2),
    }
    audit.count("manuscript_counterexample_families", 2)
    return {"diamond": d_result, "parallel_three_state": p_result}, (diamond, cp, cq, raw_p, raw_q)


def cactus_examples(audit):
    endpoints = ((0, 1), (1, 2), (2, 0), (2, 3))
    specifications = (
        ("positive", vector(2, 2, 2, 3), vector(1, 1, 1, 2), vector(1, 1, 1, 3), F(8), 1),
        ("zero", vector(2, "3/2", "1/3", 2), vector(1, 3, 2, 5), vector(1, 2, 3, 6), F(1), 0),
        ("negative", vector("1/2", "1/2", "1/2", 3), vector(2, 2, 2, 2), vector(1, 1, 1, 3), F(1, 8), -1),
    )
    result = {}
    for name, ratios, factors, weights, expected_product, current_sign in specifications:
        channels = tuple(Channel("c" + str(i), tail, head, ratio)
                         for i, ((tail, head), ratio) in enumerate(zip(endpoints, ratios)))
        solved, record = verify_realization(audit, "cactus." + name, 4, channels, factors, weights)
        exponentials = affinity_ratios(channels, solved)
        audit.check(product(ratios[:3]) == expected_product, "cactus." + name + ": cycle affinity exponent")
        audit.check(exponentials[3] == 1, "cactus." + name + ": bridge affinity zero")
        audit.check(all((t > 1) - (t < 1) == current_sign for t in exponentials[:3]),
                    "cactus." + name + ": all coherent cycle signs")
        audit.check(len(set(record["currents"][:3])) == 1, "cactus." + name + ": common cycle current")
        result[name] = {**record, "exp_total_cycle_affinity": expected_product}
        audit.count("cactus_sign_representatives")
    boundary_channels = tuple(Channel("c" + str(i), tail, head, ratio)
                              for i, ((tail, head), ratio) in enumerate(zip(endpoints, vector(2, 2, 2, 3))))
    boundary_weights = vector(1, 2, 2, 6)
    boundary_affinities = affinity_ratios(boundary_channels, boundary_weights)
    audit.check(boundary_affinities == vector(1, 2, 4, 1), "cactus.boundary: one zero cycle affinity, positive total")
    result["strict_face_exclusion"] = {
        "weights": boundary_weights, "exp_affinities": boundary_affinities,
        "cut": cut_certificate(audit, "cactus.boundary", boundary_channels, boundary_weights, {1}, False),
    }
    audit.count("cactus_boundary_exclusion_examples")
    return result


def bridge_bundle_examples(audit):
    ratios, target, eta = vector(1, 2, 4), F(5, 2), F(1, 10)
    a, b, m = min(ratios), max(ratios), len(ratios)
    remainder = 1 - m * eta
    intermediate = (target - eta * sum(ratios, ZERO)) / remainder
    audit.check(remainder > 0 and a < intermediate < b, "bridge: exact eta construction is interior")
    factors = [eta for _ in ratios]
    factors[ratios.index(a)] += remainder * (b - intermediate) / (b - a)
    factors[ratios.index(b)] += remainder * (intermediate - a) / (b - a)
    audit.check(all(c > 0 for c in factors) and sum(factors, ZERO) == 1, "bridge: all positive weights sum to one")
    mean = sum((c * k for c, k in zip(factors, ratios)), ZERO) / sum(factors, ZERO)
    audit.check(mean == target and a < mean < b, "bridge: exact strict weighted mean")
    channels = tuple(Channel("bundle" + str(i), 0, 1, k) for i, k in enumerate(ratios))
    solved, realization = verify_realization(audit, "bridge.interior", 2, channels, factors, vector(1, target))
    audit.check(solved[1] / solved[0] == mean, "bridge: solved stationary quotient equals weighted mean")
    lower = cut_certificate(audit, "bridge.lower_boundary", channels, vector(1, a), {0}, False)
    upper = cut_certificate(audit, "bridge.upper_boundary", channels, vector(1, b), {1}, False)
    constant_channels = tuple(Channel("equal" + str(i), 0, 1, F(3)) for i in range(3))
    constant_solved, constant = verify_realization(
        audit, "bridge.constant", 2, constant_channels, vector(1, 2, 5), vector(1, 3),
        expected_currents=vector(0, 0, 0),
    )
    audit.check(constant_solved[1] / constant_solved[0] == 3, "bridge: constant bundle has the stated singleton quotient")
    audit.count("bridge_bundle_finite_examples", 2)
    audit.count("bridge_boundary_exclusion_examples", 2)
    return {
        "scope": "Two finite rational examples and two exact endpoint-exclusion cuts, not an enumeration of all bundles.",
        "nonconstant": {
            "ratios": ratios, "target_quotient": target, "eta": eta,
            "adjusted_target": intermediate, "positive_weights": factors, "weighted_mean": mean,
            "realization": realization, "lower_boundary_cut": lower, "upper_boundary_cut": upper,
        },
        "constant": constant,
    }


def squared_midpoint_cut(channels, p, q, source):
    """For positive endpoints, compare outward midpoint affinities by squaring."""
    weights_squared = tuple(x * y for x, y in zip(p, q))
    source, rows = set(source), []
    for edge in channels:
        if (edge.tail in source) == (edge.head in source):
            continue
        ratio_squared = edge.ratio ** 2 * weights_squared[edge.tail] / weights_squared[edge.head]
        outward_squared = ratio_squared if edge.tail in source else 1 / ratio_squared
        rows.append({
            "channel": edge.label, "squared_outward_flux_ratio": outward_squared,
            "strictly_outward": outward_squared > 1,
        })
    return {
        "source_vertices": sorted(source),
        "raw_midpoint_squared_weights": weights_squared,
        "normalized_midpoint_definition": "r_i=sqrt(p_i*q_i)/sum_j sqrt(p_j*q_j)",
        "boundary": rows,
        "all_strictly_outward": bool(rows) and all(row["strictly_outward"] for row in rows),
    }


def restored_theta_example(audit, seed):
    diamond, cp, cq, raw_p, raw_q = seed
    # The rational diamond is itself a theta. Attach a leaf at its peak 1.
    # No irrational path ratios are approximated: this seed uses section 5.1.
    n, source = 5, {1, 4}
    support = diamond + (Channel("14_forest", 1, 4, F(1)),)
    support_cp, support_cq = cp + (ONE,), cq + (ONE,)
    lifted_p, lifted_q = raw_p + (raw_p[1],), raw_q + (raw_q[1],)
    base_p, base_rp = verify_realization(audit, "theta.base.p", n, support, support_cp, lifted_p)
    base_q, base_rq = verify_realization(audit, "theta.base.q", n, support, support_cq, lifted_q)
    raw_midpoint = vector(2, 3, 2, 3, 3)
    base_mid, base_mid_record = rational_midpoint_certificate(
        audit, "theta.base.midpoint", base_p, base_q, normalize(raw_midpoint)
    )
    base_cut = cut_certificate(audit, "theta.base.cut", support, base_mid, source, True)
    audit.check(len(base_cut["boundary"]) == 2, "theta.base: exactly two selected cut channels")
    selected_pairs = {frozenset((edge.tail, edge.head)) for edge in support}
    missing = []
    for i in range(n):
        for j in range(i + 1, n):
            if frozenset((i, j)) in selected_pairs:
                continue
            if i in source and j not in source:
                ratio = 2 * raw_midpoint[j] / raw_midpoint[i]
            elif j in source and i not in source:
                ratio = raw_midpoint[j] / (2 * raw_midpoint[i])
            else:
                ratio = ONE
            missing.append(Channel(f"{i}{j}_restored", i, j, ratio))
    full = support + tuple(missing)
    audit.check(len(full) == n * (n - 1) // 2 and len(missing) == 4,
                "theta: all ten edges of the complete five-vertex graph retained")
    for edge in missing:
        value = edge.ratio * raw_midpoint[edge.tail] / raw_midpoint[edge.head]
        outward = value if edge.tail in source else 1 / value
        audit.check(outward == 2, "theta: prescribed missing-edge outward ratio " + edge.label)
    attempts, accepted = [], None
    for epsilon in (F(1, 100), F(1, 1000), F(1, 10000)):
        audit.count("theta_positive_epsilon_trials_attempted")
        p, rp = verify_realization(audit, "theta.positive.p." + str(epsilon), n, full,
                                  support_cp + (epsilon,) * len(missing))
        q, rq = verify_realization(audit, "theta.positive.q." + str(epsilon), n, full,
                                  support_cq + (epsilon,) * len(missing))
        cut = squared_midpoint_cut(full, p, q, source)
        attempts.append({
            "epsilon": epsilon, "all_strictly_outward": cut["all_strictly_outward"],
            "minimum_squared_outward_ratio": min(row["squared_outward_flux_ratio"] for row in cut["boundary"]),
        })
        if cut["all_strictly_outward"]:
            accepted = {"epsilon": epsilon, "p": rp, "q": rq, "midpoint_cut_square_certificate": cut}
            break
    audit.check(accepted is not None, "theta: a strictly positive rational epsilon retains the cut")
    audit.check(len(accepted["midpoint_cut_square_certificate"]["boundary"]) == 6,
                "theta: all six full-graph crossing channels included")
    audit.count("full_positive_restored_theta_witnesses")
    audit.count("general_midpoint_cut_square_certificates")
    return {
        "scope": "One exact finite simple-graph restoration example. The seed is the rational diamond theta with one peak-root leaf; no general subdivision or continuity theorem is inferred from this test.",
        "vertices": ["0", "1 (peak)", "2", "3", "4 (peak-root leaf)"],
        "base_support_p": base_rp, "base_support_q": base_rq,
        "base_midpoint": base_mid_record, "base_cut": base_cut,
        "missing_channel_ratios": [
            {"channel": edge.label, "tail": edge.tail, "head": edge.head, "K": edge.ratio}
            for edge in missing
        ],
        "fixed_ratio_rule": "Section 4.4: 2*r_j/r_i for S-to-complement, r_j/(2*r_i) for the reverse, 1 otherwise.",
        "epsilon_trials": attempts, "accepted_full_positive_witness": accepted,
    }


def serializable(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [serializable(item) for item in value]
    return value


def main() -> int:
    case_dir = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local-only", action="store_true", help="Required: this program performs local verification only.")
    parser.add_argument("--manuscript", type=Path, default=case_dir.parent / "paper.md")
    parser.add_argument("--output", type=Path, default=case_dir / "results/exact_recovery.json")
    args = parser.parse_args()
    if not args.local_only:
        parser.error("pass --local-only; no remote operation is implemented")
    audit = Audit()
    source_path = Path(__file__).resolve()
    source_sha = hashlib.sha256(source_path.read_bytes()).hexdigest()
    manuscript_sha = hashlib.sha256(args.manuscript.read_bytes()).hexdigest()
    result = {
        "kind": "post_recovery_exact_finite_reproduction",
        "schema_version": 1,
        "status": "RUNNING",
        "provenance": {
            "implementation": "Independent finite certificate calculation",
            "not_a_recovery_of_original_three_script_bytes": True,
            "source_path": "code/verify_exact.py", "source_sha256": source_sha,
            "manuscript_path": "../paper.md",
            "manuscript_sha256": manuscript_sha,
            "expected_manuscript_sha256": EXPECTED_MANUSCRIPT_SHA256,
            "reproduce_from_case_directory": "python3 code/verify_exact.py --local-only --output results/exact_recovery.json",
            "python_version": platform.python_version(),
            "standard_library_only": True, "arithmetic": "fractions.Fraction; no floating-point calculations",
            "historical_diagnostics": {
                "reported_group_counts": [8, 8, 3],
                "rerun_or_recovered_by_this_program": False,
                "included_in_current_counts": False,
                "note": "Counts from earlier programs are outside the current results.",
            },
        },
        "scope": {
            "finite_certificates_only": True,
            "general_theorems_remain_supported_by_manuscript_proofs": True,
            "lean_implemented_or_verified": False,
            "new_mathematical_result_claimed": False,
        },
    }
    try:
        audit.check(manuscript_sha == EXPECTED_MANUSCRIPT_SHA256, "frozen manuscript SHA-256 binding")
        examples, seed = main_witnesses(audit)
        result["manuscript_witnesses"] = examples
        result["cactus_representatives"] = cactus_examples(audit)
        result["bridge_bundles"] = bridge_bundle_examples(audit)
        result["theta_full_positive_restoration"] = restored_theta_example(audit, seed)
        audit.check(hashlib.sha256(source_path.read_bytes()).hexdigest() == source_sha,
                    "source bytes unchanged during execution")
        result["status"] = "PASS"
    except Exception as error:
        result["status"] = "FAIL"
        result["failure"] = {"type": type(error).__name__, "message": str(error)}
    result["current_run_counts"] = dict(sorted(audit.counts.items()))
    result["counting_note"] = "Counts are this execution's named operations; categories can overlap and are not the historical 8+8+3."
    result["checks"] = audit.checks
    result["checks_total"] = len(audit.checks)
    result["checks_passed"] = sum(row["passed"] for row in audit.checks)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    output = json.dumps(serializable(result), ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    args.output.write_text(output, encoding="utf-8")
    print(json.dumps({
        "status": result["status"], "source_sha256": source_sha,
        "manuscript_sha256": manuscript_sha, "checks_total": result["checks_total"],
        "checks_passed": result["checks_passed"], "current_run_counts": result["current_run_counts"],
        "result_path": str(args.output.resolve()),
        "result_sha256": hashlib.sha256(output.encode("utf-8")).hexdigest(),
    }, ensure_ascii=False, sort_keys=True))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())

