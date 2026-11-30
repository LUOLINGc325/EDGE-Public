"""Exact rank certificate in Cartesian coordinates at the magnetic axis and a regular point.

Requires Python 3 and python-flint. The modulus calculation provides a lower
bound for the rational rank. SPATIAL_RIGIDITY.md proves the matching upper bound.
"""
from itertools import product
from math import comb

from flint import nmod_mat


def monomials(order):
    return [(a, b, degree - a - b) for degree in range(order + 1)
            for a in range(degree + 1) for b in range(degree - a + 1)]


def field_terms():
    # (x²+y²) B in Cartesian coordinates. Keys are x, y, z exponents.
    return [
        {(3, 0, 1): -2, (1, 2, 1): -2, (0, 1, 0): -1},
        {(2, 1, 1): -2, (0, 3, 1): -2, (1, 0, 0): 1},
        {(4, 0, 0): 4, (2, 2, 0): 8, (0, 4, 0): 4,
         (2, 0, 0): -4, (0, 2, 0): -4, (2, 0, 2): 2, (0, 2, 2): 2},
    ]


def shifted(poly, center, prime):
    coeff = {}
    for exponent, scalar in poly.items():
        for index in product(*(range(k + 1) for k in exponent)):
            value = scalar
            for d, k, t in zip(exponent, index, center):
                value *= comb(d, k) * pow(t, d - k, prime)
            coeff[index] = (coeff.get(index, 0) + value) % prime
    return [(index, value) for index, value in coeff.items() if value]


def matrix(order=8, prime=101, center=None):
    if center is None:
        center = (1, 0, pow(3, -1, prime))
    field = [shifted(polynomial, center, prime) for polynomial in field_terms()]
    source = monomials(order)
    target = monomials(order - 1)
    row_index = {row: i for i, row in enumerate(target)}
    array = nmod_mat(4 * len(target), 3 * len(source), prime)

    for column, exponent in enumerate(source):
        for component in range(3):
            j = 3 * column + component
            for axis, power in enumerate(exponent):
                if not power:
                    continue
                derivative = list(exponent)
                derivative[axis] -= 1
                if component == axis:
                    i = 4 * row_index[tuple(derivative)] + 3
                    array[i, j] = power % prime
                # (S_X B)_c includes B_a * d_a X_c and B_a * d_c X_a.
                for eq, coefficients in [(component, field[axis]), (axis, field[component])]:
                    for offset, value in coefficients:
                        output = tuple(d + e for d, e in zip(derivative, offset))
                        if output not in row_index:
                            continue
                        i = 4 * row_index[output] + eq
                        array[i, j] = (int(array[i, j]) + power * value) % prime
    return array


if __name__ == "__main__":
    for prime in (101, 1009):
        for z_index, z in [("0", 0), ("1/3", pow(3, -1, prime))]:
            operator = matrix(prime=prime, center=(1, 0, z))
            rank = operator.rank()
            assert (operator.nrows(), operator.ncols(), rank) == (480, 495, 472)
            print(f"Cartesian 8-jet at (1,0,{z_index}), F_{prime}: "
                  f"{operator.nrows()} x {operator.ncols()}, rank {rank}, nullity {495-rank}")
