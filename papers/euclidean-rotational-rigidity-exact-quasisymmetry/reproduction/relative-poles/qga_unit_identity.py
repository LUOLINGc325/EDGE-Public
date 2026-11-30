"""Verify the zero Euler unit-ideal witness over the integers."""

import argparse
from functools import reduce
import json
from math import gcd
from pathlib import Path


def add_term(poly, monomial, coefficient):
    total = poly.get(monomial, 0) + coefficient
    if total:
        poly[monomial] = total
    else:
        poly.pop(monomial, None)


def exponent_sum(first, second):
    return tuple(a + b for a, b in zip(first, second))


def product(first, second):
    result = {}
    for a, ca in first.items():
        for b, cb in second.items():
            add_term(result, exponent_sum(a, b), ca * cb)
    return result


def primitive(poly):
    divisor = reduce(gcd, poly.values(), 0)
    return {m: c // divisor for m, c in poly.items()} if divisor > 1 else poly


def templates(rows):
    """Specialize the Euler equation and reduce in the quadratic c-module."""
    zero = (0, 0, 0, 0)
    twice_c = (2, 0, 0, 0)
    numerator = {
        (1, 0, 0, 0): 32,
        (0, 1, 0, 0): 8,
        (0, 0, 1, 0): 64,
        (0, 0, 0, 1): 9,
        (0, 1, 0, 1): -1,
    }
    powers = [{zero: 1}]
    specialized = []
    for row in rows:
        degree = max(m[4] for m, _ in row)
        while len(powers) <= degree:
            powers.append(product(powers[-1], numerator))
        result = {}
        for (*monomial, order), coefficient in row:
            scale = int(coefficient) * 4 ** (degree - order)
            for m, c in powers[order].items():
                add_term(result, exponent_sum(monomial, m), scale * c)
        specialized.append(primitive(result))
    lead = specialized[0]
    pivot = lead[twice_c]
    assert pivot
    assert all(m[0] <= 1 or m == twice_c for m in lead)

    def remainder(poly):
        for degree in range(max((m[0] for m in poly), default=0), 1, -1):
            new = {}
            for m, c in poly.items():
                new[m] = pivot * c
            for m, number in poly.items():
                if m[0] == degree:
                    offset = (m[0] - 2, *m[1:])
                    for n, factor in lead.items():
                        add_term(new, exponent_sum(offset, n), -number * factor)
            poly = primitive(new)
        return poly

    basis = []
    remainders = [remainder(row) for row in specialized[1:]]
    for row in remainders:
        basis.extend((row, remainder({(m[0] + 1, *m[1:]): c for m, c in row.items()})))
    return basis, [len(lead), *(len(row) for row in remainders)]


def verify(root):
    witness = root / "qga-unit"
    metadata = json.loads((witness / "index.json").read_text(encoding="utf-8"))
    rows = json.loads((root / "qga_rows.json").read_text(encoding="utf-8"))
    assert metadata["encoding"] == "signed-hexadecimal" and len(rows) == 7
    basis, term_counts = templates(rows)
    assert term_counts == metadata["termCounts"]
    denominator = int(metadata["denominator"], 16)
    assert denominator > 0
    residue = {(0, 0, 0, 0): -denominator}
    support = set()
    indices = set()
    for filename in metadata["chunks"]:
        assert filename == Path(filename).name
        with (witness / filename).open(encoding="utf-8") as data:
            for line in data:
                index, d, q, g, coefficient = line.split()
                t = int(index)
                d, q, g = map(int, (d, q, g))
                coefficient = int(coefficient, 16)
                key = (t, d, q, g)
                assert key not in indices
                assert 0 <= t < len(basis) and 0 <= min(d, q, g) <= max(d, q, g) < 64
                assert coefficient
                indices.add(key)
                for m, c in basis[t].items():
                    target = exponent_sum(m, (0, d, q, g))
                    support.add(target)
                    add_term(residue, target, c * coefficient)
    # Convert in short blocks so this works with Python's decimal digit limit.
    decimal_digits = 0
    magnitude = denominator
    while magnitude >= 10**100:
        magnitude //= 10**100
        decimal_digits += 100
    decimal_digits += len(str(magnitude))
    assert not residue and len(indices) == metadata["nonzeroTerms"] == 1593
    assert decimal_digits == metadata["denominatorDigits"] == 6658
    assert len(support) == 1660
    return {
        "nonzeroMultipliers": len(indices),
        "denominatorDigits": decimal_digits,
        "supportChecked": len(support),
        "integerRemainder": "zero",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_directory", nargs="?", type=Path, default=Path(__file__).resolve().parent)
    if not __debug__:
        parser.error("run with Python assertions enabled")
    print(json.dumps(verify(parser.parse_args().input_directory)))
