"""Certify the two-point field-strength difference for the paraboloidal axis."""

from math import isqrt


SCALE = 10**45


def integer(value):
    return value * SCALE, value * SCALE


def ceil_div(numerator, denominator):
    return -(-numerator // denominator)


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def subtract(a, b):
    return a[0] - b[1], a[1] - b[0]


def multiply(a, b):
    """Multiply nonnegative intervals."""
    if a[0] < 0 or b[0] < 0:
        raise ValueError("Multiplication requires nonnegative intervals")
    return a[0] * b[0] // SCALE, ceil_div(a[1] * b[1], SCALE)


def divide(a, b):
    if a[0] < 0 or b[0] <= 0:
        raise ValueError("Division requires nonnegative numerator and positive denominator")
    return a[0] * SCALE // b[1], ceil_div(a[1] * SCALE, b[0])


ONE = integer(1)
TWO = integer(2)
FOUR = integer(4)
FIVE = integer(5)


def power(value, exponent):
    output = ONE
    for _ in range(exponent):
        output = multiply(output, value)
    return output


def sqrt(value):
    return isqrt(value[0] * SCALE), isqrt(value[1] * SCALE) + 1


def atan_reciprocal(x):
    partial = integer(0)
    for j in range(32):
        odd = 2 * j + 1
        term = divide(ONE, integer(odd * x**odd))
        partial = subtract(partial, term) if j % 2 else add(partial, term)
    # An alternating bound from the first omitted term.
    return add(partial, (0, divide(ONE, integer(65 * x**65))[1]))


def exp_positive(x):
    if x[0] < 0 or x[1] > 8 * SCALE:
        raise ValueError("Exponential argument outside [0, 8]")
    term = partial = ONE
    for n in range(1, 101):
        term = divide(multiply(term, x), integer(n))
        partial = add(partial, term)
    # All term ratios after n=101 are below 1/2.
    remainder = 2 * divide(multiply(term, x), integer(101))[1]
    return add(partial, (0, remainder))


def enclosures():
    # Machin's identity followed by the elliptic nome.
    pi = subtract(multiply(integer(16), atan_reciprocal(5)),
                  multiply(FOUR, atan_reciprocal(239)))
    q = divide(ONE, exp_positive(divide(multiply(FIVE, pi), TWO)))
    if q[0] <= 0 or q[1] >= SCALE:
        raise ValueError("Nome outside (0, 1)")
    s2 = s3 = ONE
    for n in range(1, 4):
        s2 = add(s2, power(q, n * (n + 1)))
        s3 = add(s3, multiply(TWO, power(q, n * n)))
    # The omitted exponents start at 20 and 16 and increase by at least one.
    one_minus_q = subtract(ONE, q)
    s2 = add(s2, (0, divide(power(q, 20), one_minus_q)[1]))
    s3 = add(s3, (0, divide(multiply(TWO, power(q, 16)), one_minus_q)[1]))
    k = multiply(multiply(FOUR, sqrt(q)), power(divide(s2, s3), 2))

    exp_term = exp_positive(divide(multiply(TWO, pi), FIVE))
    h = divide(multiply(TWO, sqrt(FIVE)), add(exp_term, divide(ONE, exp_term)))
    s = sqrt(subtract(power(h, 2), ONE))
    b0 = divide(add(ONE, divide(ONE, k)), h)
    b1 = divide(TWO, multiply(sqrt(k), s))
    half_difference = divide(subtract(b0, b1), TWO)
    relative = divide(half_difference, b0)
    return {"q": q, "k": k, "h": h, "s": s, "b0": b0, "b1": b1,
            "halfDifference": half_difference, "relative": relative}


def main():
    digits = 13
    unit = 10**digits
    stride = SCALE // unit

    def decimal(value):
        whole, fractional = divmod(value, unit)
        return f"{whole}.{fractional:0{digits}d}"

    values = enclosures()
    if (values["halfDifference"][0] < 860259026071 * stride or
            values["relative"][0] < 73890084017 * stride):
        raise ValueError("The stated positive lower bounds failed")
    for name, (lower, upper) in values.items():
        if lower <= 0 or upper < lower:
            raise ValueError(f"Invalid positive enclosure for {name}")
        print(f"{name} [{decimal(lower // stride)}, {decimal(ceil_div(upper, stride))}]")


if __name__ == "__main__":
    main()
