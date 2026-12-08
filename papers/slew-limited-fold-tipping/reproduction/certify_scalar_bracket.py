#!/usr/bin/env python3
"""Exact rational certificates for a finite-slew fold threshold bracket.

This script certifies signs for the linear ramp equation y''=(a-v)y,
y(0)=1, y'(0)=sqrt(a), over 0<=v<=2. It does not use a floating ODE
solver, Airy implementation, or sampled positivity as a proof.

The entire solution on |v|=4 is bounded by B=2*3**21 by complex-path
Gronwall. Cauchy's estimate gives the explicit power-series tails below.
Bernstein coefficients certify positivity throughout the ramp. Alternating
Taylor bounds certify the short plateau. All pass/fail decisions use Fraction.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F
from math import comb, factorial, isqrt
from pathlib import Path
import hashlib
import json


@dataclass(frozen=True)
class I:
    lo: F
    hi: F

    def __add__(self, other):
        other = box(other)
        return I(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-box(other))

    def __mul__(self, other):
        other = box(other)
        xs = [self.lo*other.lo, self.lo*other.hi,
              self.hi*other.lo, self.hi*other.hi]
        return I(min(xs), max(xs))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = box(other)
        if other.lo <= 0 <= other.hi:
            raise ZeroDivisionError("Interval includes zero")
        return self * I(1/other.hi, 1/other.lo)


def box(x):
    if isinstance(x, I):
        return x
    return I(F(x), F(x))


def sqrt_box(x: F, digits: int = 45) -> I:
    scale = 10**digits
    low = isqrt((x.numerator*scale*scale)//x.denominator)
    lo, hi = F(low, scale), F(low+1, scale)
    assert lo*lo <= x <= hi*hi
    return I(lo, hi)


def expand(a: F, degree: int):
    coef = [box(1), sqrt_box(a)]
    for n in range(degree-1):
        prev = coef[n-1] if n else box(0)
        coef.append((a*coef[n]-prev)/((n+2)*(n+1)))
    return coef


def bernstein(coef, right=F(2)):
    n = len(coef)-1
    return [sum((coef[i]*(right**i)*F(comb(k,i),comb(n,i))
                 for i in range(k+1)), box(0)) for k in range(n+1)]


def evaluate(coef, x):
    out = box(0)
    for a in reversed(coef):
        out = out*x+a
    return out


def enclosure(a: F, degree=80, right=F(2)):
    assert F(3,4) <= a <= F(5,4)
    assert 0 < right <= 2
    assert degree >= 2
    coef = expand(a, degree)
    deriv = [coef[i]*i for i in range(1,len(coef))]
    majorant = 2*3**21
    # Uniform bounds for 0<=v<=2, from radius-four Cauchy estimates.
    tail_y = F(majorant, 2**degree)
    tail_dy = F(majorant*(degree+2), 2**(degree+1))
    b = bernstein(coef, right)
    bd = bernstein(deriv, right)
    y_min = min(x.lo for x in b)-tail_y
    dy_min = min(x.lo for x in bd)-tail_dy
    y = evaluate(coef,right)+I(-tail_y,tail_y)
    dy = evaluate(deriv,right)+I(-tail_dy,tail_dy)
    assert y_min > 0
    return {"a":a,"degree":degree,"ramp_endpoint":right,"y":y,"dy":dy,
            "y_min":y_min,"dy_min":dy_min,
            "tail_y":tail_y,"tail_dy":tail_dy}


def trig_boxes(k_squared: F, length: F, terms: int=12):
    # cos(k*l) and sin(k*l)/k with exact rational coefficients.
    assert 0 < k_squared*length*length < 1
    c = sum(((-1)**j*k_squared**j*length**(2*j)/factorial(2*j)
             for j in range(terms)),F(0))
    s = sum(((-1)**j*k_squared**j*length**(2*j+1)/factorial(2*j+1)
             for j in range(terms)),F(0))
    dc = (-1)**terms*k_squared**terms*length**(2*terms)/factorial(2*terms)
    ds = (-1)**terms*k_squared**terms*length**(2*terms+1)/factorial(2*terms+1)
    return I(min(c,c+dc),max(c,c+dc)), I(min(s,s+ds),max(s,s+ds))


def small_view(x):
    if isinstance(x,I):
        # Display values only; signs were decided using exact rationals.
        return {"lower_float_for_display":float(x.lo),
                "upper_float_for_display":float(x.hi)}
    if isinstance(x,F):
        return float(x)
    return x


def main():
    # The safe reference has the weaker barrier a=0.999. Its A=4
    # peak-two, slope-one triangle has positive centre log derivative.
    safe = enclosure(F(999,1000))
    assert safe["dy_min"] > 0
    assert safe["dy"].lo > 0

    # The escaping reference has the stronger barrier a=1.001. Its
    # A=4.1 trapezoid has half-plateau length 1/40 at peak two.
    unsafe = enclosure(F(1001,1000))
    assert unsafe["dy"].lo > 0
    k2, length = F(999,1000), F(1,40)
    c,s = trig_boxes(k2,length)
    centre_y = unsafe["y"]*c+unsafe["dy"]*s
    centre_dy = unsafe["dy"]*c-k2*unsafe["y"]*s
    assert c.lo > 0 and s.lo > 0
    assert centre_y.lo > 0 and centre_dy.hi < 0

    # A wider, still exact bracket for the delta<=10^-3 physical tube.
    # It tolerates error 1/25: a peak-19/10 triangle has dose 361/100;
    # a peak-two trapezoid of dose 9/2 has half-plateau length 1/8.
    wide_safe = enclosure(F(24,25), right=F(19,10))
    assert wide_safe["dy_min"] > 0 and wide_safe["dy"].lo > 0
    wide_unsafe = enclosure(F(26,25))
    assert wide_unsafe["dy"].lo > 0
    wide_k2, wide_length = F(24,25), F(1,8)
    wide_c, wide_s = trig_boxes(wide_k2, wide_length)
    wide_y = wide_unsafe["y"]*wide_c + wide_unsafe["dy"]*wide_s
    wide_dy = wide_unsafe["dy"]*wide_c-wide_k2*wide_unsafe["y"]*wide_s
    assert wide_c.lo > 0 and wide_s.lo > 0
    assert wide_y.lo > 0 and wide_dy.hi < 0

    # The first plateau derivative zero lies before length: on this
    # interval y stays positive (cos positive, ramp derivative positive),
    # so y' strictly decreases. There is no excited-root ambiguity.
    payload = {
        "certificate_type":"exact_rational_with_analytic_tail_bounds",
        "arithmetic":"Python fractions.Fraction; no float used in assertions",
        "normal_caps":{"M":"2","R":"1"},
        "barrier_error":"1/1000",
        "safe":{"dose":"4","baseline":"999/1000",
                "all_admissible_shapes_return":True,
                "ramp":{k:small_view(v) for k,v in safe.items()}},
        "unsafe":{"dose":"41/10","baseline":"1001/1000",
                  "witness":"saturated trapezoid; half plateau 1/40",
                  "strict_escape":True,
                  "ramp":{k:small_view(v) for k,v in unsafe.items()},
                  "centre_y":small_view(centre_y),
                  "centre_derivative":small_view(centre_dy)},
        "wide_bracket":{
            "barrier_error":"1/25",
            "safe":{"dose":"361/100","baseline":"24/25",
                    "all_admissible_shapes_return":True,
                    "ramp":{k:small_view(v) for k,v in wide_safe.items()}},
            "unsafe":{"dose":"9/2","baseline":"26/25",
                      "witness":"saturated trapezoid; half plateau 1/8",
                      "strict_escape":True,
                      "ramp":{k:small_view(v) for k,v in wide_unsafe.items()},
                      "centre_y":small_view(wide_y),
                      "centre_derivative":small_view(wide_dy)}},
        "proof_dependencies":[
            "complex-path Gronwall and Cauchy coefficient estimate",
            "Bernstein convex-hull enclosure on the whole ramp",
            "alternating Taylor remainder on the plateau",
            "manuscript's all-waveform concentration and first-root theorem"],
        "does_not_prove":"The generic fold reduction or Cessi basin bridge; those have separate analytic proofs and parameter certificates.",
        "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    out=Path(__file__).resolve().parent/"scalar-bracket-certificate.json"
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(payload,indent=2)+"\n")
    print(json.dumps({"safe_dose":4,"unsafe_dose":4.1,
                      "barrier_error":0.001,"all_exact_assertions_passed":True,
                      "safe_derivative_lower":float(safe["dy"].lo),
                      "unsafe_centre_derivative_upper":float(centre_dy.hi)}))
    print(json.dumps({"wide_safe_dose":3.61,"wide_unsafe_dose":4.5,
                      "barrier_error":0.04,"all_exact_assertions_passed":True,
                      "wide_safe_derivative_lower":float(wide_safe["dy"].lo),
                      "wide_unsafe_centre_derivative_upper":float(wide_dy.hi)}))


if __name__ == "__main__":
    main()
