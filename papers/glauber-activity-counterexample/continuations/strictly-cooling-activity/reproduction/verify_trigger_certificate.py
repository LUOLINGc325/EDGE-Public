"""Exact finite cold-trigger certificate; Python standard library only.

This proves the stated finite rational inequalities. It is not a universal
proof checker or a Lean compilation. The analytic dynamical bridge is in the
companion derivation.
"""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parent
M, K = 200, 101
ELL = M // 4
N = 100 * K * M
TOTAL = N + K * (M + 1) + 2


def integrated_binomial_cdf(z):
    """Equation (10), evaluated exactly for q=1/2."""
    answer = 1 - z
    for h in range(ELL, M + 1):
        c = Q((-1) ** (h - ELL + 1) * comb(M, h)
              * comb(h - 1, ELL - 1), 2 ** h)
        answer += c * (z - z ** h) / (h - 1)
    return answer


def phase_type_cdf(z):
    """Independent pure-death/hub recurrence, without binomial expansion.

    Conditional on j initial negative drivers, death rates are j,j-1,...,ell,
    followed by the hub rate 1. If j<=ell-1 only the rate-1 hub remains.
    Coefficients encode the survival function as sum c_r exp(-r*t).
    """
    threshold = ELL - 1
    coefficients = {1: Q(1)}
    survival = Q(0)
    for j in range(M + 1):
        if j > threshold:
            coefficients = {r: Q(j, j-r) * c
                            for r, c in coefficients.items()}
            coefficients[j] = 1 - sum(coefficients.values(), Q(0))
        conditional = sum((c * z ** r for r, c in coefficients.items()), Q(0))
        assert 0 < conditional <= 1
        survival += Q(comb(M, j), 2 ** M) * conditional
    return 1 - survival


def median_cdf(p):
    return sum((Q(comb(K, j)) * p ** j * (1-p) ** (K-j)
                for j in range(K//2+1, K+1)), Q(0))


def description(q):
    scale = 10 ** 12
    floor = (q.numerator * scale) // q.denominator
    lo, hi = Q(floor, scale), Q(floor+1, scale)
    assert lo <= q < hi
    exact_text = f"{q.numerator}/{q.denominator}"
    return {
        "lower_rational": f"{lo.numerator}/{lo.denominator}",
        "upper_rational": f"{hi.numerator}/{hi.denominator}",
        "denominator_bit_length": q.denominator.bit_length(),
        "exact_fraction_sha256": hashlib.sha256(exact_text.encode()).hexdigest(),
        "decimal_for_orientation_only": float(q),
    }


def main():
    # Python's large-integer string limit is only an output guard, not arithmetic.
    import sys
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    zlo, zhi = Q(1, 3), Q(1, 5)
    flo, fhi = integrated_binomial_cdf(zlo), integrated_binomial_cdf(zhi)
    assert flo == phase_type_cdf(zlo)
    assert fhi == phase_type_cdf(zhi)
    assert 0 < flo < Q(1, 2) < fhi < 1
    mlo, mhi = median_cdf(flo), median_cdf(fhi)
    follower_lower = Q(3, 5) * (mhi-mlo)
    total_lower = Q(N, TOTAL) * follower_lower
    assert total_lower > Q(23, 40)

    # Rigorous rational majorants from warm_start_parameter_audit.md.
    # The elementary series proves e>19/7, so exp(-j)<(7/19)^j.
    assert sum((Q(1, 1) / __import__('math').factorial(j) for j in range(7)), Q(0)) > Q(19, 7)
    em = Q(7, 19)
    # Elementary Chernoff/Markov tail bound used for the entire warm path.
    assert Q(10001, 5000) ** M / Q(3 ** 146) < em ** 21
    # Gibbs hub odds: log cosh x <= x^2/2, and x < 201/1000.
    assert -Q(2005, 100) + Q(M, 2) * Q(201, 1000) ** 2 < -16
    rho = em ** 16
    gibbs_initial = K*rho/(1-K*rho) + em**40
    warm_driver_path = K*(1+M*30) * em**21
    warm_followers = N*(em**30+em**40)
    warm_hubs_and_references = (K+2)*30*em**40
    fair_driver_comparison = Q(K*M*20, 2*10**20)
    warm_error = (gibbs_initial + warm_driver_path + warm_followers
                  + warm_hubs_and_references + fair_driver_comparison)
    cold_error = (2*TOTAL+1)*em**200
    assert warm_error < Q(1, 2000)
    assert cold_error < Q(1, 2000)
    finite_temperature_lower = total_lower-warm_error-cold_error
    assert finite_temperature_lower > Q(57, 100)
    data = {
        "schema": "ising-median-trigger-exact-certificate-v1",
        "parameters": {"drivers_per_hub": M, "hubs": K, "followers": N,
                       "total_spins": TOTAL, "negative_driver_threshold": ELL-1},
        "exact_methods_agree": True,
        "clock_time_lower": "log(3)", "clock_time_test": "log(5)",
        "hub_flip_cdf_lower_time": description(flo),
        "hub_flip_cdf_test_time": description(fhi),
        "median_cdf_lower_time": description(mlo),
        "median_cdf_test_time": description(mhi),
        "follower_activity_lower_bound": description(follower_lower),
        "total_ideal_activity_lower_bound": description(total_lower),
        "warm_error_upper_bound": description(warm_error),
        "cold_error_upper_bound": description(cold_error),
        "finite_temperature_activity_lower_bound": description(finite_temperature_lower),
        "certified_inequalities": ["ideal_total > 23/40", "warm_error < 1/2000",
                                   "cold_error < 1/2000", "finite_temperature_total > 57/100"],
        "scope": "Exact rational finite certificate plus explicitly identified analytic premises; not a Lean proof or a computed discrete-step witness.",
    }
    (ROOT / "trigger_certificate.json").write_text(json.dumps(data, indent=2)+"\n")
    print(json.dumps({"passed": True, "total_spins": TOTAL,
                      "ideal_lower": float(total_lower), "warm_error": float(warm_error),
                      "finite_temperature_lower": float(finite_temperature_lower)}, indent=2))


if __name__ == "__main__":
    main()
