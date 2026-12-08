#!/usr/bin/env python3
"""Exact rational arithmetic certificate for a finite module-count exclusion.

Parameters: theta=kBT, S/theta=20, PhiBar*M/theta=1,
worst-phase internal circular dispersion nu=1/20,
reverse/forward ratio delta=1/20, quadrature q=20.
No SciPy, floating-point inequality, or Bessel-tail truncation is used in assertions.
"""
from fractions import Fraction as F
from math import factorial
import json


def bessel_i_bounds(z, n_terms=40):
    """Bounds from positive I0/I1 power series and a geometric tail."""
    x = z*z/4
    lo0 = sum(x**m/F(factorial(m)**2) for m in range(n_terms+1))
    lo1 = (z/2)*sum(x**m/F(factorial(m)*factorial(m+1))
                    for m in range(n_terms+1))
    next0 = x**(n_terms+1)/F(factorial(n_terms+1)**2)
    next1 = (z/2)*x**(n_terms+1)/F(
        factorial(n_terms+1)*factorial(n_terms+2))
    ratio0 = x/F((n_terms+2)**2)
    ratio1 = x/F((n_terms+2)*(n_terms+3))
    assert 0 < ratio0 < 1 and 0 < ratio1 < 1
    return lo0, lo0+next0/(1-ratio0), lo1, lo1+next1/(1-ratio1)


# A=I1/I0 strictly increases. These enclose d_*/theta.
d_lo = F(1027,100)
d_hi = F(11)
l0,u0,l1,u1 = bessel_i_bounds(d_lo)
assert 20*u1 < 19*l0
l0_hi,u0_hi,l1_hi,u1_hi = bessel_i_bounds(d_hi)
assert 20*l1_hi > 19*u0_hi
assert d_hi < 20

# Certify j_{0,1}>2.4048. The odd-order alternating partial sum
# underestimates J0 at j_lo. Moreover J1(x)>=(x/2)(1-x^2/8)>0
# for 0<x<=j_lo, so J0 is decreasing throughout this interval.
j_lo = F(1503,625)
v = j_lo*j_lo/4
j0_lower = sum((-1)**m*v**m/F(factorial(m)**2) for m in range(16))
assert j0_lower > 0 and j_lo*j_lo < 8
assert v/F(16**2) < 1  # alternating tail decreases

# cosh(rho_*) is increasing in both d_* and j_{0,1}.
C_lower = (400+d_lo*d_lo+2*j_lo*j_lo)/(400-d_lo*d_lo)
t_lo = F(1599,500)  # 3.198 < exp(rho_*)
assert (t_lo+1/t_lo)/2 < C_lower

# b_*/theta < (20-10.27)/2=973/200. The closed lower bound is
# L >= (1/b_*)*(1/20)*(t_*^19-t_*^-1)/(2*20)
#    > (t_lo^19-t_lo^-1)/3892.
count_lower = (t_lo**19-1/t_lo)/3892
assert count_lower > 1_000_000
ceil_lower = count_lower.numerator // count_lower.denominator + 1
assert ceil_lower == 1_005_815

print(json.dumps({
    "all_assertions_exact_rational": True,
    "S_over_theta": 20,
    "PhiBar_M_over_theta": 1,
    "nu": "1/20",
    "delta": "1/20",
    "eta": "19/21",
    "dstar_over_theta_open_interval": ["10.27","11"],
    "first_J0_zero_strict_lower": "2.4048",
    "exp_rho_strict_lower": "3.198",
    "module_count_at_least": ceil_lower,
    "junction_count_at_least": 2*ceil_lower,
    "decimal_display_only_count_lower": float(count_lower),
    "scope": "phase-biased classical two-junction modules; phase-control hardware excluded"
}, indent=2))

