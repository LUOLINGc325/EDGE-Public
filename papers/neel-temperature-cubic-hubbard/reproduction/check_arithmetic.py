"""Four finite arithmetic checks for the manuscript; not a proof replay."""

from fractions import Fraction as F


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)
    print(f"{label}: PASS")


low = (F("0.0048") - F("0.0001")) / F("1.25")
check(low == F("0.00376") and 3 * low == F("0.01128")
      and 3 * low > F("0.0112"), "S11")

exponent = 2 / F("0.8") - 2 * F("0.98")
check(exponent == F("0.54") and exponent < F("0.57"), "P")

check(F(144, 288) == F(1, 2) < 1, "H")

e = F("0.74")
upper_1, upper_2 = F("0.1309"), F("0.00058")
check(upper_1**2 > 5*e/216 and upper_2**2 > F("0.000001")/3
      and e/9 - upper_1/2 - upper_2 > F("0.016"), "HS5")
