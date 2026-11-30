"""Exact sixth-order compatibility test for the finite-pressure Solovev equilibrium.

Run with Python 3 and python-flint.  The integers in the matrix are nine times
the normalized Taylor coefficients at (R, Z) = (1, 1/3).  No orbit integration
or finite-difference discretization enters this calculation.
"""
from collections import defaultdict
from fractions import Fraction
from math import comb, factorial

from flint import fmpz_mat, fmpz_poly


def local_pde(wave):
    # Each entry describes (component, R derivative, Z derivative, power of 1/R, factor).
    rr = [(0, 1, 0, 0, 2)]
    rp = [(1, 1, 0, 0, 1), (0, 0, 0, 1, wave), (1, 0, 0, 1, -1)]
    rz = [(0, 0, 1, 0, 1), (2, 1, 0, 0, 1)]
    pp = [(1, 0, 0, 1, 2 * wave), (0, 0, 0, 1, 2)]
    pz = [(1, 0, 1, 0, 1), (2, 0, 0, 1, wave)]
    zz = [(2, 0, 1, 0, 2)]
    # Cylindrical B_R, B_phi, B_Z as (R power, Z power, coefficient).
    field = [[(1, 1, -2)], [(-1, 0, 1)], [(2, 0, 4), (0, 0, -4), (0, 2, 2)]]
    div = {(0, 1, 0, 1, 0):1, (2, 0, 1, 1, 0):1, (0, 0, 0, 0, 0):1, (1, 0, 0, 0, 0):wave}
    operators = [div]
    for strain_row in [(rr, rp, rz), (rp, pp, pz), (rz, pz, zz)]:
        row = defaultdict(int)
        for component_of_field, strain in zip(field, strain_row):
            for power_r, power_z, scalar in component_of_field:
                for component, dr, dz, denominator, factor in strain:
                    row[component, dr, dz, 2 + power_r - denominator, power_z] += scalar * factor
        operators.append({key: value for key, value in row.items() if value})
    return operators


def indices(order):
    """Order monomials by total degree, then ascending power of the first variable."""
    return [(a, degree - a) for degree in range(order + 1) for a in range(degree + 1)]


def integer_pencil(order=6, denom=3):
    column_keys = [(component, a, b) for a, b in indices(order) for component in range(3)]
    columns = {key: index for index, key in enumerate(column_keys)}
    row_monomials = indices(order - 1)

    def evaluate(s):
        matrix = [[0] * len(columns) for _ in range(4 * len(row_monomials))]
        for equation, terms in enumerate(local_pde(s)):
            for row_no, (a, b) in enumerate(row_monomials):
                row = matrix[4 * row_no + equation]
                for (component, dr, dz, p, q), factor in terms.items():
                    for h in range(min(p, a) + 1):
                        for k in range(min(q, b) + 1):
                            u, v = a - h + dr, b - k + dz
                            scale = comb(p, h) * comb(q, k) * denom**(2 - q + k)
                            derivative = (u if dr else 1) * (v if dz else 1)
                            row[columns[component, u, v]] += factor * scale * derivative
        return matrix

    constant, at_one = evaluate(0), evaluate(1)
    linear = [[b - a for a, b in zip(row0, row1)] for row0, row1 in zip(constant, at_one)]
    return constant, linear


def determinant_polynomial(c0, c1, side=83):
    constant = fmpz_mat([r[:side] for r in c0[:side]])
    linear = fmpz_mat([r[:side] for r in c1[:side]])
    values = [int((constant + n * linear).det()) for n in range(side + 1)]

    # Expand Newton's polynomial in the falling-factorial basis.
    coefficients = [Fraction(0)] * (side + 1)
    falling = [1]
    for degree in range(side + 1):
        scale = Fraction(values[0], factorial(degree))
        for j, coefficient in enumerate(falling):
            coefficients[j] += scale * coefficient
        shifted = [0, *falling]
        for j, coefficient in enumerate(falling):
            shifted[j] -= degree * coefficient
        falling = shifted
        values = [b - a for a, b in zip(values, values[1:])]

    assert all(v.denominator == 1 for v in coefficients)
    poly = fmpz_poly([v.numerator for v in coefficients])
    assert poly(side + 1) == (constant + (side + 1) * linear).det()
    return poly


def check_low_modes(c0, c1):
    prime, root_i = 65537, 256
    assert (root_i**2 + 1) % prime == 0
    # All indices are zero-based. The division by nine returns the unscaled minor.
    checks = [(0, {75, 79, 83}, {2, 7, 83}, 7204),
              (1, {75, 79, 83}, {1, 8, 83}, 6918),
              (7, {83}, {83}, 18955)]
    for mode, excluded_rows, excluded_cols, expected in checks:
        rows = [i for i in range(84) if i not in excluded_rows]
        cols = [j for j in range(84) if j not in excluded_cols]
        m = [[(c0[i][j] + mode * root_i * c1[i][j]) % prime for j in cols] for i in rows]
        residue = int(fmpz_mat(m).det()) * pow(9, -len(rows), prime) % prime
        assert residue == expected, (mode, residue)
        print(f"mode {mode}: {len(rows)} by {len(cols)} minor = {residue} modulo {prime}")


def verify_all_modes():
    c0, c1 = integer_pencil()
    check_low_modes(c0, c1)
    determinant = determinant_polynomial(c0, c1)
    coeff = [int(v) for v in (determinant // determinant.content()).coeffs()]
    real = fmpz_poly([(-1)**(j//2)*a if j % 2 == 0 else 0 for j, a in enumerate(coeff)])
    imag = fmpz_poly([(-1)**(j//2)*a if j % 2 else 0 for j, a in enumerate(coeff)])
    divisor = real.gcd(imag)
    primitive = divisor // divisor.content()
    expected = fmpz_poly([0, 0, 1, 0, -2, 0, 1])
    assert determinant.degree() == 14 and primitive == expected
    print(f"degree {determinant.degree()}; primitive gcd at s=i*n is {primitive}")


if __name__ == "__main__":
    verify_all_modes()
