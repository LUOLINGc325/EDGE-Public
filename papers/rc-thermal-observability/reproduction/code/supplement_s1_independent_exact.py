#!/usr/bin/env python3
"""Independent exact finite-algebra audit of RC conditioning Supplement S1."""
import argparse
import hashlib
import json
from pathlib import Path

import sympy as sp


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--supplement", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    supplement_hash = hashlib.sha256(args.supplement.read_bytes()).hexdigest()
    assert supplement_hash == "dfe6e89178279617567397c60f83b3767bb1c945648737db6e7ce581c43f2aac"
    h, s, t, w = sp.symbols("h s t omega", real=True)
    eps = sp.Symbol("epsilon", positive=True)
    b = [sp.Matrix([1, 0, 0]), sp.Matrix([1, -1, 0]), sp.Matrix([1, 0, -1])]
    g = [1, 1, h]
    G = sum((ge * be * be.T for ge, be in zip(g, b)), sp.zeros(3))
    e1 = sp.Matrix([1, 0, 0])
    control = sp.factor(sp.Matrix.hstack(e1, G * e1, G * G * e1).det())
    assert control == h * (h - 1)
    assert control.subs(h, 1 + eps).is_positive is True
    z = sp.Matrix(sp.symbols("x1 x2 x3", real=True))
    assert sp.expand((z.T * G * z)[0] - z[0] ** 2 - (z[0] - z[1]) ** 2 - h * (z[0] - z[2]) ** 2) == 0
    B = s * sp.eye(3) + G
    d = sp.expand(B.det())
    assert sp.expand(d - (s ** 3 + (2 * h + 3) * s ** 2 + (4 * h + 1) * s + h)) == 0
    q = [sp.factor((e1.T * B.adjugate() * be)[0]) for be in b]
    expected_q = [(s + 1) * (s + h), s * (s + h), s * (s + 1)]
    assert all(sp.expand(actual - expected) == 0 for actual, expected in zip(q, expected_q))
    D = (h - (2 * h + 3) * t) ** 2 + t * (4 * h + 1 - t) ** 2
    actual_D = sp.expand(d.subs(s, sp.I * w) * d.subs(s, -sp.I * w))
    assert sp.expand(actual_D - D.subs(t, w ** 2)) == 0
    expected_n = [(1 + t) * (h ** 2 + t), t * (h ** 2 + t), h * t * (1 + t)]
    for ge, qe, ne in zip(g, q, expected_n):
        assert sp.expand(ge * qe.subs(s, sp.I * w) * qe.subs(s, -sp.I * w) - ne.subs(t, w ** 2)) == 0
    A = sp.Matrix([[sp.factor(ne.subs(t, tj) / D.subs(t, tj)) for ne in expected_n] for tj in [0, 1, 2]])
    D1, D2 = sp.expand(D.subs(t, 1)), sp.expand(D.subs(t, 2))
    assert D1 == 17 * h ** 2 + 6 * h + 9
    assert D2 == 41 * h ** 2 + 20 * h + 38
    assert D1.subs(h, 1 + eps).is_positive is True
    assert D2.subs(h, 1 + eps).is_positive is True
    detA = sp.factor(A.det())
    assert sp.cancel(detA - 2 * h * (h ** 2 - 1) / (D1 * D2)) == 0
    assert sp.factor(detA.subs(h, 1 + eps)).is_positive is True
    assert list(A[0, :]) == [1, 0, 0]
    theta = sp.Matrix([0, 1, -1])
    y = (A * theta).applyfunc(sp.factor)
    expected_y = sp.Matrix([0, (h - 1) ** 2 / D1, 2 * (h - 1) * (h - 2) / D2])
    assert all(sp.cancel(x) == 0 for x in y - expected_y)
    assert sp.factor(y[1].subs(h, 1 + eps)).is_positive is True
    assert [sp.limit(entry, h, 1, dir="+") for entry in y] == [0, 0, 0]
    assert [D1.subs(h, 1), D2.subs(h, 1)] == [32, 99]
    assert A.subs(h, 1).rank() == 2
    assert A.subs(h, 1) * theta == sp.zeros(3, 1)
    assert y.subs(h, 2) == sp.Matrix([0, sp.Rational(1, 89), 0])
    assert (theta.T * theta)[0] == 2
    inverse_image = A.inv() * y
    assert all(sp.cancel(x) == 0 for x in inverse_image - theta)
    # The analytic norm conclusion is checked independently in the written audit;
    # this script certifies the exact algebra, positivity and limiting image.
    output = {
        "status": "pass",
        "kind": "independent_exact_supplement_algebra",
        "supplement_sha256": supplement_hash,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "sympy_version": sp.__version__,
        "conductance_matrix": str(G),
        "observability_determinant": str(control),
        "denominator": str(d),
        "adjugate_numerators": [str(x) for x in q],
        "D1": str(D1), "D2": str(D2),
        "sampling_map": str(A),
        "sampling_determinant": str(detA),
        "near_kernel_image": [str(x) for x in y],
        "rank_at_epsilon_zero": 2,
        "special_boundary_h_two": ["0", "1/89", "0"],
        "limits": "Exact finite algebra only; the operator-norm implication is a separate written proof. No Lean compilation.",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "pass", "supplement_sha256": supplement_hash, "output": str(args.output)}))


if __name__ == "__main__":
    main()
