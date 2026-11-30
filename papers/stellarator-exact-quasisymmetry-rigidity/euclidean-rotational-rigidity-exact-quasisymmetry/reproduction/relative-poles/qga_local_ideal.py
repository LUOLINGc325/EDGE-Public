"""Check the qga a-only local chart at c=-1/8 and d=-1/2."""

from fractions import Fraction
from itertools import combinations_with_replacement
import json
from math import comb
from pathlib import Path


def monomial(*slots):
    return tuple(slots.count(i) for i in range(5))


COLUMNS = [monomial(), *(monomial(i) for i in range(5)),
           *(monomial(i, j) for i, j in combinations_with_replacement(range(5), 2))]
INDEX = {e: i for i, e in enumerate(COLUMNS)}


def normalize(coefficient, prime):
    return coefficient.numerator * pow(coefficient.denominator, prime-2, prime) % prime


def jets(rows):
    """Translate the seven rows to the local chart and truncate at degree two."""
    table = []
    for row in rows:
        data = [Fraction(0) for _ in COLUMNS]
        for (c, d, q, g, p), coefficient in row:
            remaining = 2 - q - g - p
            for i in range(min(c, remaining)+1):
                for j in range(min(d, remaining-i)+1):
                    number = Fraction(coefficient) * comb(c, i) * comb(d, j)
                    number *= Fraction(-1, 8)**(c-i) * Fraction(-1, 2)**(d-j)
                    data[INDEX[i, j, q, g, p]] += number
        table.append(data)
    return table


def independent_rows(rows, prime):
    basis = {}
    original = []
    pivots = []
    for i, raw in enumerate(rows):
        row = raw[:]
        for j, coefficient in enumerate(row):
            if not coefficient:
                continue
            if j in basis:
                row[j:] = [(a-coefficient*b) % prime for a, b in zip(row[j:], basis[j][j:])]
            else:
                inverse = pow(coefficient, prime-2, prime)
                row[j:] = [v*inverse % prime for v in row[j:]]
                basis[j] = row
                original.append(i)
                pivots.append(j)
                break
    return original, pivots


def determinant(rows, prime):
    determinant = 1
    for j, row in enumerate(rows):
        position = next(i for i in range(j, len(rows)) if rows[i][j])
        if position != j:
            rows[j], rows[position] = rows[position], row
            determinant *= -1
        row = rows[j]
        determinant = determinant * row[j] % prime
        inverse = pow(row[j], prime-2, prime)
        for lower in rows[j+1:]:
            multiple = lower[j]*inverse % prime
            lower[j:] = [(a-multiple*b) % prime for a,b in zip(lower[j:], row[j:])]
    return determinant


def verify(rows, prime=1009):
    rational = jets(rows)
    for a, b, c, q, g, p, *_ in rational:
        assert a == 0
        assert g + Fraction(-649, 1824)*b + Fraction(189, 304)*c + Fraction(-123, 1216)*q == 0
        assert p + Fraction(10, 57)*b - Fraction(6, 19)*c + Fraction(3, 76)*q == 0
    table = []
    for vector in rational:
        row = [normalize(c, prime) for c in vector]
        table.append(row)
        for i in range(5):
            multiple = [0 for _ in row]
            for column in range(6):
                exponent = tuple(e+(j == i) for j, e in enumerate(COLUMNS[column]))
                multiple[INDEX[exponent]] = row[column]
            table.append(multiple)
    selected, columns = independent_rows(table, prime)
    minor = determinant([[table[i][j] for j in columns] for i in selected], prime)
    assert len(selected) == 18 and minor == 291
    return {"prime": prime, "exactLinearRemainders": "zero", "rank": len(selected),
            "pivotRows": selected, "pivotColumns": columns, "pivotDeterminant": minor}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    data = Path(__file__).resolve().with_name("qga_rows.json")
    print(json.dumps(verify(json.loads(data.read_text(encoding="utf-8")))))
