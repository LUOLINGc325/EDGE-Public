#!/usr/bin/env python3
"""Exact finite certificate for all finite beta order kernels.

The infinite n tails use the analytic Anderson--Samuels plus Barbour--Hall
bound, proved in research/line_b_finite_rank_transfer.md:
    E f*(T_kn) >= E f*(Gamma(k, k)) - (253/1000) k/n.
Small n also use the already proved global quadratic minorant.
The remaining finite pairs use a lower step function with rational heights
and exact integer beta-CDF numerators. No floating-point proof decisions.
Ranks 1 and 2 are analytic; rank 3 has eight additional finite checks.
The global quadratic minorant covers all ranks at least 27.
"""
import contextlib
import io
import json
from fractions import Fraction as F
from math import comb

with contextlib.redirect_stdout(io.StringIO()):
    import line_a_all_rank_certificate as z

p = z.p
I = p.I
th, a, V, H, c = z.th, z.a, z.V, z.H, z.c
D = (1 - 2*th*p.exp(-1) - 7*(1-th)*p.exp(-2))/V
D_upper = F(253, 1000)
assert 0 < D.lo <= D.hi < D_upper
assert a.lo > F(17, 24)
assert c.lo > 1
assert c.lo-F(1, 27) > 1

# Grid t_j=j/128, 0 <= j <=512. The lower step is zero beyond 4.
# Integer heights have a common denominator so every expectation is an
# exact ratio of two integers with a modest common denominator.
mesh = 128
end = 4
height_denominator = 10**9
heights = []
for j in range(1, mesh*end+1):
    t = F(j, mesh)
    if t <= a.lo:
        lower = H.lo
    elif t >= a.hi:
        lower = (p.y(th, I(t))/V).lo
    else:
        lower = min(H.lo, (p.y(th, I(t))/V).lo)
    scaled = lower*height_denominator
    height = scaled.numerator//scaled.denominator
    assert height >= 0
    heights.append(height)


def step_expectation(k, n):
    """Lower E f*(n/k U_(k:n)) using exact binomial-CDF numerators."""
    base = n*mesh
    denominator = base**n
    previous = 0
    numerator = 0
    binomial_coefficients = [comb(n, i) for i in range(k)]
    for j, height in enumerate(heights, start=1):
        successes = k*j
        if successes >= base:
            current = denominator
        else:
            failures = base-successes
            # F_T(j/mesh) = 1-P(Bin(n,k*j/(n*mesh)) <= k-1).
            lower_tail_numerator = sum(
                binomial_coefficients[i]*successes**i*failures**(n-i)
                for i in range(k)
            )
            current = denominator-lower_tail_numerator
        assert previous <= current <= denominator
        numerator += height*(current-previous)
        previous = current
        if current == denominator:
            break
    denominator *= height_denominator
    assert numerator > denominator, (k, n)
    return F(numerator, denominator)


def readable_lower(x, denominator=10**6):
    scaled = x*denominator
    return str(F(scaled.numerator//scaled.denominator, denominator))


rows = []
all_finite_lowers = []
rank_three_rows = []
for n in range(3, 16):
    mean = F(n, n+1)
    mse = (F(n*n, 3)-n+2)/((n+1)*(n+2))
    lower = c.lo*(2-mean)-mse
    method = "global_quadratic_minorant"
    if lower <= 1:
        lower = step_expectation(3, n)
        all_finite_lowers.append(lower)
        method = "exact_integer_step_integral"
    rank_three_rows.append({
        "n": n,
        "method": method,
        "expectation_rational_lower": readable_lower(lower),
    })
assert [
    r["n"] for r in rank_three_rows
    if r["method"] == "exact_integer_step_integral"
] == list(range(8, 16))

for k in range(4, 27):
    gamma = z.expectation(k)
    assert gamma.lo > 1
    ratio = D_upper*k/(gamma.lo-1)
    first_large_n = ratio.numerator//ratio.denominator+1
    assert gamma.lo-D_upper*F(k, first_large_n) > 1
    quadratic_n = []
    checked_n = []
    finite_lowers = []
    for n in range(k, first_large_n):
        mean = F(n, n+1)
        mse = (F(n*n, k)-n+2)/((n+1)*(n+2))
        lower = c.lo*(2-mean)-mse
        if lower > 1:
            quadratic_n.append(n)
        else:
            lower = step_expectation(k, n)
            checked_n.append(n)
            finite_lowers.append(lower)
            all_finite_lowers.append(lower)
    assert len(quadratic_n)+len(checked_n) == first_large_n-k
    rows.append({
        "rank": k,
        "gamma_expectation_lower_readable": readable_lower(gamma.lo),
        "all_n_at_least_this_are_covered_analytically": first_large_n,
        "quadratic_covered_n": quadratic_n,
        "exact_step_checked_n": checked_n,
        "step_expectation_minimum_rational_lower": (
            readable_lower(min(finite_lowers)) if finite_lowers else None
        ),
        "all_integer_n_at_least_k_covered": True,
    })

print(json.dumps({
    "kind": "exact_finite_beta_rank_transfer_certificate",
    "status": "all_exact_assertions_passed",
    "scope": "every pair of integers n>=k>=1; finite certificate plus analytic partition",
    "analytic_inputs": [
        "pair optimizer parameter enclosure from line_a_pair_phase_certificate.py",
        "global quadratic minorant from line_a_all_rank_supplement.md",
        "Anderson--Samuels binomial--Poisson CDF sign theorem",
        "Barbour--Hall binomial--Poisson total variation bound",
        "layer-cake integration giving expectation loss at most D*k/n",
    ],
    "D_interval_decimal_for_readability": p.show(D),
    "D_strict_rational_upper": str(D_upper),
    "grid_mesh": "1/128",
    "grid_endpoint": "4",
    "rational_height_denominator": height_denominator,
    "finite_pairs_checked": len(all_finite_lowers),
    "finite_pair_minimum_expectation_rational_lower": readable_lower(min(all_finite_lowers)),
    "rank_one": "all n>=1 by direct exponential-versus-minimum CDF comparison",
    "rank_two": "n=2 by support T<=1; n>=3 by Anderson--Samuels and a>2/3",
    "rank_three_large_n": "all n>=16 by Anderson--Samuels and a>17/24",
    "rank_three_small_n": rank_three_rows,
    "all_ranks_at_least_27": "global quadratic minorant and exact beta moments",
    "rows": rows,
    "floating_point_proof_decisions": False,
    "external_formal_proof": False,
}, indent=2))
