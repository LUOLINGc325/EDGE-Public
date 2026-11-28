#!/usr/bin/env python3
"""Exact finite-word checks for the singular-Hessian switching-cone example.

Run from any directory with Python 3 and SymPy installed:

    python verify_switching_cone.py

The default JSON destination is ../results/switching_cone_checks.json relative
to this script.  Use --output PATH to select a different destination.

All sign, rank, kernel, inertia, and norm-bound decisions use exact SymPy
rationals. Decimal strings in the JSON are display aids only. The calculation
checks a finite linear example; it does not verify the nonlinear theorem.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import platform
from pathlib import Path

import sympy as sp


def rational_string(value: sp.Expr) -> str:
    """Serialize an exact rational without a floating-point conversion."""
    return str(sp.cancel(value))


def matrix_strings(matrix: sp.Matrix) -> list[list[str]]:
    return [
        [rational_string(matrix[i, j]) for j in range(matrix.cols)]
        for i in range(matrix.rows)
    ]


def principal_minors(matrix: sp.Matrix) -> list[dict[str, object]]:
    """Return every nonempty principal minor of a symmetric matrix."""
    assert matrix == matrix.T
    return [
        {
            "indices": [i + 1 for i in indices],
            "order": size,
            "determinant": matrix.extract(indices, indices).det(),
        }
        for size in range(1, matrix.rows + 1)
        for indices in itertools.combinations(range(matrix.rows), size)
    ]


def serialized_minors(minors: list[dict[str, object]]) -> list[dict[str, object]]:
    return [
        {
            "indices": minor["indices"],
            "order": minor["order"],
            "determinant": rational_string(minor["determinant"]),
        }
        for minor in minors
    ]


def build_report() -> dict[str, object]:
    dimension = 3
    word_length = 5
    identity = sp.eye(dimension)
    hessian = sp.Matrix([[1, 2, 1], [2, 1, 1], [1, 1, sp.Rational(2, 3)]])
    zero_mode = sp.Matrix([-1, -1, 3])
    hessian_eigenvalues = hessian.eigenvals()
    expected_eigenvalues = {sp.Integer(-1): 1, sp.Integer(0): 1, sp.Rational(11, 3): 1}
    assert hessian_eigenvalues == expected_eigenvalues
    assert hessian * zero_mode == sp.zeros(dimension, 1)
    assert (zero_mode.T * zero_mode)[0] == 11
    projection = identity - zero_mode * zero_mode.T / 11
    assert projection == projection.T and projection * projection == projection

    updates: list[sp.Matrix] = []
    update_records: list[dict[str, object]] = []
    for i in range(dimension):
        block_injection = identity[:, i]
        diagonal = hessian[i, i]
        update = identity - block_injection * hessian[i, :] / diagonal
        loss = hessian - update.T * hessian * update
        expected_loss = hessian * block_injection * block_injection.T * hessian / diagonal
        assert diagonal > 0
        assert update * update == update
        assert update * zero_mode == zero_mode
        assert loss == expected_loss
        updates.append(update)
        update_records.append(
            {
                "block": i + 1,
                "matrix": matrix_strings(update),
                "projection_identity": True,
                "zero_mode_fixed": True,
                "exact_energy_identity": True,
            }
        )

    decrement_lower_bound = sp.Rational(1, 1000)
    word_records: list[dict[str, object]] = []
    minimum_minor_by_order: dict[int, sp.Rational | None] = {1: None, 2: None, 3: None}
    maximum_frobenius_squared = sp.Integer(0)
    maximizing_words: list[list[int]] = []
    for word in itertools.product(range(dimension), repeat=word_length):
        if set(word) != set(range(dimension)):
            continue
        product = identity
        for index in word:
            # The first letter acts first: A_w = A_last ... A_first.
            product = updates[index] * product
        loss = hessian - product.T * hessian * product
        loss_minors = principal_minors(loss)
        lower_bound_remainder = loss - decrement_lower_bound * projection
        remainder_minors = principal_minors(lower_bound_remainder)
        assert loss == loss.T
        assert loss.rank() == 2
        assert loss * zero_mode == sp.zeros(dimension, 1)
        assert product * zero_mode == zero_mode
        assert all(minor["determinant"] >= 0 for minor in loss_minors)
        assert all(minor["determinant"] >= 0 for minor in remainder_minors)
        for minor in remainder_minors:
            order = int(minor["order"])
            value = minor["determinant"]
            previous = minimum_minor_by_order[order]
            if previous is None or value < previous:
                minimum_minor_by_order[order] = value
        frobenius_squared = sum(entry**2 for entry in product)
        displayed_word = [index + 1 for index in word]
        if frobenius_squared > maximum_frobenius_squared:
            maximum_frobenius_squared = frobenius_squared
            maximizing_words = [displayed_word]
        elif frobenius_squared == maximum_frobenius_squared:
            maximizing_words.append(displayed_word)
        word_records.append(
            {
                "word": displayed_word,
                "loss_rank": 2,
                "loss_annihilates_zero_mode": True,
                "product_fixes_zero_mode": True,
                "loss_psd": True,
                "uniform_lower_bound_psd": True,
                "loss_principal_minors": serialized_minors(loss_minors),
                "lower_bound_remainder_principal_minors": serialized_minors(remainder_minors),
                "frobenius_norm_squared": rational_string(frobenius_squared),
            }
        )

    expected_word_count = 3**5 - 3 * 2**5 + 3
    assert expected_word_count == 150 and len(word_records) == expected_word_count
    assert maximum_frobenius_squared == 507
    norm_bound = sp.Integer(23)
    assert maximum_frobenius_squared < norm_bound**2

    epsilon = sp.Rational(1, 10**12)
    hessian_norm = sp.Rational(11, 3)
    tilted_form = hessian + epsilon * identity
    assert -1 + epsilon < 0 < epsilon < sp.Rational(11, 3) + epsilon
    # sqrt(epsilon * ||H||) < 2 * 10^-6; the squared comparison is exact.
    square_root_upper_bound = sp.Rational(2, 10**6)
    assert square_root_upper_bound**2 > epsilon * hessian_norm
    tilt_error_upper_bound = (
        epsilon * (norm_bound**2 + 1)
        + 2 * (norm_bound + 1) * square_root_upper_bound
    )
    assert tilt_error_upper_bound < decrement_lower_bound / 2
    kappa = decrement_lower_bound / (2 * (1 + hessian_norm / epsilon))
    assert kappa > 0
    tilted_norm = hessian_norm + epsilon
    nonlinear_growth_factor = 1 + kappa / (2 * tilted_norm)

    tangent_records: list[dict[str, object]] = []
    for i in range(dimension):
        tangent_basis = sp.Matrix.hstack(*hessian[i, :].nullspace())
        assert tangent_basis.shape == (3, 2)
        restricted_hessian = tangent_basis.T * hessian * tangent_basis
        restricted_tilt = tangent_basis.T * tilted_form * tangent_basis
        # On a two-dimensional space determinant < 0 certifies one eigenvalue
        # of each sign in any full-rank basis, by Sylvester's law of inertia.
        assert restricted_hessian.det() == 0 and sp.trace(restricted_hessian) < 0
        assert restricted_tilt.det() < 0
        tangent_records.append(
            {
                "block": i + 1,
                "tangent_basis": matrix_strings(tangent_basis),
                "restricted_hessian": matrix_strings(restricted_hessian),
                "restricted_tilt": matrix_strings(restricted_tilt),
                "restricted_hessian_inertia": {"positive": 0, "negative": 1, "zero": 1},
                "restricted_tilt_inertia": {"positive": 1, "negative": 1, "zero": 0},
                "restricted_tilt_determinant": rational_string(restricted_tilt.det()),
            }
        )

    return {
        "schema_version": 1,
        "purpose": "Exact rational finite-word diagnostic for the switching-cone example",
        "decision_arithmetic": "SymPy exact rationals; all principal minors for PSD decisions",
        "scope": "Finite linear example only; not a verification of the nonlinear theorem",
        "environment": {"python": platform.python_version(), "sympy": sp.__version__},
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "hessian": matrix_strings(hessian),
        "hessian_eigenvalues": [
            {"value": rational_string(value), "multiplicity": multiplicity}
            for value, multiplicity in sorted(hessian_eigenvalues.items())
        ],
        "hessian_inertia": {"positive": 1, "negative": 1, "zero": 1},
        "zero_mode": [rational_string(entry) for entry in zero_mode],
        "orthogonal_complement_projector": matrix_strings(projection),
        "individual_updates": update_records,
        "word_length": word_length,
        "complete_word_count": len(word_records),
        "uniform_decrement_constant_c": rational_string(decrement_lower_bound),
        "all_loss_kernels_equal_hessian_kernel": True,
        "all_uniform_lower_bounds_psd": True,
        "minimum_remainder_principal_minor_by_order": {
            str(order): rational_string(value) for order, value in minimum_minor_by_order.items()
        },
        "maximum_frobenius_norm_squared": rational_string(maximum_frobenius_squared),
        "maximizing_words": maximizing_words,
        "operator_norm_bound_M": rational_string(norm_bound),
        "tilt": {
            "epsilon": rational_string(epsilon),
            "hessian_operator_norm": rational_string(hessian_norm),
            "square_root_upper_bound": rational_string(square_root_upper_bound),
            "error_upper_bound": rational_string(tilt_error_upper_bound),
            "error_upper_bound_decimal": str(tilt_error_upper_bound.evalf(18)),
            "required_upper_bound_c_over_2": rational_string(decrement_lower_bound / 2),
            "strict_error_inequality_verified": True,
            "kappa": rational_string(kappa),
            "kappa_decimal": str(kappa.evalf(18)),
            "tilted_form_operator_norm": rational_string(tilted_norm),
            "nonlinear_negative_energy_growth_factor": rational_string(nonlinear_growth_factor),
            "global_tilted_inertia": {"positive": 2, "negative": 1, "zero": 0},
            "tangent_restrictions": tangent_records,
        },
        "all_checks_passed": True,
        "complete_word_checks": word_records,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "results" / "switching_cone_checks.json",
        help="JSON report destination",
    )
    arguments = parser.parse_args()
    report = build_report()
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    print(
        json.dumps(
            {
                "complete_words": report["complete_word_count"],
                "maximum_frobenius_norm_squared": report["maximum_frobenius_norm_squared"],
                "tilt_error_upper_bound": report["tilt"]["error_upper_bound"],
                "kappa": report["tilt"]["kappa"],
                "all_checks_passed": report["all_checks_passed"],
                "output": str(arguments.output.resolve()),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
