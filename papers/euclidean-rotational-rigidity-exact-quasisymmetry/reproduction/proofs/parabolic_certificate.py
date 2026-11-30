"""Exact curvature compatibility for both nilpotent directions of a magnetic axis.

Uses the moving-frame disk polynomials from characteristic_certificate.
The upper-entry calculation has w²=z−1. The lower-entry calculation keeps
w polynomial and uses one dual variable for the first variation of torsion.
"""
from characteristic_certificate import (
    A, C, Series, a, b, cross, cross_term, d, derivative, e, f, g,
    inverse_A, inverse_n, inverse_z, k, monomial, n, one, p, quartic,
    reduced, scalar, u, unit_tangent, v, w, z, zero,
)


def velocity(embedding, speed, planar, frame):
    along = tuple(tangent + dx for tangent, dx in zip(unit_tangent, frame.along(embedding)))
    magnetic = tuple(speed*dx + planar[0]*point.derivative(0) + planar[1]*point.derivative(1)
                     for dx, point in zip(along, embedding))
    return magnetic, along


def residuals(frame, degree, speed, planar, flux, current):
    Series.order = degree
    F = [scalar(0), u, v]
    output = {}

    def curl_residual(order):
        B, _ = velocity(F, speed, planar, frame)
        return (frame.dot(derivative(B, 0), derivative(F, 1))
                - frame.dot(derivative(B, 1), derivative(F, 0))-current).degree(order-1)

    for order in range(2, degree+1):
        B, _ = velocity(F, speed, planar, frame)
        radial = tuple(u*x.derivative(0)+v*x.derivative(1) for x in F)
        F[0] -= frame.dot(B, radial).degree(order)/order
        B, along = velocity(F, speed, planar, frame)
        F[1] += (frame.dot(B, along)-flux).degree(order)/2
        _, along = velocity(F, speed, planar, frame)
        normal = cross(derivative(F, 0), derivative(F, 1))
        jacobian = sum((x*y for x,y in zip(along, normal)), Series())
        F[2] -= (jacobian-1).degree(order-1).integral_v()
        free = frame.free_coefficient(curl_residual(order), order)
        F[2] += monomial(order,0,0,0)*free
        output[order] = curl_residual(order), free
    return output


class UpperEntry:
    @staticmethod
    def diff(value):
        result = Series()
        for (i,j,l,q), coefficient in value.items():
            if l:
                result += monomial(i,j,l-1,q,-2*n*l*coefficient)*cross_term
            if q:
                result += monomial(i,j,l,0,-n*coefficient)
        return result

    @staticmethod
    def dot(x, y):
        return x[0]*y[0]+x[1]*(y[1]+cross_term*y[2])+x[2]*(cross_term*y[1]+z*y[2])

    @classmethod
    def along(cls, vector):
        t, x, y = vector
        return (cls.diff(t)-x,
                cls.diff(x)+z*t-(cross_term*x+z*y)*C/2-y*n,
                cls.diff(y)-cross_term*t+(x+cross_term*y)*C/2)

    @staticmethod
    def free_coefficient(residual, order):
        return -residual.extract(order-2,1)*inverse_z*inverse_n/(order*(order-1))


def upper(degree, c2, c3, c4, quartic_flux, axial_derivative, current_quadratic):
    speed = 1+2*u+c2+c3+c4
    mid = v*v*n/2
    flux = 1+(mid+u*u*u*u*quartic_flux)*axial_derivative+mid*mid*k
    current = C+(speed-1)*axial_derivative+v*v*current_quadratic+u*v*v*(2*n*k)
    return residuals(UpperEntry, degree, speed, (v*n,-4*u*u*u*quartic_flux), flux, current)


def upper_obstruction():
    Series.order = 4
    m, x = C/2, C*C/4
    D = 5-8*a+3*x
    slope = 4*m+n*(2*a-1-x)
    c2 = u*u*(2*a+3-x)+2*u*v*b+v*v*(2*d-m*n+slope*n/2)
    lam = quartic[5]
    out = upper(3,c2,u*u*u*e+u*u*v*f+u*v*v*g+v*v*v*w,scalar(0),lam,slope,p)
    assert not out[2][0]
    assert not (out[2][1]-(3*b+cross_term*D)*inverse_z/2)
    third = out[3][0]
    for power, expected in ((1,-12*lam),(-1,-2*n*D),(-2,2*n*x*D-18*n*b*b)):
        assert not reduced(third.get((2,0,power,0),zero)-expected)
    c2 = u*u*((17-x)/4)+v*v*d
    slope = 4*m+n*(1-x)/4
    third = upper(3,c2,u*u*u*e+u*u*v*f+u*v*v*g,scalar(0),zero,slope,p)[3][0]
    assert not reduced(third[0,2,1,0]-3*n*(9-x-e))
    assert not reduced(third[0,2,0,1]-3*n*f)
    constant = 8*m+n*(-109+16*x-3*x*x)/4+3*n*e
    assert not reduced(third[2,0,0,0]-constant)
    Series.order = 4
    c3 = u*u*u*(9-x)+u*v*v*g
    third = upper(3,c2,c3,scalar(0),zero,slope,zero)[3][0]
    current = sum((co for (i,j,l,q),co in third.items() if (i,j,q)==(0,2,0)),zero)
    Series.order = 4
    c4 = sum((monomial(4-j,j,0,0)*quartic[j] for j in range(5)), Series())
    fourth = upper(4,c2,c3,c4,zero,slope,current)[4][0]
    assert not reduced(3*fourth[3,0,-2,0]-n*x*(7-12*x-3*x*x))
    combined = 48*fourth[3,0,0,0]+16*fourth[1,2,1,0]
    expected = n*(-3643+619*x-21*x*x-27*x**3+4*(915-150*x+3*x*x))+(1632-96*x)*m
    assert not reduced(combined-expected)
    assert not reduced(expected.subs({'C':0})-n*17)  # constant part of the elimination
    eliminated = n*(-3643+619*x-21*x*x-27*x**3+4*(915-150*x+3*x*x))+(51-3*x)*n*(1-x)*(1-3*x)
    assert not reduced(eliminated-4*n*(17-47*x+39*x*x-9*x**3))
    assert not reduced((17-47*x+39*x*x-9*x**3)-(3*x-25)*(7-12*x-3*x*x)-(192-368*x))
    assert 7*23**2-12*12*23-3*12**2 == -41
    print("upper nilpotent direction: quartic incompatibility in arbitrary profiles")


class LowerEntry:
    # eps denotes a perturbation exp(A*s); the base Gram cross term is w.
    eps = monomial(0,0,1,0)
    w_index = 13

    @staticmethod
    def linear(value):
        return Series({key:co for key,co in value.items() if key[2] <= 1})

    @classmethod
    def diff(cls, value):
        result = Series()
        for (i,j,degree,q),co in value.items():
            if degree > 1:
                continue
            derivative_w = co.derivative(cls.w_index)
            result += monomial(i,j,degree,0,degree*A*co-n*derivative_w)
            if degree == 0:
                result += monomial(i,j,1,0,-2*derivative_w)
        return result

    @classmethod
    def dot(cls,x,y):
        return cls.linear(x[0]*y[0]+x[1]*((1+w*w)*y[1]+w*y[2])+x[2]*(w*y[1]+y[2]))

    @classmethod
    def along(cls,vector):
        tangent,x,y = vector
        tau = scalar(C/2)+cls.eps
        return tuple(cls.linear(val) for val in (
            cls.diff(tangent)-x, cls.diff(x)+tangent-(w*x+y)*tau,
            cls.diff(y)-w*tangent+((1+w*w)*x+w*y)*tau-(n+2*cls.eps)*x))

    @classmethod
    def free_coefficient(cls,residual,order):
        given = residual.extract(order-1,0)
        co = given.get((0,0,0,0),zero)
        constant = quartic[order-2]
        base = scalar(co.integral(cls.w_index)*inverse_n/order+constant)
        linear_rhs = -(given+cls.diff(base)*order).get((0,0,1,0),zero)/order
        # Invert A−n d/dw exactly on a polynomial by a terminating sum.
        correction = zero
        while linear_rhs:
            correction += linear_rhs*inverse_A
            linear_rhs = reduced(n*inverse_A*linear_rhs.derivative(cls.w_index))
        return base+cls.eps*correction


def lower_obstruction():
    def compute(c2,c3,lam):
        Series.order = 3
        speed = 1+2*u+c2+c3
        planar = (4*v*v*v*lam,u*n)
        flux = 1-u*u*(a*n/2)
        current = C+(speed-1)*a+u*u*p
        return residuals(LowerEntry,3,speed,planar,flux,current)

    Series.order = 3
    c3 = u*u*u*e+u*u*v*f+u*v*v*g+v*v*v*k
    c2 = u*u*quartic[3]+u*v*b+v*v*d
    out = compute(c2,c3,quartic[5])
    assert not reduced(out[2][0][0,1,0,0]-n*(2*d*w-b))
    c2 = u*u*quartic[3]
    out = compute(c2,c3,quartic[5])
    assert not reduced(out[3][0][1,1,0,0]-n*(-3*k*w*w+4*g*w-3*(f+k)))
    assert not reduced(out[3][0][0,2,0,0]+12*quartic[5]*(1+w*w)-3*n*k*w+n*g)
    out = compute(c2,u*u*u*e,zero)
    assert not LowerEntry.linear(out[2][0])
    assert not LowerEntry.linear(out[3][0].extract(0,2)+LowerEntry.eps*(A*A))
    print("lower nilpotent direction: full linearized v² slot is minus the second torsion derivative")


if __name__ == '__main__':
    previous = Series.cross_square
    try:
        Series.cross_square = (-one,one)
        upper_obstruction()
        lower_obstruction()
    finally:
        Series.cross_square = previous
