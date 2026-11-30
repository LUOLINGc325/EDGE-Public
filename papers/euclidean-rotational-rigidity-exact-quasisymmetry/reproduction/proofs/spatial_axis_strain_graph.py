"""Original first physical row on a one-valued graph of the two axis strains."""

from math import prod

import sympy as s
from planar_axis_certificate import names
from spatial_contact_certificate import physical_strain_rows, torsion_index

z, p, b, d, g, C = s.symbols('z p b d g C')
profiles = dict(zip(names[9:torsion_index], s.symbols(' '.join(names[9:torsion_index]))))
A, m = profiles['A'], profiles['m']
H = b**2 + 2*d - 1

def verify_energy():
    left = s.Function('L')(z)
    right = s.Function('M')(z)
    zrate = 2*z*p
    prate = A + (p+left)**2 - z**2 + 2*z*right - zrate*left.diff(z)
    I = (p**2 + A + z**2)/z
    target = 4*p**2/z*(left - z*left.diff(z)) + zrate*(left**2/z**2 + 2*right/z)
    assert s.cancel(I.diff(z)*zrate + I.diff(p)*prate - target) == 0


def on_graph(row, right_value, derivation):
    left, right = [b*z], [right_value]
    for _ in range(3):
        left.append(derivation(left[-1]))
        right.append(derivation(right[-1]))
    result = 0
    for ex, coeff in row.to_dict().items():
        za, ia, wp = (int(k) for k in ex[:3])
        assert (za-ia) % 2 == 0 and not any(ex[7:9]) and not any(ex[torsion_index+4:])
        term = s.Rational(str(coeff))*z**((za-ia)//2)*(p+b*z)**wp
        for basis, powers in ((left,ex[3:7]), (right,ex[torsion_index:]),
                              (profiles.values(),ex[9:torsion_index])):
            term *= prod(v**int(k) for v,k in zip(basis,powers) if k)
        result += term
    return s.expand(result)


def verify_affine(row):
    rate_p = p**2+A+H*z**2+2*g*z
    def ds(expr):
        return s.expand(2*z*p*expr.diff(z) + rate_p*expr.diff(p))
    assert s.cancel(ds((p**2+A)/z-H*z-2*g*s.log(z))) == 0
    D = on_graph(row, g+d*z, ds)
    def coefficient(expr, p_power, z_power):
        return expr.expand().coeff(p,p_power).expand().coeff(z,z_power)
    assert s.expand(coefficient(D,2,2) + 144*(b*b+d*d)) == 0
    assert s.expand(coefficient(D.subs({b:0,d:0}),0,2) + 16*g*g) == 0
    conic = -A+C*z+H*z**2
    D_conic = s.expand(sum(v*p**(k%2)*conic**(k//2)
                            for (k,),v in s.Poly(D.subs(g,0),p).terms()))
    norm = b*b+d*d
    for powers,want in (((1,3),88*b*norm), ((0,4),-8*norm*(21*b*b+41*d-20)),
                        ((0,3),-16*(9*C+m)*norm)):
        assert s.expand(coefficient(D_conic,*powers)-want) == 0
    assert s.expand(coefficient(D_conic.subs(b,0),0,2)-4*d*(27*A*d-2*m*m)) == 0
    slope = s.Rational(20,41)
    stat = {b:0, d:slope, A:6*C**2/slope}
    assert s.factor(s.discriminant(conic.subs(stat),z)) == -C**2/5
    assert conic.subs(stat).subs(C,0) == -z**2/41
    print('Verified energy identity, affine first integral, two logarithmic and four conic coefficients, discriminant -C**2/5.')


def verify_rational_coefficient(row):
    q, q1, q2, q3, q4 = jets = s.symbols("q q1 q2 q3 q4")
    rate_p = p**2+A+(b**2-1)*z**2+2*z*q

    def dz(expr):
        return expr.diff(z)+sum(v*expr.diff(w) for w,v in zip(jets,jets[1:]))

    def ds(expr):
        return s.expand(2*z*p*dz(expr)+rate_p*expr.diff(p))

    chi = -2*A*profiles["k1"]+4*A*m+2*profiles["h12"]-4
    energy_derivative = z*dz(q**2)
    expected = chi/z-144*b**2*z**2-32*z*dz(energy_derivative)-8*energy_derivative
    assert s.expand(on_graph(row,q,ds).coeff(p,2)-expected) == 0


if __name__ == "__main__":
    radial = physical_strain_rows()[0]
    verify_energy()
    verify_affine(radial)
    verify_rational_coefficient(radial)
    print("Verified the Euler equation for rational strain graphs.")
