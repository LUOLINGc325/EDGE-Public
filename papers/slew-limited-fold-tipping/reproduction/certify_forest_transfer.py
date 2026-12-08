"""Exact rational certificate for the published forest model comparison.

No floating-point operations, numerical ODE solutions, or quadrature are used.
The temperature-kernel certificate is separate.  This program verifies the
forest part conditional on N <= 7/50 and T >= 1737/50 on a 60-year interval.
All temperatures are degrees Celsius and all times are years.
"""

from fractions import Fraction as F
from math import comb
from pathlib import Path
import json


def per_capita(v, temperature):
    return (2 - (temperature - 23 - 5 * v) ** 2 / 50) * (1 - v) - F(1, 5)


def fold_polynomial(w):
    return 100 * w**4 - 10 * w**3 - 1


def fold_temperature_from_w(w):
    return 28 + 1 / w**2 - 5 * w


def bernstein_coefficients(polynomial, left, right):
    """Power polynomial -> degree-preserving Bernstein basis on [left,right]."""
    degree = len(polynomial) - 1
    width = right - left
    shifted_power = [
        width**j
        * sum(
            polynomial[i] * comb(i, j) * left ** (i - j)
            for i in range(j, degree + 1)
        )
        for j in range(degree + 1)
    ]
    return [
        sum(
            shifted_power[j] * F(comb(k, j), comb(degree, j))
            for j in range(k + 1)
        )
        for k in range(degree + 1)
    ]


def rational_text(x):
    return str(x.numerator) + "/" + str(x.denominator)


T0, M, safe_M = F(33), F(169, 100), F(149, 100)
negative_mass_bound = F(7, 50)
positive_mass_bound = 1 + negative_mass_bound
T_hot, T_floor, bare_threshold = F(1737, 50), F(819, 25), F(1, 25)
barrier = F(33, 50)

# The polynomial has exactly one positive root: its derivative is
# 10*w^2*(40*w-3), it starts negative and decreases up to 3/40,
# and then increases strictly to infinity.  These are rational isolators.
w_left, w_right = F(3445276104630, 10**13), F(3445276104631, 10**13)
assert fold_polynomial(w_left) < 0 < fold_polynomial(w_right)
fold_T_lower, fold_T_upper = F(3470201328, 10**8), F(3470201329, 10**8)
assert fold_T_lower < fold_temperature_from_w(w_right)
assert fold_temperature_from_w(w_left) < fold_T_upper
assert T0 + M < fold_T_lower < T_hot

# The initial forest equilibrium is in (0.85,0.86); its stability and
# uniqueness on this interval follow from the analytical branch argument.
assert per_capita(F(17, 20), T0) > 0
assert per_capita(F(43, 50), T0) < 0
assert F(17, 20) > barrier

T_dc_max = T0 + M
T_memory_safe_max = T0 + safe_M * positive_mass_bound
dc_barrier_margin = per_capita(barrier, T_dc_max)
memory_safe_barrier_margin = per_capita(barrier, T_memory_safe_max)
assert dc_barrier_margin == F(33343, 25000000) > 0
assert memory_safe_barrier_margin == F(21995167, 62500000000) > 0

# The global temperature floor is independent of waits, pulse count and tail.
global_T_lower = T0 - M * negative_mass_bound
assert global_T_lower > T_floor > 28
local_deviation_lower = T_floor + 5 * (1 - bare_threshold) - 28
assert local_deviation_lower == F(239, 25)
growth_coefficient_upper = 2 - local_deviation_lower**2 / 50
assert 0 < growth_coefficient_upper < F(1, 5)
decay_rate = F(1, 5) - growth_coefficient_upper
assert decay_rate == F(871, 31250)

# At the hot temperature, g(v)=-v*h(v,T_hot) is this exact quartic.
g = [F(0), F(119569, 125000), F(-388069, 125000), F(356, 125), F(-1, 2)]
a = T_hot - 23
derived_g = [F(0), a*a/50-F(9, 5), -(a/5-2+a*a/50), F(1, 2)+a/5, F(-1, 2)]
assert g == derived_g

# If b_0,...,b_4 are Bernstein coefficients, min b_k <= g <= max b_k.
# Thus each positive lower bound m_i gives integral(1/g) <= width/m_i.
# Round each such upper bound UP to an integer microyear before summing;
# this keeps the final certificate small without rounding any bound down.
bins = 5000
width = (1 - bare_threshold) / bins
microyears = 10**6
sum_rounded_upper = 0
smallest_lower = None
smallest_lower_bin = None
for i in range(bins):
    left = bare_threshold + i * width
    right = left + width
    lower = min(bernstein_coefficients(g, left, right))
    assert lower > 0
    if smallest_lower is None or lower < smallest_lower:
        smallest_lower, smallest_lower_bin = lower, i
    time_upper = width / lower
    rounded_up = (time_upper.numerator * microyears + time_upper.denominator - 1) // time_upper.denominator
    assert F(rounded_up, microyears) >= time_upper
    sum_rounded_upper += rounded_up

travel_time_upper = F(sum_rounded_upper, microyears)
assert travel_time_upper == F(6609497, 125000)
assert travel_time_upper < 53 < 60

knots = [0, 20, 1541, 1561, 1685, 1705, 2100, 2120]
levels = [F(0), M, M, F(0), F(0), M, M, F(0)]
slopes = [(b-a)/F(t-s) for s,t,a,b in zip(knots[:-1], knots[1:], levels[:-1], levels[1:])]
slew = M/20
assert all(abs(s) <= slew for s in slopes)
dose = sum((b+a)*F(t-s, 2) for s,t,a,b in zip(knots[:-1], knots[1:], levels[:-1], levels[1:]))
assert slew == F(169, 2000)
assert dose == F(82641, 25)

result = {
    "certificate_kind": "exact rational arithmetic; no floating-point ODE or quadrature",
    "scope": "forest comparison, conditional on separately certified temperature-kernel bounds",
    "required_kernel_bounds": {
        "total_mass": "1/1",
        "negative_mass_upper": rational_text(negative_mass_bound),
        "temperature_lower_on_1970_to_2030": rational_text(T_hot),
    },
    "baseline_temperature": rational_text(T0),
    "input_cap": rational_text(M),
    "input_slew_cap": rational_text(slew),
    "input_total_dose": rational_text(dose),
    "fold_w_isolator": [rational_text(w_left), rational_text(w_right)],
    "fold_temperature_isolator": [rational_text(fold_T_lower), rational_text(fold_T_upper)],
    "initial_stable_forest_isolator": ["17/20", "43/50"],
    "dc_barrier": rational_text(barrier),
    "dc_barrier_per_capita_margin": rational_text(dc_barrier_margin),
    "all_history_memory_safe_cap": rational_text(safe_M),
    "memory_safe_barrier_per_capita_margin": rational_text(memory_safe_barrier_margin),
    "global_temperature_lower": rational_text(global_T_lower),
    "rounded_down_temperature_floor": rational_text(T_floor),
    "bare_basin_threshold": rational_text(bare_threshold),
    "bare_basin_decay_rate": rational_text(decay_rate),
    "hot_drift_coefficients_ascending": [rational_text(x) for x in g],
    "travel_time_partition_bins": bins,
    "travel_time_partition_width": rational_text(width),
    "per_bin_time_rounding_quantum": "1/1000000",
    "smallest_bernstein_lower_bound": rational_text(smallest_lower),
    "smallest_bernstein_lower_bound_bin": smallest_lower_bin,
    "travel_time_upper": rational_text(travel_time_upper),
    "travel_time_upper_decimal_exact": "52.875976",
    "latest_bare_basin_entry_time": rational_text(F(1970)+travel_time_upper),
    "all_assertions_passed": True,
}

out = Path(__file__).resolve().parent / "forest_transfer_certificate.json"
out.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
