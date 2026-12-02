#!/usr/bin/env python3
"""Exact checks for compact_feasibility.md, not a general formal proof.

Dependencies: Python 3 and SymPy. All acceptance checks use exact rational,
symbolic or algebraic arithmetic. The examples are finite diagnostics.
"""

from itertools import combinations
import json
from pathlib import Path
import random

import sympy as sp


REPORT = {"schema": "compact-memory-exact-checks-v1", "groups": []}


def record(label, assertions, **details):
    REPORT["groups"].append({"label": label, "assertions": assertions, **details})


def matrices(v, low, high):
    main = sp.Matrix([[v[i + j] for j in range(3)] for i in range(3)])
    local = sp.Matrix([
        [(low + high) * v[i + j + 1] - v[i + j + 2]
         - low * high * v[i + j] for j in range(2)]
        for i in range(2)
    ])
    return main, local


def check_nonnegative_minors(matrix):
    count = 0
    for size in range(1, matrix.rows + 1):
        for indices in combinations(range(matrix.rows), size):
            determinant = sp.factor(matrix.extract(indices, indices).det())
            assert determinant >= 0, (matrix, indices, determinant)
            count += 1
    return count


def symbolic_matrix_checks():
    t, h, r, mean, second, low, high = sp.symbols(
        "t h r T S ell U", nonzero=True, real=True
    )
    q = 1 - r
    v = [r / t, h, q, mean - t * h, second - t * q]
    main, local = matrices(v, low, high)
    det_expected = -r * (mean**2 - q * second) / t + 2 * mean * h \
        - (second + t) * h**2 - q**2
    assert sp.factor(main.det() - det_expected) == 0
    d0 = (low + high) * mean - second - low * high
    assert sp.factor(local[1, 1] - (d0 - t * local[0, 0])) == 0
    assert sp.factor(sp.expand(local.det()).coeff(h, 2)
                     + (t + low**2) * (t + high**2)) == 0
    main_derivative = main.diff(h)
    assert sp.factor(main_derivative.charpoly().as_expr()
                     - sp.Symbol("lambda") * (sp.Symbol("lambda")**2
                                               - 1 - t**2)) == 0
    record("symbolic transformed matrix and derivative identities", 4)


def family_checks():
    low, high, mean, variance, x, c = sp.symbols(
        "ell U T V x c", real=True
    )
    second = mean**2 + variance
    d = mean - x
    y = mean + variance / d
    weights2 = [variance / (variance + d**2), d**2 / (variance + d**2)]
    for degree, target in enumerate([1, mean, second]):
        assert sp.factor(sum(w * z**degree for w, z in zip(weights2, [x, y]))
                         - target) == 0
    d0 = (low + high) * mean - second - low * high
    weights3 = [
        (second - (c + high) * mean + c * high)
        / ((c - low) * (high - low)),
        d0 / ((c - low) * (high - c)),
        (second - (low + c) * mean + low * c)
        / ((high - low) * (high - c)),
    ]
    for degree, target in enumerate([1, mean, second]):
        assert sp.factor(sum(w * z**degree
                             for w, z in zip(weights3, [low, c, high]))
                         - target) == 0
    a = mean - variance / (high - mean)
    b = mean + variance / (mean - low)
    assert sp.factor(weights3[0].subs(c, a)) == 0
    assert sp.factor(weights3[2].subs(c, b)) == 0

    t, r = sp.symbols("t r", real=True)
    q = 1 - r
    frequency_numerator = sp.factor(
        r * (t + x**2) * (t + y**2)
        - t * (weights2[0] * (t + y**2) + weights2[1] * (t + x**2))
    )
    expected = -(q * t**2 + (q * (x**2 + y**2) - second) * t
                 - r * x**2 * y**2)
    assert sp.factor(frequency_numerator - expected) == 0
    record("two extremizer families and quadratic root identity", 9)


def rational_example():
    low, high, t = sp.Integer(1), sp.Integer(2), sp.Integer(1)
    nodes = [sp.Integer(1), sp.Rational(4, 3), sp.Rational(5, 3), sp.Integer(2)]
    weights = [sp.Rational(1, 4)] * 4
    mean = sum(w * x for w, x in zip(weights, nodes))
    second = sum(w * x*x for w, x in zip(weights, nodes))
    r = sum(w * t/(t + x*x) for w, x in zip(weights, nodes))
    h = sum(w * x/(t + x*x) for w, x in zip(weights, nodes))
    assert (mean, second, r, h) == (
        sp.Rational(3, 2), sp.Rational(43, 18),
        sp.Rational(563, 1700), sp.Rational(387, 850)
    )
    v = [r / t, h, 1-r, mean-t*h, second-t*(1-r)]
    main, local = matrices(v, low, high)
    main_leading = [sp.factor(main[:i, :i].det()) for i in range(1, 4)]
    assert main_leading == [sp.Rational(563, 1700),
                            sp.Rational(483, 34000), sp.Rational(11, 204000)]
    assert local[0, 0] == sp.Rational(59, 1700)
    assert local.det() == sp.Rational(1, 30600)
    assert all(value > 0 for value in main_leading)

    # Explicit positive lower bounds on smallest eigenvalues.
    lower_main = sp.factor(4 * main.det() / sp.trace(main)**2)
    lower_local = sp.factor(local.det() / sp.trace(local))
    assert lower_main == sp.Rational(50490, 1731974689)
    assert lower_local == sp.Rational(1, 3400)
    reference_epsilon = sp.Rational(1, 10**7)
    assert reference_epsilon * sp.Rational(21, 5) < lower_main / 2
    assert reference_epsilon * sp.Rational(1, 4) < lower_local / 2
    corridor = sp.Rational(1, 10**6)
    assert 2 * corridor < lower_main / 2
    assert 4 * corridor < lower_local / 2
    record("exact rational strict-interior example and perturbation bounds", 11,
           parameters={"ell": "1", "U": "2", "t": "1", "B": "1", "m": "0",
                       "T": str(mean), "S": str(second), "r": str(r), "k": str(h)},
           main_leading_minors=list(map(str, main_leading)),
           local_determinant=str(local.det()),
           reference_epsilon=str(reference_epsilon), h_corridor=str(corridor))

    # The three-node Radau reconstruction uses only the five moments.
    z = [v[j+1] - low*v[j] for j in range(4)]
    determinant = sp.factor(z[0]*z[2] - z[1]**2)
    c = sp.factor((z[0]*z[3] - z[1]*z[2]) / determinant)
    d = sp.factor((z[1]*z[3] - z[2]**2) / determinant)
    assert (determinant, c, d) == (sp.Rational(9, 8500),
                                   sp.Rational(545, 162), sp.Rational(149, 54))
    root = sp.sqrt(7369)
    reduced_nodes = [sp.Integer(1), (545-root)/324, (545+root)/324]
    reduced_weights = [sp.Rational(33, 128),
                       sp.Rational(95, 256) + sp.Rational(259, 1886464)*root,
                       sp.Rational(95, 256) - sp.Rational(259, 1886464)*root]
    assert 85**2 < 7369 < 86**2
    # These rational enclosures prove that the nodes and weights are positive
    # and inside the claimed interval, without a floating-point sign decision.
    assert sp.Rational(545-86, 324) > 1
    assert sp.Rational(545+86, 324) < 2
    assert sp.Rational(95, 256) - sp.Rational(259, 1886464)*86 > 0
    for degree in range(5):
        target = sum(w*x**degree/(1+x*x)
                     for w, x in zip(reduced_weights, reduced_nodes))
        assert sp.simplify(target - v[degree]) == 0
    record("explicit three-atom algebraic reconstruction", 10,
           nodes=list(map(str, reduced_nodes)), weights=list(map(str, reduced_weights)))


def finite_spectrum_checks():
    randomizer = random.Random(5413207)
    assertions = 0
    case_count = 36
    for case in range(case_count):
        count = 1 + case % 6
        grid = randomizer.sample(range(12, 73), count)
        nodes = [sp.Rational(j, 12) for j in sorted(grid)]
        low, high = sp.Integer(1), sp.Integer(6)
        raw = [randomizer.randint(1, 11) for _ in nodes]
        weights = [sp.Rational(n, sum(raw)) for n in raw]
        t = sp.Rational(1+case, 3+case % 7)
        mean = sum(w*x for w, x in zip(weights, nodes))
        second = sum(w*x*x for w, x in zip(weights, nodes))
        r = sum(w*t/(t+x*x) for w, x in zip(weights, nodes))
        h = sum(w*x/(t+x*x) for w, x in zip(weights, nodes))
        v = [r/t, h, 1-r, mean-t*h, second-t*(1-r)]
        for degree in range(5):
            assert sp.factor(sum(w*x**degree/(t+x*x)
                                 for w, x in zip(weights, nodes))-v[degree]) == 0
            assertions += 1
        main, local = matrices(v, low, high)
        assertions += check_nonnegative_minors(main)
        assertions += check_nonnegative_minors(local)
        assert r*low**2/(1-r) <= t <= r*high**2/(1-r)
        assertions += 1
    record("deterministic exact finite-spectrum consistency cases", assertions,
           cases=case_count, seed=5413207, nodes_per_case="1 through 6")


def main():
    symbolic_matrix_checks()
    family_checks()
    rational_example()
    finite_spectrum_checks()
    REPORT["status"] = "PASS"
    REPORT["assertions"] = sum(group["assertions"] for group in REPORT["groups"])
    REPORT["arithmetic"] = "exact rational, symbolic, and quadratic algebraic"
    REPORT["proves_general_theorems"] = False
    REPORT["lean_executed"] = False
    destination = Path(__file__).resolve().parents[1] / "results" / "compact_independent_checks.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(REPORT, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps(REPORT, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
