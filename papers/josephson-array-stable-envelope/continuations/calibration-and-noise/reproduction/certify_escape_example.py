"""Exact rational certificate for one finite-mismatch global barrier.

All signs and interval inclusions use fractions.Fraction and integer arithmetic.
Decimal strings are display only. The all-parameter theorem is in
GLOBAL_ESCAPE_THEOREM.md; this program does not replace its proof.
"""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from math import factorial, isqrt
import hashlib
import json
from pathlib import Path


@dataclass(frozen=True)
class I:
    lo: Q
    hi: Q

    def __post_init__(self):
        assert self.lo <= self.hi

    def __add__(self, other):
        z = as_i(other)
        return I(self.lo + z.lo, self.hi + z.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + -as_i(other)

    def __rsub__(self, other):
        return as_i(other) + -self

    def __mul__(self, other):
        z = as_i(other)
        v = [self.lo * z.lo, self.lo * z.hi,
             self.hi * z.lo, self.hi * z.hi]
        return I(min(v), max(v))

    __rmul__ = __mul__

    def __truediv__(self, other):
        z = as_i(other)
        assert z.lo > 0 or z.hi < 0
        return self * I(1 / z.hi, 1 / z.lo)

    def __pow__(self, n):
        assert n >= 0
        ans = as_i(1)
        for _ in range(n):
            ans = ans * self
        return ans


def as_i(x):
    if isinstance(x, I):
        return x
    q = Q(x)
    return I(q, q)


def sqrt_q(q: Q):
    assert q >= 0
    scale = 10**65
    k = isqrt(q.numerator * scale**2 // q.denominator)
    lo, hi = Q(k, scale), Q(k + 1, scale)
    assert lo * lo <= q <= hi * hi
    return I(lo, hi)


def sqrt_i(v: I):
    assert v.lo >= 0
    return I(sqrt_q(v.lo).lo, sqrt_q(v.hi).hi)


def sin_point(x: Q):
    """Alternating-series enclosure; 0 <= x <= 1 is checked."""
    assert 0 <= x <= 1
    n = 35
    s = sum(((-1)**k * x**(2*k + 1) / factorial(2*k + 1)
             for k in range(n + 1)), Q(0))
    following = (-1)**(n + 1) * x**(2*n + 3) / factorial(2*n + 3)
    return I(min(s, s + following), max(s, s + following))


def cos_point(x: Q):
    assert 0 <= x <= 1
    n = 35
    s = sum(((-1)**k * x**(2*k) / factorial(2*k)
             for k in range(n + 1)), Q(0))
    following = (-1)**(n + 1) * x**(2*n + 2) / factorial(2*n + 2)
    return I(min(s, s + following), max(s, s + following))


def sin_i(x: I):
    assert 0 <= x.lo <= x.hi <= 1
    # sin is increasing on [0,1], since cos >= 1-x^2/2 > 0.
    return I(sin_point(x.lo).lo, sin_point(x.hi).hi)


def cos_i(x: I):
    assert 0 <= x.lo <= x.hi <= 1
    # cos is decreasing on [0,1], by positivity of sin in this interval.
    return I(cos_point(x.hi).lo, cos_point(x.lo).hi)


D = Q(1, 10)
EPS = Q(1, 2)
SQRT3 = sqrt_q(Q(3))


def R(x):
    x = as_i(x)
    return sqrt_i(D**2 + (1 - D**2) * (1 - cos_i(x)) / 2)


def F(x):
    x = as_i(x)
    return (-(1 - D**2) * sin_i(x) / (2 * R(x))
            - cos_i(x / 3) + SQRT3 * sin_i(x / 3) + 2)


def H(x):
    x = as_i(x)
    return (-2 * R(x) - 3 * SQRT3 * cos_i(x / 3)
            - 3 * sin_i(x / 3) + (2 - EPS) * x + 3 * SQRT3)


def dec(q: Q):
    with localcontext() as ctx:
        ctx.prec = 28
        return str(Decimal(q.numerator) / Decimal(q.denominator))


def ser(v: I):
    return {
        "rational_lower": str(v.lo),
        "rational_upper": str(v.hi),
        "decimal_lower_display_only": dec(v.lo),
        "decimal_upper_display_only": dec(v.hi),
    }


def main():
    # Strict convexity and exact root counting are the analytic theorem.
    # These signs locate the two roots in its stability region.
    assert D * D < Q(1, 3)
    middle = F(Q(33, 100)) - EPS
    assert middle.hi < 0
    xs = I(Q(147314600607, 10**12), Q(147314600608, 10**12))
    xm = I(Q(655488179736, 10**12), Q(655488179737, 10**12))
    signs = {
        "saddle_left": F(xs.lo) - EPS,
        "saddle_right": F(xs.hi) - EPS,
        "minimum_left": F(xm.lo) - EPS,
        "minimum_right": F(xm.hi) - EPS,
    }
    assert signs["saddle_left"].lo > 0
    assert signs["saddle_right"].hi < 0
    assert signs["minimum_left"].hi < 0
    assert signs["minimum_right"].lo > 0
    hs, hm = H(xs), H(xm)
    b = hs - hm
    assert hm.hi < hs.lo < 0
    assert Q(4669361148, 10**11) < b.lo
    assert b.hi < Q(4669361151, 10**11)
    budget = as_i(8) / b
    assert Q(1713296474, 10**7) < budget.lo
    assert budget.hi < Q(1713296477, 10**7)
    out = {
        "kind": "exact-rational-interval-scientific-certificate",
        "parameters": {"d": str(D), "epsilon": str(EPS)},
        "all_decision_arithmetic": "Fraction; integer isqrt; alternating-series tails",
        "all_parameter_proof": "GLOBAL_ESCAPE_THEOREM.md",
        "root_count_relies_on_proved_strict_convexity": True,
        "root_brackets": {"saddle": ser(xs), "minimum": ser(xm)},
        "middle_sign": ser(middle),
        "endpoint_signs": {k: ser(v) for k, v in signs.items()},
        "saddle_energy_over_E": ser(hs),
        "minimum_energy_over_E": ser(hm),
        "global_barrier_over_E": ser(b),
        "required_W_over_Breq": ser(budget),
        "summary": {
            "barrier_lower": "0.04669361148",
            "barrier_upper": "0.04669361151",
            "required_W_over_Breq_lower": "171.3296474",
            "required_W_over_Breq_upper": "171.3296477",
        },
        "claims_lean_verification": False,
        "claims_stochastic_lifetime": False,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    path = Path(__file__).with_name("exact_escape_example.json")
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out["summary"], indent=2))
    print("Exact certificate passed.")


if __name__ == "__main__":
    main()
