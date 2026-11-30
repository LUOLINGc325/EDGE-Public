"""Determine the shear-to-curvature residues from the three physical curl rows."""
from collections import defaultdict
from math import factorial

import sympy as sp

from spatial_vertical_transport import characteristic_rows, profile_names


Q, nu, b, chi, inverse = sp.symbols("Q nu b chi inverse")
i = sp.I
profiles = sp.symbols(" ".join(profile_names))
mass, h03, h12, k1, A = [profiles[profile_names.index(key)]
                          for key in ("m", "h03", "h12", "k1", "A")]
eta = mass**2 + 3*i*h03


def physical_bands():
    """Use H=w-i*z, with z/H=Q and XH/H^2=1 on the alternative branch."""
    mu = -i*(sp.Rational(1, 2) + i*Q)
    image = (Q, 1/Q, 1+i*Q, *(factorial(j)*mu for j in range(4)),
             *(b*sp.rf(nu, j) for j in range(4)), i, *profiles)
    bands = []
    for raw, height in zip(characteristic_rows(), (4, 5, 7)):
        terms = defaultdict(dict)
        for e, coefficient in raw.to_dict().items():
            degree = sum(e[7:11])
            weight = e[0]-e[1]+e[2]
            weight += sum((j+1)*(e[3+j]+e[7+j]) for j in range(4))
            terms[degree, height-weight][e] = coefficient
        assert all(gap >= 0 and (degree or gap >= 2) for degree, gap in terms)
        assert all(e[12+profile_names.index("m")] or e[12+profile_names.index("h03")]
                   for e in terms[0, 2])

        def evaluate(key):
            return sp.factor(sum(sp.Rational(str(c))*sp.prod(v**int(n)
                                 for v, n in zip(image, e) if n)
                                 for e, c in terms[key].items()))

        linear = evaluate((1, 0))
        pure_second = sp.factor(evaluate((0, 2))/eta)
        assert not pure_second.free_symbols.intersection(profiles)
        pure_third = evaluate((0, 3)).subs({mass: 0, h03: 0, h12: A*k1+2+chi/2})
        bands.append((linear, pure_second, sp.factor(pure_third)))
    assert sp.expand(bands[0][1]+4*i*(2*Q-i)) == 0
    return bands


def obstructions():
    bands = physical_bands()
    cases = [
        ((nu, Q), [linear.subs(b, 1) for linear, _, _ in bands]),
        ((b, Q), [linear.subs(nu, -1)+second for linear, second, _ in bands]),
        ((chi, b, Q), [linear.subs(nu, -2)+third for linear, _, third in bands]),
        ((chi, Q), [third for _, _, third in bands]),
    ]
    for variables, equations in cases:
        numerators = [sp.together(f).as_numer_denom()[0] for f in equations]
        basis = sp.groebner(numerators+[inverse*Q*(2*Q-i)-1],
                            inverse, *variables, extension=i)
        assert list(basis) == [1]
    print("The unsaturated pure quadratic defect and all four saturated ideals verified.")


if __name__ == "__main__":
    obstructions()
