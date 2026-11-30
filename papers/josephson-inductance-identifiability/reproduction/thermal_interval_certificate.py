#!/usr/bin/env python3
"""Exact rational interval certificate for the finite-temperature five-jet example.

No floating-point arithmetic is used in the certificate or its assertions.
The analytic existence theorem is in manuscript/paper.md, section 10; this file
certifies one nondegenerate instance, xi=1 and b=1/100. Here xi is the thermal
parameter Delta/(2 k_B T), not the observed slope denoted by a in the paper.
"""
from dataclasses import dataclass
from fractions import Fraction as F
import json


@dataclass(frozen=True)
class Interval:
    lo: F
    hi: F

    def __post_init__(self):
        assert self.lo <= self.hi

    @classmethod
    def exact(cls, value):
        q = F(value)
        return cls(q, q)

    def __add__(self, other):
        other = coerce(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-coerce(other))

    def __rsub__(self, other):
        return coerce(other) + (-self)

    def __mul__(self, other):
        other = coerce(other)
        points = [self.lo * other.lo, self.lo * other.hi,
                  self.hi * other.lo, self.hi * other.hi]
        return Interval(min(points), max(points))

    __rmul__ = __mul__

    def reciprocal(self):
        assert self.lo > 0 or self.hi < 0, "Division interval contains zero"
        return Interval(1 / self.hi, 1 / self.lo)

    def __truediv__(self, other):
        return self * coerce(other).reciprocal()

    def __rtruediv__(self, other):
        return coerce(other) * self.reciprocal()

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        result = Interval.exact(1)
        for _ in range(n):
            result = result * self
        return result


def coerce(value):
    return value if isinstance(value, Interval) else Interval.exact(value)


def exp_two_enclosure(n=40):
    # For the omitted terms of exp(2), each successive ratio is at most
    # 2/(n+2). The entire tail is bounded by the geometric series.
    term = F(1)
    partial = term
    for k in range(1, n + 1):
        term *= F(2, k)
        partial += term
    next_term = term * F(2, n + 1)
    upper_tail = next_term / (1 - F(2, n + 2))
    return Interval(partial, partial + upper_tail), upper_tail


def decimal_floor(q, places=15):
    scale = 10**places
    integer = (q.numerator * scale) // q.denominator
    return format_scaled(integer, places)


def decimal_ceil(q, places=15):
    scale = 10**places
    integer = -((-q.numerator * scale) // q.denominator)
    return format_scaled(integer, places)


def format_scaled(integer, places):
    sign = "-" if integer < 0 else ""
    whole, fractional = divmod(abs(integer), 10**places)
    return f"{sign}{whole}.{fractional:0{places}d}"


def bounds(interval):
    interval = coerce(interval)
    return [decimal_floor(interval.lo), decimal_ceil(interval.hi)]


def main():
    exp2, tail_bound = exp_two_enclosure()
    # xi=1: sinh(2)=(E^2-1)/(2E), sech(1)^2=4E/(E+1)^2.
    kappa = 1 - 4 * exp2 / (exp2**2 - 1)
    alpha = kappa / 2
    beta = (3 * kappa - 8 * exp2 / (exp2 + 1)**2) / 8
    K = 10 * beta / (3 * alpha**2)

    b = F(1, 100)
    d = 1 + b
    r3 = -1 / d**3
    r5 = (1 - 9 * b) / d**6
    Q = 4 + 3 * (d + 2) / (d*d + d + 1)**2
    assert Q == (r5 + 4 + 5*r3) / (1 + r3)**2

    m1 = 2 * (1 + r3) / (3 * alpha)
    m2 = 2 * (r5 + 4 + 5*r3) / (15 * beta)
    variance = m2 - m1**2
    slack = m1 - m2
    tau_minus = m1 / 2
    tau_plus = 2*m2/m1 - m1
    denominator = 4*m2 - 3*m1**2
    weight_plus = m1**2 / denominator
    weight_minus = 4*variance / denominator

    # The assumptions of the explicit interior two-atom construction.
    assert alpha.lo > 0
    assert beta.lo > 0
    assert 0 < K.lo <= K.hi < Q < 5
    assert m1.lo > 0 and m1.hi < F(1, 2)
    assert variance.lo > 0
    assert slack.lo > 0
    assert (m1/2 - m2).lo > 0
    assert 0 < tau_minus.lo <= tau_minus.hi < tau_plus.lo
    assert tau_plus.hi < 1
    assert 0 < weight_minus.lo <= weight_minus.hi < 1
    assert 0 < weight_plus.lo <= weight_plus.hi < 1

    # Certify that this particular b lies in the sufficient range of the proof.
    assert b <= F(1, 2)
    assert (3*(5-K)/10 - b).lo > 0
    assert (alpha*K/20 - b).lo > 0

    output = {
        "status": "passed",
        "certificate_scope": "xi=1, b=1/100; rational interval verification of a strict interior thermal two-atom match",
        "arithmetic": "Python standard-library Fraction; no floating-point arithmetic",
        "exp2_series_last_index": 40,
        "exp2_tail_upper_bound_fraction": str(tail_bound),
        "outward_decimal_places": 15,
        "parameters": {"xi": "1", "b": "1/100", "d": "101/100"},
        "intervals": {
            "exp_2": bounds(exp2),
            "alpha": bounds(alpha),
            "beta": bounds(beta),
            "K": bounds(K),
            "Q": bounds(Q),
            "m1": bounds(m1),
            "m2": bounds(m2),
            "m2_minus_m1_squared": bounds(variance),
            "m1_minus_m2": bounds(slack),
            "tau_minus": bounds(tau_minus),
            "tau_plus": bounds(tau_plus),
            "weight_minus": bounds(weight_minus),
            "weight_plus": bounds(weight_plus),
            "r3": bounds(r3),
            "r5": bounds(r5)
        },
        "exact_equalities": [
            "Q=(r5+4+5*r3)/(1+r3)^2",
            "For the symbolic atom formulas, sum(weights)=1, sum(weights*tau)=m1, sum(weights*tau^2)=m2; see manuscript/paper.md, section 10."
        ],
        "not_claimed": [
            "This example is not a proof of the universal theorem; manuscript/paper.md supplies that proof.",
            "Real mixture weights are not asserted to equal integer degeneracies of a two-channel microscopic junction.",
            "No spectral or experimental measurement is simulated or validated."
        ]
    }
    print(json.dumps(output, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
