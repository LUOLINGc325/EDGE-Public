#!/usr/bin/env python3
"""Exact certificates for finite rational canonical post-hoc test families.

Only Python's standard library is used.  Acceptance checks the finite J/O/G
normal form in the accompanying analytic manuscript; it is not a Lean proof.
Every reported rejection by domination includes a separately recomputed exact
power certificate for an explicit safe competitor.
"""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
import json
from pathlib import Path
from typing import Any


ZERO = Fraction(0)
ONE = Fraction(1)
EXAMPLES = Path(__file__).with_name("finite_examples.json")


class InputError(ValueError):
    """The supplied finite model does not satisfy the declared input domain."""


def rational(value: Any, label: str) -> Fraction:
    if isinstance(value, bool) or isinstance(value, float):
        raise InputError(f"{label}: use an integer or a rational string, not a floating-point number or boolean")
    if not isinstance(value, (int, str, Fraction)):
        raise InputError(f"{label}: expected an integer or rational string such as '1/4'")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise InputError(f"{label}: invalid rational value {value!r}") from exc


def rational_list(payload: dict[str, Any], key: str) -> tuple[Fraction, ...]:
    values = payload[key]
    if not isinstance(values, list) or not values:
        raise InputError(f"{key}: expected a nonempty JSON array")
    return tuple(rational(value, f"{key}[{i}]") for i, value in enumerate(values))


def total(values) -> Fraction:
    return sum(values, ZERO)


def strings(values) -> list[str]:
    return [str(value) for value in values]


@dataclass(frozen=True)
class FiniteModel:
    p: tuple[Fraction, ...]
    q: tuple[Fraction, ...]
    e: tuple[Fraction, ...]
    losses: tuple[Fraction, ...]

    @classmethod
    def parse(cls, payload: Any) -> "FiniteModel":
        if not isinstance(payload, dict) or set(payload) != {"p", "q", "E", "L"}:
            raise InputError("input must be a JSON object with exactly the keys p, q, E, L")
        p, q, e, raw_losses = (rational_list(payload, name) for name in ("p", "q", "E", "L"))
        if len(p) != len(q) or len(p) != len(e):
            raise InputError("p, q and E must have the same length")
        if any(value <= ZERO for value in p) or any(value <= ZERO for value in q):
            raise InputError("all p_i and q_i must be strictly positive")
        if total(p) != ONE or total(q) != ONE:
            raise InputError("p and q must each sum to exactly one")
        if any(value <= ZERO for value in raw_losses):
            raise InputError("all losses in L must be strictly positive")
        losses = tuple(sorted(set(raw_losses)))
        maximum = losses[-1]
        if any(value < ZERO or value > maximum for value in e):
            raise InputError("canonical envelope input requires 0 <= E_i <= M=max(L); no silent truncation is performed")
        return cls(p, q, e, losses)

    @property
    def r(self) -> tuple[Fraction, ...]:
        return tuple(q / p for p, q in zip(self.p, self.q))

    @property
    def maximum(self) -> Fraction:
        return self.losses[-1]

    def budget(self, envelope) -> Fraction:
        return total(p * value for p, value in zip(self.p, envelope))

    def power(self, envelope, loss: Fraction) -> Fraction:
        return total(q * min(value / loss, ONE) for q, value in zip(self.q, envelope))

    def as_json(self) -> dict[str, list[str]]:
        return {"p": strings(self.p), "q": strings(self.q),
                "E": strings(self.e), "L": strings(self.losses)}


def analyze(model: FiniteModel):
    groups: dict[Fraction, list[int]] = {}
    for i, r in enumerate(model.r):
        groups.setdefault(r, []).append(i)
    ordered_r = sorted(groups)
    masses = {r: total(model.p[i] for i in groups[r]) for r in ordered_r}
    means = {r: total(model.p[i] * model.e[i] for i in groups[r]) / masses[r]
             for r in ordered_r}
    f = tuple(means[r] for r in model.r)
    j_failures = []
    for r in ordered_r:
        for loss in model.losses:
            old_conditional_cap = total(model.p[i] * min(model.e[i], loss)
                                        for i in groups[r]) / masses[r]
            gap = min(means[r], loss) - old_conditional_cap
            if gap < ZERO:
                raise RuntimeError("internal error: conditional cap Jensen inequality failed")
            if gap > ZERO:
                j_failures.append({"likelihood_ratio": str(r), "loss": str(loss),
                                   "conditional_Jensen_gap": str(gap)})
    inversion = next(((a, b) for a, b in zip(ordered_r, ordered_r[1:])
                      if means[a] > means[b]), None)
    gap_rows = []
    gap_witness = None
    endpoints = (ZERO, *model.losses)
    for a, b in zip(endpoints, endpoints[1:]):
        inside = [r for r in ordered_r if a < means[r] < b]
        gap_rows.append({"left": str(a), "right": str(b),
                         "interior_likelihood_ratios": strings(inside),
                         "at_most_one": len(inside) <= 1})
        if len(inside) > 1 and gap_witness is None:
            gap_witness = (a, b, inside[0], inside[-1])
    normal_form = {
        "budget_sharp": model.budget(model.e) == ONE,
        "J": not j_failures,
        "O": inversion is None,
        "G": gap_witness is None,
        "conditional_mean_E_given_R": strings(f),
        "likelihood_groups": [
            {"likelihood_ratio": str(r), "indices": groups[r],
             "P_mass": str(masses[r]), "Q_mass": str(r * masses[r]),
             "conditional_mean": str(means[r]),
             "minimum_E": str(min(model.e[i] for i in groups[r])),
             "maximum_E": str(max(model.e[i] for i in groups[r]))}
            for r in ordered_r],
        "J_failures": j_failures,
        "O_witness": None if inversion is None else {
            "lower_R": str(inversion[0]), "higher_R": str(inversion[1]),
            "lower_R_mean": str(means[inversion[0]]),
            "higher_R_mean": str(means[inversion[1]])},
        "gap_checks": gap_rows,
    }
    return normal_form, groups, masses, means, f, inversion, gap_witness


def dominance_certificate(model: FiniteModel, competitor, route: str,
                          construction: dict[str, Any]) -> dict[str, Any]:
    """Recompute every inequality from the original input and proposed F."""
    competitor = tuple(competitor)
    if len(competitor) != len(model.e):
        raise RuntimeError("internal error: competitor has a different number of states")
    canonical = all(ZERO <= value <= model.maximum for value in competitor)
    risk = model.budget(competitor)
    comparisons = []
    for loss in model.losses:
        old = model.power(model.e, loss)
        new = model.power(competitor, loss)
        comparisons.append({"loss": str(loss), "original_power": str(old),
                            "competitor_power": str(new), "gain": str(new - old),
                            "strict": new > old})
    all_weak = all(Fraction(row["gain"]) >= ZERO for row in comparisons)
    some_strict = any(row["strict"] for row in comparisons)
    if not (canonical and risk <= ONE and all_weak and some_strict):
        raise RuntimeError("internal error: proposed competitor failed exact dominance verification")
    return {
        "route": route,
        "F": strings(competitor),
        "risk": str(risk),
        "P_budget_change": str(risk - model.budget(model.e)),
        "construction": construction,
        "power_comparison": comparisons,
        "strict_losses": [row["loss"] for row in comparisons if row["strict"]],
        "verified": {"canonical": canonical, "safe": risk <= ONE,
                     "all_loss_powers_weakly_larger": all_weak,
                     "some_fixed_loss_strictly_larger": some_strict},
    }


def certify(payload: Any) -> dict[str, Any]:
    result: dict[str, Any] = {
        "schema_version": 1,
        "arithmetic": "exact fractions.Fraction",
        "scope": "finite rational positive-probability model and finite positive loss menu",
    }
    try:
        model = FiniteModel.parse(payload)
    except InputError as exc:
        result.update(decision="invalid_input", accepted=False, error=str(exc))
        return result
    risk = model.budget(model.e)
    normal, groups, masses, means, f, inversion, gap_witness = analyze(model)
    result.update(input=model.as_json(), states=len(model.p), losses=len(model.losses),
                  likelihood_ratios=strings(model.r), maximum_loss=str(model.maximum),
                  risk=str(risk), safe=risk <= ONE, normal_form=normal)
    if risk > ONE:
        result.update(decision="unsafe", accepted=False, reason="risk_exceeds_one")
        return result

    if model.maximum <= ONE:
        if all(value == model.maximum for value in model.e):
            result.update(decision="accepted", accepted=True, reason="all_reject_trivial_menu",
                          interpretation="Every scenario has power one; budget sharpness at one is unnecessary when max(L)<1.")
            return result
        competitor = [model.maximum] * len(model.e)
        route = "trivial_menu_all_reject"
        construction = {"maximum_loss": str(model.maximum)}
    elif risk < ONE:
        theta = (ONE - risk) / (model.maximum - risk)
        competitor = [(ONE - theta) * value + theta * model.maximum for value in model.e]
        route = "budget_slack"
        construction = {"theta": str(theta), "formula": "F=(1-theta)E+theta*max(L)"}
    elif not normal["J"]:
        competitor = f
        route = "J_conditional_mean"
        construction = {"formula": "F=E_P[E|R]", "failed_equalities": normal["J_failures"]}
    elif inversion is not None:
        lower_r, higher_r = inversion
        difference = means[lower_r] - means[higher_r]
        epsilon = difference / (2 * (ONE / masses[lower_r] + ONE / masses[higher_r]))
        down = epsilon / masses[lower_r]
        up = epsilon / masses[higher_r]
        competitor = list(f)
        for i in groups[lower_r]:
            competitor[i] -= down
        for i in groups[higher_r]:
            competitor[i] += up
        route = "O_inverse_order_transfer"
        construction = {"base": "conditional mean profile; equal powers to original E because J passed",
                        "donor_indices": groups[lower_r], "receiver_indices": groups[higher_r],
                        "donor_R": str(lower_r), "receiver_R": str(higher_r),
                        "P_budget_transferred": str(epsilon),
                        "donor_decrement": str(down), "receiver_increment": str(up)}
    elif gap_witness is not None:
        a, b, lower_r, higher_r = gap_witness
        epsilon = min(masses[lower_r] * (means[lower_r] - a),
                      masses[higher_r] * (b - means[higher_r])) / 2
        down = epsilon / masses[lower_r]
        up = epsilon / masses[higher_r]
        competitor = list(f)
        for i in groups[lower_r]:
            competitor[i] -= down
        for i in groups[higher_r]:
            competitor[i] += up
        route = "G_loss_gap_transfer"
        construction = {"base": "conditional mean profile; equal powers to original E because J passed",
                        "gap": [str(a), str(b)],
                        "donor_indices": groups[lower_r], "receiver_indices": groups[higher_r],
                        "donor_R": str(lower_r), "receiver_R": str(higher_r),
                        "P_budget_transferred": str(epsilon),
                        "donor_decrement": str(down), "receiver_increment": str(up)}
    else:
        result.update(decision="accepted", accepted=True, reason="finite_JOG_normal_form",
                      interpretation="The exact finite-model conditions of the accompanying analytic classification hold; this is not a Lean/kernel certificate.")
        return result

    certificate = dominance_certificate(model, competitor, route, construction)
    result.update(decision="strictly_dominated", accepted=False, reason=route,
                  strict_dominator=certificate)
    return result


def example_bundle() -> dict[str, Any]:
    source = json.loads(EXAMPLES.read_text(encoding="utf-8"))
    cases = []
    for row in source["examples"]:
        cases.append({"name": row["name"], "description": row["description"],
                      "result": certify(row["input"])})
    return {"schema_version": 1, "arithmetic": "exact fractions.Fraction",
            "counts": dict(sorted(Counter(row["result"]["decision"] for row in cases).items())),
            "examples": cases,
            "qualification": "Exact finite rational reproduction of the stated models; not an end-to-end formal proof of the general theorem."}


def self_test() -> dict[str, Any]:
    source = json.loads(EXAMPLES.read_text(encoding="utf-8"))
    checked = []
    for row in source["examples"]:
        result = certify(row["input"])
        expected = row["expected"]
        for key in ("decision", "reason"):
            if result.get(key) != expected[key]:
                raise AssertionError(f"{row['name']}: expected {key}={expected[key]!r}, got {result.get(key)!r}")
        if "risk" in expected and result["risk"] != expected["risk"]:
            raise AssertionError(f"{row['name']}: risk mismatch")
        if "F" in expected and result["strict_dominator"]["F"] != expected["F"]:
            raise AssertionError(f"{row['name']}: explicit competitor mismatch")
        if "gains" in expected:
            gains = [item["gain"] for item in result["strict_dominator"]["power_comparison"]]
            if gains != expected["gains"]:
                raise AssertionError(f"{row['name']}: independently specified power gains mismatch")
        checked.append(row["name"])

    valid = {"p": ["1/2", "1/2"], "q": ["1/4", "3/4"], "E": [0, 2], "L": [4]}
    invalid = [
        ("zero_null_mass", {**valid, "p": [0, 1]}),
        ("zero_alternative_mass", {**valid, "q": [0, 1]}),
        ("not_normalized", {**valid, "p": ["1/3", "1/3"]}),
        ("floating_point_input", {**valid, "q": [0.25, 0.75]}),
        ("negative_envelope", {**valid, "E": [-1, 3]}),
        ("envelope_above_maximum", {**valid, "E": [0, 5]}),
        ("nonpositive_loss", {**valid, "L": [0, 4]}),
        ("length_mismatch", {**valid, "E": [0]}),
        ("empty_menu", {**valid, "L": []}),
    ]
    for name, payload in invalid:
        if certify(payload)["decision"] != "invalid_input":
            raise AssertionError(f"{name}: malformed input was accepted")
        checked.append(name)
    duplicate_menu = certify({**valid, "L": [4, 4]})
    if duplicate_menu["decision"] != "accepted" or duplicate_menu["input"]["L"] != ["4"]:
        raise AssertionError("duplicate loss normalization changed the result")
    checked.append("duplicate_loss_normalization")
    return {"status": "passed", "checks": len(checked),
            "example_cases": len(source["examples"]), "malformed_input_cases": len(invalid),
            "duplicate_menu_checks": 1, "names": checked,
            "qualification": "Exact arithmetic regression/falsification checks; not a formal kernel proof."}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--input", type=Path, help="JSON file with exactly p, q, E, L")
    mode.add_argument("--demo", action="store_true", help="certify all bundled exact examples")
    mode.add_argument("--self-test", action="store_true", help="run exact examples and validation checks")
    parser.add_argument("--output", type=Path, help="write deterministic JSON to this path instead of stdout")
    args = parser.parse_args()
    if args.self_test:
        result = self_test()
    elif args.demo:
        result = example_bundle()
    else:
        try:
            payload = json.loads(args.input.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            parser.error(str(exc))
        result = certify(payload)
    encoded = json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded, encoding="utf-8")
        print(json.dumps({"output": str(args.output),
                          **({"counts": result["counts"]} if "counts" in result else {}),
                          **({"status": result["status"], "checks": result["checks"]} if "checks" in result else {})}))
    else:
        print(encoded, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
