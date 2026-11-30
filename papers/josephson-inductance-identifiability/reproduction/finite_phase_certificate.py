"""Exact rational check of one finite-phase concavity witness.

The three z coordinates, currents, and noise budget are exact rationals.
Alternating Taylor bounds independently place the sine-plus-inductance model
with intrinsic amplitude A=1 and b=1/2 inside those measurement intervals.
No floating point value is used to decide any assertion.
"""

from fractions import Fraction as F
from math import factorial
from decimal import Decimal, localcontext


def trig_bounds(x, cosine=False, n=18):
    assert 0 <= x <= 1
    offset = 0 if cosine else 1
    total = sum(((-1) ** k * x ** (2*k + offset) / factorial(2*k + offset)
                 for k in range(n+1)), F(0))
    following = total + (-1) ** (n+1) * x ** (2*(n+1)+offset) / factorial(2*(n+1)+offset)
    return min(total, following), max(total, following)


def phase_bracket(z, iterations=120):
    # phi in (0,1), cos(phi)=1-2z; the lower cosine bound at 1
    # lies below the smallest target used in this certificate.
    target = 1-2*z
    assert trig_bounds(F(1), cosine=True)[1] < target < 1
    lo, hi = F(0), F(1)
    for _ in range(iterations):
        mid = (lo+hi)/2
        c_lo, c_hi = trig_bounds(mid, cosine=True)
        if c_lo > target:
            lo = mid
        elif c_hi < target:
            hi = mid
        else:
            break
    return lo, hi


def model_current_bracket(z, b=F(1,2), iterations=120):
    phi_lo, phi_hi = phase_bracket(z)
    lo, hi = F(0), F(1)
    # theta+b sin(theta) is strictly increasing on [0,1].
    for _ in range(iterations):
        mid = (lo+hi)/2
        s_lo, s_hi = trig_bounds(mid)
        if mid+b*s_hi < phi_lo:
            lo = mid
        elif mid+b*s_lo > phi_hi:
            hi = mid
        else:
            break
    return trig_bounds(lo)[0], trig_bounds(hi)[1]


def decimal(value, digits=40):
    with localcontext() as context:
        context.prec = digits
        return str(Decimal(value.numerator)/Decimal(value.denominator))


def main():
    z = [F(1,100), F(2,100), F(3,100)]
    observed = [F(133291309816,10**12), F(188440436809,10**12), F(230712432649,10**12)]
    error = F(1,10**7)
    w_low, w_high = [], []
    for zz, current in zip(z, observed):
        true_lo, true_hi = model_current_bracket(zz)
        assert current-error < true_lo <= true_hi < current+error
        assert true_hi-true_lo < F(1,10**30)
        assert current > error
        numerator = 4*zz*(1-zz)
        w_low.append(numerator/(current+error)**2)
        w_high.append(numerator/(current-error)**2)
        print('z:', str(zz), 'model current:', decimal(true_lo), decimal(true_hi))
    # The interpolation weights are exactly 1/2 and 1/2.
    margin = (w_low[0]+w_low[2])/2-w_high[1]
    assert margin > F(1,10**5)
    print('exact-rational lower margin exceeds 1/100000:', True)
    print('lower margin (decimal display only):', decimal(margin))
    print('All assertions passed; no Lean validation was performed.')


if __name__ == '__main__':
    main()
