"""Rebuild the qga Frobenius rows and check the zero Euler coefficient."""

import argparse
from collections import defaultdict
from functools import cache
import json
from math import comb, gcd, lcm
from pathlib import Path

from flint import fmpq_mpoly_ctx


NAMES = ("c", "d", "Q", "G", "P", "H")
RING = fmpq_mpoly_ctx.get(NAMES)
C, D, Q, G, P, H = RING.gens()
ZERO, ONE = RING.constant(0), RING.constant(1)
CONSTANT = (0,) * len(NAMES)
WEIGHTS = (1, 1, 1, 2, 1, 1)


def primitive(poly):
    data = poly.to_dict()
    denominator = lcm(*(int(v.denominator) for v in data.values()))
    integers = {m: int(v * denominator) for m, v in data.items()}
    common = gcd(*integers.values())
    if integers[max(integers, key=lambda m: tuple(reversed(m)))] < 0:
        common = -common
    return RING.from_dict({m: value // common for m, value in integers.items()})


def prepare(raw, limit):
    result = []
    for index, row in enumerate(raw):
        groups = defaultdict(lambda: defaultdict(int))
        for coefficient, powers in row["terms"]:
            if powers[6] or any(powers[pos] for pos in range(8, 20) if pos not in (14, 17)):
                continue
            order_h, order_p = powers[17], powers[14]
            order_q = powers[3] - order_h
            order_g = powers[4] - order_p - 2 * order_h
            assert min(order_q, order_g) >= 0
            parameter_powers = (0, 0, order_q, order_g, order_p, order_h)
            phase = sum(powers[pos] for pos in (3, 4, 5, 7)) % 4
            signed = int(coefficient) * (-1 if phase >= 2 else 1) * (-1 if index == 4 else 1)
            assert phase % 2 == (1, 1, 0, 0, 1, 0)[index]
            for a in range(powers[0] + 1):
                for b in range(powers[1] + 1):
                    exponents = (a, b, *powers[2:6])
                    weight = sum(e * w for e, w in zip(exponents, WEIGHTS))
                    if weight <= limit:
                        number = signed * comb(powers[0], a) * comb(powers[1], b)
                        number *= (-2) ** (powers[0] - a) * 2 ** (powers[1] - b)
                        groups[exponents][parameter_powers] += number
        denominator = int(row["den"]) * (2**39 if index == 4 else 1)
        normalized = [(e, RING.from_dict(dict(coefficients)) / denominator)
                      for e, coefficients in groups.items()]
        result.append([(e, poly) for e, poly in normalized if poly])
    return result


def frobenius(raw, limit):
    prepared = prepare(raw, limit)
    state = [[ZERO] for _ in WEIGHTS]

    @cache
    def coefficient(exponents, order):
        minimum = sum(e * w for e, w in zip(exponents, WEIGHTS))
        if order < minimum:
            return ZERO
        count = sum(exponents)
        if count == 0:
            return ONE if order == 0 else ZERO
        i = next(i for i, exponent in enumerate(exponents) if exponent)
        if count == 1:
            return state[i][order]
        inner = list(exponents)
        inner[i] -= 1
        inner = tuple(inner)
        inner_minimum = minimum - WEIGHTS[i]
        return sum((state[i][j] * coefficient(inner, order-j)
                    for j in range(WEIGHTS[i], order - inner_minimum + 1) if state[i][j]), ZERO)

    def value(index, order):
        return sum((p * coefficient(e, order) for e, p in prepared[index]), ZERO)

    def pair(i, j, order):
        return sum((state[i][k] * state[j][order - k] for k in range(1, order)), ZERO)

    denominators = [[value(1, 0)], [value(3, 0)]]
    pivot = [a[0].to_dict() for a in denominators]
    assert all(set(a) == {CONSTANT} for a in pivot)
    pivot = [a[CONSTANT] for a in pivot]
    assert pivot == [16, -131072]
    residuals, euler = [], [ZERO]
    k, u, v, q, g, t = state
    for n in range(1, limit+1):
        for row in state:
            row.append(ZERO)
        if n == 2:
            q[n] = ONE
        elif n > 2:
            q[n] = (pair(3, 1, n) - pair(3, 0, n)) / (2 * (n - 2))
        if n == 1:
            g[n] = t[n] = ONE
        else:
            g[n] = (2 * Q * pair(4, 3, n) - 2 * pair(4, 5, n)
                    - pair(4, 0, n) - pair(4, 1, n)) / (2 * (n - 1))
            t[n] = (pair(5, 5, n) - pair(5, 0, n)) / (2 * (n - 1))
        rhs = []
        for j, index in enumerate((0, 2)):
            history = sum((2 * (n-i) * denominators[j][i] * state[j+1][n-i]
                           for i in range(1, n)), ZERO)
            rhs.append((value(index, n) - history) / pivot[j])
        residual = value(4, n)
        if n == 1:
            u[n] = D
            k[n] = -rhs[0] / 2 - u[n]
        elif n == 2:
            u[n] = C
            k[n] = -(residual + 36 * u[n]) / 24
        else:
            k[n] = rhs[1] / (4 * (n - 1) * (n - 2))
            u[n] = rhs[0] / (2 * (n - 2)) - k[n]
        v[n] = 2 * n * k[n]
        # The order-n slots used in value() have changed after the pivots.
        coefficient.cache_clear()
        denominators[0].append(value(1, n))
        denominators[1].append(value(3, n))
        residuals.append(residual + (48 - 12*n) * k[n] + 36 * u[n])
        en = (16*k[n] + 16*u[n] + 32*Q*q[n] + 16*Q*pair(3, 1, n)
              + 8*t[n] + 4*Q*pair(3, 5, n) + (P-2*G)*pair(4, 5, n)
              + G*g[n] + Q*G*pair(3, 4, n))
        euler.append(en)
        rhs_euler = sum(((2*Q*q[j] + t[j] - 2*k[j] - u[j])*euler[n-j]
                         for j in range(1, n)), ZERO)
        if n <= 6:
            assert (2*n-4)*en == rhs_euler, n
    assert euler[1] == ZERO
    assert 4*euler[2] == 4*P - 32*C - 8*D - 64*Q - 9*G + G*D
    return residuals


def reduced_rows(raw):
    residuals = frobenius(raw, 12)
    first = primitive(residuals[3])
    h_monomial = (0, 0, 0, 0, 0, 1)
    h_pivot = residuals[5].to_dict()[h_monomial]
    assert h_pivot
    solved_h = -(residuals[5] - h_pivot * H) / h_pivot
    assert all(m[5] == 0 for m in solved_h.to_dict())
    c2 = (2, 0, 0, 0, 0, 0)
    c_pivot = first.to_dict()[c2]
    assert c_pivot
    assert all(e[0] < 2 or e == c2 for e in first.to_dict())
    rows = [first]
    for x in residuals[4:]:
        polynomial = x.compose(C, D, Q, G, P, solved_h)
        _, remainder = divmod(polynomial, first)
        if remainder:
            rows.append(primitive(remainder))
    return [{e[:5]: int(c) for e, c in p.to_dict().items()} for p in rows]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jet-only", action="store_true", help="verify the order-six Euler recurrence")
    options = parser.parse_args()
    if not __debug__:
        parser.error("run with Python assertions enabled")
    here = Path(__file__).resolve().parent
    frame = json.loads((here / "fast_four_faces_physical.json").read_text(encoding="utf-8"))
    raw = frame["frames"]["qga"]
    if options.jet_only:
        frobenius(raw, 6)
        print("Order 6 verified. E[1] = 0 and 4 E[2] = 4 P - 32 c - 8 d - 64 Q - 9 G + G d.")
        return
    provided = json.loads((here / "qga_rows.json").read_text(encoding="utf-8"))
    expected = [{tuple(e): int(c) for e, c in row} for row in provided]
    regenerated = reduced_rows(raw)
    assert regenerated == expected
    assert [len(row) for row in regenerated] == [30, 136, 201, 288, 400, 542, 719]
    print("Verified the zero Euler recurrence and rebuilt all seven exact qga rows.")


if __name__ == "__main__":
    main()
