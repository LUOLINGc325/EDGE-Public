"""Exact finite certificate for the Josephson calibration converse.

All decisive comparisons use fractions; floats are display only.
Run from the continuation directory: python3 code/certify_calibration_bound.py.
"""

from fractions import Fraction as F
from pathlib import Path
import json


def positive_bessel_bounds(z: F, order: int, last: int = 40):
    x = z * z / 4
    term = F(1) if order == 0 else z / 2
    total = term
    for m in range(1, last + 1):
        term *= x / (m * (m + order))
        total += term
    first_omitted = term * x / ((last + 1) * (last + 1 + order))
    ratio = x / ((last + 2) * (last + 2 + order))
    assert 0 < ratio < 1
    return total, total + first_omitted / (1 - ratio)


def serialized(x: F):
    return {"numerator": str(x.numerator), "denominator": str(x.denominator),
            "display_decimal": float(x)}


def certificate():
    checks = []

    def check(name, condition):
        assert condition, name
        checks.append(name)

    zlo, zhi = F(1027, 100), F(11)
    lo0, hi0 = positive_bessel_bounds(zlo, 0)
    lo1, hi1 = positive_bessel_bounds(zlo, 1)
    check("A(10.27)<19/20", 20 * hi1 < 19 * lo0)
    lo0b, hi0b = positive_bessel_bounds(zhi, 0)
    lo1b, hi1b = positive_bessel_bounds(zhi, 1)
    check("A(11)>19/20", 20 * lo1b > 19 * hi0b)
    check("thermal gap interval nonempty below cap", 0 < zlo < zhi < 20)

    jlo = F(1503, 625)
    x = jlo * jlo / 4
    term, partial = F(1), F(1)
    for m in range(1, 16):
        term *= -x / (m * m)
        partial += term
    check("J0 alternating lower sum positive", partial > 0)
    check("J0 omitted terms decrease", x < 16 * 16)
    check("J1 positive on (0,jlo] from two-term bound", jlo * jlo < 8)

    t = F(1599, 500)
    check("t>1", t > 1)
    qratio = (400 + zlo * zlo + 2 * jlo * jlo) / (400 - zlo * zlo)
    check("exp(rho)>3.198", (t + 1 / t) / 2 < qratio)

    q, delta = 20, F(1, 20)
    margin = 1 - (q - 1) * delta
    check("positive q-grid peak margin", margin > 0)
    z = t ** (-q)
    # Positive-series expressions establish monotonicity in rho. The following
    # are their exact closed forms evaluated at the strict lower bound log(t).
    alias_upper = q * (1 + t * t) * z / (1 - z) ** 2 + (1 - t * t) * z / (1 - z)
    midpoint_upper = q * t * z / (1 - z) ** 2
    kappa_lower = 1 - alias_upper - 4 * midpoint_upper - F(22, 7) / (q * (1 - 1 / t) ** 2)
    check("nonnegative alias bound", alias_upper > 0)
    check("kappa strictly positive", kappa_lower > 0)
    sin_radius_upper = 2 * t / (kappa_lower * (t ** q - 1))
    check("sin-radius bound in (0,1)", 0 < sin_radius_upper < 1)
    # arcsin(u) <= u/(1-u), 0<=u<1, supplies a rational angle bound.
    angle_upper = sin_radius_upper / (1 - sin_radius_upper)
    decimal_rational_upper = F(7656, 10 ** 13)
    check("angle strictly below 7.656e-10 radians", angle_upper < decimal_rational_upper)
    check("31 uncertainty bits insufficient", F(3, 2 ** 31) > angle_upper)

    # Independently reproduce the parent finite count as a retained obligation.
    parent_count_lower = (t ** 19 - 1 / t) / 3892
    check("parent integer count at least 1005815", parent_count_lower > 1005814)
    count_ceiling = (parent_count_lower.numerator + parent_count_lower.denominator - 1) // parent_count_lower.denominator
    check("exact parent rational ceiling", count_ceiling == 1005815)

    return {
        "schema": "josephson-calibration-rational-certificate-v1",
        "parameters": {"S_over_theta": 20, "PhiBar_M_over_theta": 1,
                       "nu": "1/20", "delta": "1/20", "q": q},
        "contract": "Every static independent offset vector in [-epsilon,epsilon]^L must have forward peak >= M and reverse peak <= delta*M.",
        "rho_exponential_strict_lower": serialized(t),
        "alias_sum_upper": serialized(alias_upper),
        "midpoint_sum_upper": serialized(midpoint_upper),
        "kappa_strict_lower": serialized(kappa_lower),
        "sin_epsilon_strict_upper": serialized(sin_radius_upper),
        "epsilon_radians_strict_upper": serialized(angle_upper),
        "epsilon_radians_readable_strict_upper": "0.0000000007656",
        "uncertainty_radius_pi_times_2_minus_b_bits_necessary": 32,
        "32_bits_sufficient_claimed": False,
        "retained_parent_minimum_modules": count_ceiling,
        "retained_parent_minimum_junctions": 2 * count_ceiling,
        "decisive_arithmetic": "Python fractions.Fraction",
        "checked_assertions": len(checks), "checks": checks,
        "scope": "Finite inequalities only; the all-design continuum theorem uses the written Fourier/erosion proof. No stochastic noise, switching lifetime, or hardware control energy is inferred."
    }


if __name__ == "__main__":
    result = certificate()
    output = Path(__file__).resolve().parent / "calibration_exact_certificate.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: result[key] for key in ["checked_assertions", "epsilon_radians_readable_strict_upper", "uncertainty_radius_pi_times_2_minus_b_bits_necessary", "retained_parent_minimum_modules"]}, indent=2))
