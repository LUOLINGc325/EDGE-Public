"""Certify the elliptic-axis RMS enclosure with exact rational arithmetic."""

from fractions import Fraction
from math import comb, factorial


COSINE_DEGREE = 12
SINE_DEGREE = 10
KAPPA = Fraction(9, 41)
GAMMA = Fraction(9, 32)


def circle_moment(d, n):
    """Mean of cos(x)**(2*d) times sin(x)**(2*n)."""
    numerator = factorial(2 * d) * factorial(2 * n)
    denominator = 4**(d + n) * factorial(d) * factorial(n) * factorial(d + n)
    return Fraction(numerator, denominator)


def cosh_coefficient(j, n):
    """Coefficient of x**(2*n) in cosh(x)**j."""
    numerator = sum(comb(j, h) * (j - 2 * h)**(2 * n) for h in range(j + 1))
    return Fraction(numerator, 2**j * factorial(2 * n))


def truncated_moment(j):
    total = Fraction(0)
    for d in range(COSINE_DEGREE + 1):
        binomial = Fraction(1)
        for h in range(2 * d):
            binomial *= Fraction(j + 2 * h, 2 * (h + 1))
        cosine_factor = binomial * KAPPA**(2 * d)
        for n in range(SINE_DEGREE + 1):
            sine_factor = cosh_coefficient(j + 1, n) * GAMMA**(2 * n)
            total += cosine_factor * sine_factor * circle_moment(d, n)
    return total


def variance(second, second_normalization, first, first_normalization):
    return Fraction(8, 41) * (second / second_normalization -
                             (first / first_normalization)**2)


def main():
    cosine_tail = KAPPA**(2 * COSINE_DEGREE + 2)
    sine_order = 2 * SINE_DEGREE + 2
    sine_tail = (3 * GAMMA)**sine_order / factorial(sine_order)
    error = Fraction(3, 1) / (1 - KAPPA**2) * (cosine_tail + sine_tail)
    lower = [truncated_moment(j) for j in range(3)]
    upper = [value + error for value in lower]
    variance_lower = variance(lower[2], upper[0], upper[1], lower[0])
    variance_upper = variance(upper[2], lower[0], lower[1], upper[0])
    left = Fraction("0.03540798097054290")
    right = Fraction("0.03540798097054331")
    if not left**2 < variance_lower <= variance_upper < right**2:
        raise ValueError("The rational RMS enclosure failed")
    print("0.03540798097054290 < axis RMS < 0.03540798097054331")


if __name__ == "__main__":
    main()
