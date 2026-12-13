#!/usr/bin/env python3
"""Reproduce the numerical examples with Python 3, NumPy and SciPy.

Run python3 check.py to print the tables. No random sampling is used.
The target is fixed throughout a run. In the clock examples only, reset
positions (including the initial position) are independent uniform draws.
The Brownian motion on the line has variance 2 D t. Only failures cost tau.
"""
from math import erfc, exp, expm1, pi, sqrt
import numpy as np
from scipy.integrate import quad

ROOT_PI = sqrt(pi)
ETA = 0.1


def integral(f, a, b, **options):
    value, error = quad(f, a, b, epsabs=2e-12, epsrel=2e-12, **options)
    if error > 1e-10 * max(1., abs(value)):
        raise ArithmeticError("Quadrature tolerance exceeded")
    return value


def side(length, s):
    """Integrals over starting distances 0..length for s = sqrt(D tau).

    p integrates the hitting CDF erfc(d/(2s)) at time tau.
    a integrates its time average over [0,tau]. Thus tau*(1-a_total)
    is the mean duration of the search up to the earlier of hit and timeout.
    """
    y = length / (2*s)
    c, z = erfc(y), -expm1(-y*y)
    p = 2*s*(y*c + z/ROOT_PI)
    a = 2*s*((y + 2*y**3/3)*c + 2*(z - y*y*exp(-y*y))/(3*ROOT_PI))
    return p, a


def clocks(tau, D):
    """Uniform target averages of MFPT / sqrt(tau/D) at clock mean tau."""
    s = sqrt(D*tau)

    def fixed(x):
        pl, al = side(x, s)
        pr, ar = side(1-x, s)
        p, a = pl+pr, al+ar
        return s*((1-a)+(1-p))/p

    def exponential(x):
        # At distance d the Laplace transform of the hitting time is exp(-d/s).
        # The mean actual duration is tau*(1-p), before the failure charge.
        p = -s*(expm1(-x/s)+expm1(-(1-x)/s))
        return 2*s*(1-p)/p

    # Split the boundary layer explicitly to retain accuracy at small tau.
    knots = [k*s for k in (1, 4, 12, 32) if k*s < 0.5]
    return tuple(2*integral(f, 0., 0.5, points=knots) for f in (fixed, exponential))


def check_hits():
    """Cross-check closed forms by direct integration of the hitting CDF."""
    s = 0.2
    for length in (0.01, 0.2, 0.75):
        p, a = side(length, s)

        def cdf(t):
            return integral(lambda d: erfc(d/(2*s*sqrt(t))), 0., length)

        np.testing.assert_allclose((p, a), (cdf(1.), integral(cdf, 0., 1.)),
                                   rtol=2e-10, atol=1e-12)
        d = length
        transform = integral(lambda t: exp(-t)*erfc(d/(2*s*sqrt(t))), 0., np.inf)
        np.testing.assert_allclose(transform, exp(-d/s), rtol=1e-10)


def check_grid():
    """Reconstruct the expected cycle count from first-cycle conditioning.

    From a grid point, the maximum advance M before drawdown has mean b
    and exponential law. For x = n*h + r, failures with M in [k*h,(k+1)*h)
    leave distance (n-k)*h + r. The last failure bin ends at x.
    """
    h_over_b = ETA/sqrt(2)
    q = exp(-h_over_b)
    for r_over_h in (0., 0.2, 0.9):
        u = exp(-r_over_h*h_over_b)
        counts = [1/u if r_over_h else 0.]
        for n in range(1, 81):
            remainder = sum((1-q)*q**k*counts[n-k] for k in range(1, n))
            remainder += q**n*(1-u)*counts[0]
            # A zero advance has probability 1-q and leaves the same state.
            counts.append((1 + remainder)/q)
            np.testing.assert_allclose(counts[-1], 1/u + n*(1-q)/q, rtol=5e-13)


def grid(tau, D):
    """Uniform target on [0,1], first start at zero, reset to rounded maximum.

    E N(n*h+r) = exp(r/b) + n*expm1(h/b) for x>0. Integrate cell by cell.
    Charging all N cycles in full gives 2*tau*E N by Wald's identity.
    At the first hit, the drawdown is zero. By the strong Markov property
    the expected unused time is tau and the last fee tau is also waived.
    """
    s = sqrt(D*tau)
    b, h = sqrt(2)*s, ETA*s
    m = int(1/h)
    tail = 1-m*h
    jump = expm1(h/b)
    count = m*b*jump + h*m*(m-1)*jump/2
    count += b*expm1(tail/b) + tail*m*jump
    return 2*s*(count-1), 2*s*count


def main():
    check_hits()
    check_grid()
    print("Uniform fixed target on [0,1], D = 1, h = 0.1 sqrt(D tau)")
    print("All four means are divided by sqrt(tau/D).")
    print("tau         fixed clock  exponential  grid actual  full cycles")
    for k in (2, 3, 4, 6, 8, 10, 12):
        tau = 10.**(-k)
        row = (*clocks(tau, 1.), *grid(tau, 1.))
        print(f"{tau:.0e}      " + "  ".join(f"{v:.9f}" for v in row))
    g = expm1(ETA/sqrt(2))/ETA
    limits = (ROOT_PI/2, 1., g, g)
    np.testing.assert_allclose(row, limits, rtol=0., atol=2.1e-6)
    print("limit      " + "  ".join(f"{v:.9f}" for v in limits))
    coarse = 1/(sqrt(2)-ETA)
    if not g < coarse < ROOT_PI/2:
        raise ArithmeticError("Coefficient comparison failed")
    print(f"Coarse grid coefficient bound = {coarse:.9f}")


if __name__ == "__main__":
    main()
