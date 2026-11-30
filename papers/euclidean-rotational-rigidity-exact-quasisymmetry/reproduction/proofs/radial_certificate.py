"""Exact first variation of the third radial order about the normalized planar branch.

A coefficient is a real rational constant, cosine, or sine of twice the tangent angle.
Products of two first variations are discarded. The remaining polynomial variables
are transverse disk coordinates u and v. This computation uses the standard library.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from typing import NamedTuple


class Polynomial(dict):
    def __add__(self, other):
        result = Polynomial(self)
        for key, value in polynomial(other).items():
            result[key] = result.get(key, 0) + value
            if not result[key]:
                del result[key]
        return result

    __radd__ = __add__

    def __neg__(self):
        return Polynomial({key: -value for key, value in self.items()})

    def __sub__(self, other):
        return self + (-polynomial(other))

    def __rsub__(self, other):
        return polynomial(other) + (-self)

    def __mul__(self, other):
        values = defaultdict(Q)
        for (mode, i, j), left in self.items():
            for (other_mode, a, b), right in polynomial(other).items():
                if (not mode or not other_mode) and i + j + a + b <= 4:
                    values[mode + other_mode, i + a, j + b] += left * right
        return Polynomial({key: x for key, x in values.items() if x})

    __rmul__ = __mul__

    def __truediv__(self, scalar):
        return self * (1 / Q(scalar))

    def angle_derivative(self):
        return Polynomial({(3 - mode, i, j): (-2 if mode == 1 else 2) * x
                           for (mode, i, j), x in self.items() if mode})

    def degree(self, n):
        return Polynomial({key: x for key, x in self.items() if sum(key[1:]) == n})

    def coefficient(self, i, j):
        return Polynomial({(mode, 0, 0): x for (mode, a, b), x in self.items() if (a, b) == (i, j)})

    def derivative(self, axis):
        return Polynomial({(mode, i - (axis == 0), j - (axis == 1)): x * (i if axis == 0 else j)
                           for (mode, i, j), x in self.items() if (i if axis == 0 else j)})

    def integral_v(self):
        return Polynomial({(mode, i, j + 1): x / (j + 1) for (mode, i, j), x in self.items()})


def polynomial(value):
    if isinstance(value, Polynomial):
        return value
    return Polynomial({(0, 0, 0): Q(value)}) if value else Polynomial()


def monomial(mode, i, j):
    return Polynomial({(mode, i, j): Q(1)})


u, v = monomial(0, 1, 0), monomial(0, 0, 1)
cosine, sine = monomial(1, 0, 0), monomial(2, 0, 0)
radius = 1 + cosine
curvature = 1 - cosine
tilt = 1 + (cosine + 2 * sine) / 5
rho = (u * u + v * v) / 2
nu, circulation = Q(1, 2), Q(3, 2)


class Profiles(NamedTuple):
    pressure: Q
    c2: Polynomial
    speed: Polynomial


def profiles(X):
    B = Q(943, 72) - Q(49, 9) * X
    Y = -Q(347, 72) - X / Q(9)
    pressure = (B + 6 * X) / 2
    A = -B - 2 * X - 2 * Y - Q(5, 4)
    A0 = (A - 2 * X) / (3 * nu**2)
    B0 = -Y / (3 * nu)
    D0 = 2 * A0 + 4 * X
    c2 = 3 * u * u + A0 * u * u + 2 * B0 * u * v + D0 * v * v - pressure * rho
    return Profiles(pressure, c2, 1 + 2 * u + c2)


zero, one = polynomial(0), polynomial(1)
tangent = (one, zero, zero)
basis = [(zero, radius, tilt * curvature), (zero, zero, curvature)]


def add(*vectors):
    return tuple(sum(components, polynomial(0)) for components in zip(*vectors))


def scale(vector, scalar):
    return tuple(x * scalar for x in vector)


def dot(left, right):
    return sum((x * y for x, y in zip(left, right)), polynomial(0))


def cross(a, b):
    return tuple(a[(i + 1) % 3] * b[(i + 2) % 3] - a[(i + 2) % 3] * b[(i + 1) % 3] for i in range(3))


def frenet(vector):
    t, n, z = vector
    return ((t.angle_derivative() - n) * curvature,
            (n.angle_derivative() + t) * curvature, z.angle_derivative() * curvature)


def derivative(vector, axis):
    return tuple(x.derivative(axis) for x in vector)


def angular(vector):
    return tuple(-v * x.derivative(0) + u * x.derivative(1) for x in vector)


def field(F, c, spin):
    fs = add(tangent, frenet(F))
    return scale(add(fs, scale(angular(F), spin)), c), fs


def jacobian(F):
    return dot(add(tangent, frenet(F)), cross(derivative(F, 0), derivative(F, 1)))


def curl_on_disk(F, c, spin):
    velocity, _ = field(F, c, spin)
    return dot(derivative(velocity, 0), derivative(F, 1)) - dot(derivative(velocity, 1), derivative(F, 0))


def quadratic_embedding(data):
    pressure, _, speed = data
    F = add(scale(basis[0], u), scale(basis[1], v))
    velocity = add(frenet(F), scale(angular(F), nu))
    beta = (-circulation * v / 2, circulation * u / 2)
    tang = (u * (beta[0] - dot(velocity, basis[0])) + v * (beta[1] - dot(velocity, basis[1]))) / 2
    F = add(F, scale(tangent, tang))
    velocity, fs = field(F, speed, nu)
    h1 = -pressure - nu * circulation
    F = add(F, scale(basis[0], (dot(velocity, fs).degree(2) - h1 * rho) / 2))
    F = add(F, scale(basis[1], -(speed * jacobian(F)).degree(1).integral_v()))
    curl_v = curl_on_disk(F, speed, nu).coefficient(0, 1)
    F = add(F, scale(basis[1], curl_v * radius * radius * u * u / (2 * nu)))
    curl = curl_on_disk(F, speed, nu)
    assert curl.degree(0) == polynomial(circulation)
    assert curl.degree(1) == 2 * pressure * u / nu
    return F


def third_order(F, data, parameters, return_embedding=False):
    pressure, c2, speed = data
    a, b, c, d, spin_slope, omega = parameters
    amplitude = speed + a*u*u*u + b*u*u*v + c*u*v*v + d*v*v*v
    spin = nu + spin_slope * rho
    velocity, _ = field(F, amplitude, spin)
    curl1 = 2 * pressure * u / nu
    target = (-v * curl1 / 3, u * curl1 / 3)
    parts = [(target[i] - dot(velocity, derivative(F, i))).degree(2) for i in range(2)]
    assert parts[1].derivative(0) == parts[0].derivative(1)
    F = add(F, scale(tangent, (u * parts[0] + v * parts[1]) / 3))
    velocity, fs = field(F, amplitude, spin)
    F = add(F, scale(basis[0], dot(velocity, fs).degree(3) / 2))
    F = add(F, scale(basis[1], -(amplitude * jacobian(F)).degree(2).integral_v()))
    target2 = (pressure / nu) * (c2 - 4*u*u) + omega * rho
    residual = curl_on_disk(F, amplitude, spin).degree(2) - target2
    free = residual.coefficient(1, 1) * radius * radius / (6 * nu)
    F = add(F, scale(basis[1], free*u*u*u))
    residual = curl_on_disk(F, amplitude, spin).degree(2) - target2
    velocity, fs = field(F, amplitude, spin)
    assert not residual.coefficient(1, 1)
    assert not dot(velocity, fs).degree(3) and not (jacobian(F) * amplitude).degree(2)
    if return_embedding:
        return F, amplitude, spin, target2
    return residual.coefficient(0, 2), residual.coefficient(2, 0)


def fourth_order(cubic, data, previous, parameters):
    F, amplitude, spin, target2 = cubic
    pressure, c2, _ = data
    a, b, c, d, e, h2 = parameters
    spin_slope, omega = previous[-2:]
    curl1 = 2 * pressure * u / nu
    p2 = (-nu * omega - 2 * h2 - circulation * spin_slope) / 2
    target3 = (pressure * (amplitude.degree(3) - 4*u*c2 + 8*u*u*u)
               + 4*p2*u*rho - spin_slope*rho*curl1) / nu
    amplitude += a*u*u*u*u + b*u*u*u*v + c*u*u*v*v + d*u*v*v*v + e*v*v*v*v
    velocity, _ = field(F, amplitude, spin)
    target = (-v * target2 / 4, u * target2 / 4)
    parts = [(target[i] - dot(velocity, derivative(F, i))).degree(3) for i in range(2)]
    # Radial homotopy also gives a polynomial continuation off the third-order zero set.
    F = add(F, scale(tangent, (u * parts[0] + v * parts[1]) / 4))
    velocity, fs = field(F, amplitude, spin)
    F = add(F, scale(basis[0], (dot(velocity, fs).degree(4) - h2 * rho * rho) / 2))
    F = add(F, scale(basis[1], -(amplitude * jacobian(F)).degree(3).integral_v()))
    residual = curl_on_disk(F, amplitude, spin).degree(3) - target3
    free = residual.coefficient(2, 1) * radius * radius / (12 * nu)
    F = add(F, scale(basis[1], free*u*u*u*u))
    velocity, fs = field(F, amplitude, spin)
    assert not (dot(velocity, fs).degree(4) - h2 * rho * rho)
    assert not (jacobian(F) * amplitude).degree(3)
    residual = curl_on_disk(F, amplitude, spin).degree(3) - target3
    assert not residual.coefficient(2, 1)
    return residual.coefficient(0, 3), residual.coefficient(1, 2), residual.coefficient(3, 0)


def determinant(matrix):
    rows = [row[:] for row in matrix]
    product = Q(1)
    for i in range(len(rows)):
        pivot = next((j for j in range(i, len(rows)) if rows[j][i]), None)
        if pivot is None:
            return Q(0)
        if pivot != i:
            rows[i], rows[pivot] = rows[pivot], rows[i]
            product *= -1
        product *= rows[i][i]
        for j in range(i + 1, len(rows)):
            factor = rows[j][i] / rows[i][i]
            rows[j] = [left - factor * right for left, right in zip(rows[j], rows[i])]
    return product


def coefficient_matrix(operation, order):
    base = operation((Q(0),) * 6)
    columns = []
    for j in range(6):
        value = operation(tuple(Q(i == j) for i in range(6)))
        columns.append(tuple(x - y for x, y in zip(value, base)))
    if order == 3:
        assert all(not (x + y) for x, y in zip(columns[1], columns[3]))
        del columns[3]
    columns.append(base)
    return [[col[j].get((mode, 0, 0), Q(0)) for col in columns]
            for mode in range(3) for j in range(len(base))]


def modulo(value):
    return value.numerator * pow(value.denominator, -1, 1009) % 1009


def independent_rows(matrix):
    n = len(matrix[0]) - 1
    return next(indices for indices in combinations(range(len(matrix)), n)
                if modulo(determinant([matrix[i][:-1] for i in indices])))


def fit(matrix, indices):
    square = [matrix[i][:-1] for i in indices]
    target = [-matrix[i][-1] for i in indices]
    divisor = determinant(square)
    return [determinant([row[:j] + [y] + row[j+1:] for row, y in zip(square, target)]) / divisor
            for j in range(len(square))]


def calculation(X, include_fourth=False):
    data = profiles(Q(X))
    F = quadratic_embedding(data)
    third = coefficient_matrix(lambda params: third_order(F, data, params), 3)
    obstruction = determinant(third)
    if not include_fourth:
        return obstruction
    indices = independent_rows(third)
    previous = fit(third, indices)
    previous.insert(3, Q(0))
    cubic = third_order(F, data, previous, return_embedding=True)
    fourth = coefficient_matrix(lambda params: fourth_order(cubic, data, previous, params), 4)
    indices4 = independent_rows(fourth)
    residuals = [determinant([fourth[j] for j in (*indices4, i)])
                 for i in range(len(fourth)) if i not in indices4]
    return obstruction, indices, indices4, [modulo(x) for x in residuals]


if __name__ == "__main__":
    d0, d1, d2 = [calculation(X) for X in range(3)]
    quadratic = (d2 - 2 * d1 + d0) / 2
    linear = d1 - d0 - quadratic
    print("third-order determinant at X=0 =", d0)
    coeffs = [d0, linear, quadratic]
    assert coeffs == [-Q(n, 25) for n in (1364744, 950112, 114688)]
    print("third-order polynomial (ascending coefficients) =", list(map(str, coeffs)))
    assert calculation(3) == sum(co * 3**j for j, co in enumerate(coeffs))
    roots = [x for x in range(1009) if not sum(modulo(co) * x**j for j, co in enumerate(coeffs)) % 1009]
    assert roots == [228, 965] and modulo(quadratic)
    for x, expected in zip(roots, (496, 749)):
        value, third_rows, fourth_rows, residues = calculation(x, include_fourth=True)
        assert third_rows == tuple(range(5)) and fourth_rows == tuple(range(6))
        assert not modulo(value) and residues[0] == expected
        print("X =", x, "modulo 1009; third rows", third_rows, "fourth rows", fourth_rows, "minors", residues)
