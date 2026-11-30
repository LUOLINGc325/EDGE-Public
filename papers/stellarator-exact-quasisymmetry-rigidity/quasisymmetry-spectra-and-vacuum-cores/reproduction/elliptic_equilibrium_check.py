"""Check the elliptic-axis parameters and selected numerical return maps."""

from fractions import Fraction
from math import asin, atan, cos, cosh, pi, sin, sinh, sqrt


def require(condition, message):
    if not condition:
        raise ValueError(message)


def ellipse_parameters():
    center = Fraction(5, 4)
    epsilon = Fraction(9, 16)
    short_axis = Fraction(1)
    long_axis = Fraction(5, 4)
    h = short_axis**2 + long_axis**2
    require(h**2 == 4 * center**2 + epsilon**2 and epsilon * h < 2,
            "The strength monotonicity condition failed")
    require((1 / (2 * short_axis) - 1 / (2 * long_axis)) / 2 == Fraction(1, 20),
            "The half-range changed")
    shear_ratio = (32 * center**2 - 4 * epsilon**2) / h**4
    require(shear_ratio == Fraction(3193856, 2825761) and shear_ratio > 1,
            "The strict shear inequality failed")
    print("Axis strength half-range 1/20. Near-axis logarithmic shear is negative.")


def simpson(fun, left, right, n=256):
    step = (right-left)/n
    total = fun(left)+fun(right)
    for j in range(1, n):
        total += (4 if j % 2 else 2)*fun(left+j*step)
    return total*step/3


def return_map_test():
    # Integrate the original field-line equation (54) and compare with its flux periods.
    epsilon, center = 9/16, 5/4
    turn = 2*pi
    def average(fun):
        return simpson(fun, 0, turn)/turn
    def shape(sigma):
        return sqrt(4*sigma*sigma+epsilon*epsilon)
    for k in (0.08, 0.23):
        def toroidal_weight(angle):
            y = k*sin(angle)
            shift = atan(k*cos(angle)/sqrt(1-k*k))
            return 1/(shape(center+shift)*sqrt(1-y*y))
        numerator = average(lambda z: 1/sqrt(cosh(epsilon*sin(2*z)/2)**2-k*k))
        denominator = average(toroidal_weight)
        expected = numerator/denominator
        def slope(z, angle):
            nu = epsilon*sin(2*z)/2
            ch = cosh(nu)
            y, x = k*sin(angle), -k*cos(angle)
            root = sqrt(1-y*y)
            sigma = center + atan(sinh(nu)*y/(ch*root))-asin(x/sqrt(ch*ch-y*y))
            return (shape(sigma)+epsilon*cos(2*z))*root/sqrt(ch*ch-k*k)
        for start in (0.0, 0.7):
            steps=512
            dt=turn/steps
            angle=start
            for j in range(steps):
                z=j*dt
                a=slope(z,angle)
                b=slope(z+dt/2,angle+dt*a/2)
                c=slope(z+dt/2,angle+dt*b/2)
                d=slope(z+dt,angle+dt*c)
                angle += dt*(a+2*b+2*c+d)/6
            actual=simpson(toroidal_weight,start,angle,1024)/(turn*denominator)
            require(abs(actual-expected)<2e-8, "field-line return map")
            print("k=%.2f start=%.1f iota=%.10f return residual=%.3g"
                  % (k,start,expected,abs(actual-expected)))


if __name__ == "__main__":
    ellipse_parameters()
    return_map_test()
