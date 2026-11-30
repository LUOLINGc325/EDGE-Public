"""Eliminate subquadratic regular contacts for the original stellarator equations."""

from collections import defaultdict
from functools import lru_cache

from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx, fmpq_poly

from spatial_null_contact_jets import ORDER, PROFILES, physical_constraints


ring = fmpq_mpoly_ctx.get(("lambda", *PROFILES))
lam, A, m, k1, h12, H03, h04 = ring.gens()
zero, one = ring.constant(0), ring.constant(1)


def at_shape(poly):
    """Evaluate L=1, W=2 (hence D=5) after taking Lie derivatives."""
    groups = defaultdict(dict)
    for exponents, c in poly.to_dict().items():
        value = c * fmpq(5) ** int(exponents[2] - exponents[3])
        group = groups[tuple(map(int, exponents[4:10]))]
        key = (0, *exponents[10:])
        group[key] = group.get(key, 0) + value
    return {key: ring.from_dict(g) for key, g in groups.items() if any(g.values())}


def lift_first_four(rows):
    """Set E=lambda*h^2, then solve for u,v,q,N as bivariate jets."""
    units = [(0, 0, *(int(i == j) for i in range(4))) for j in range(4)]
    differential = [[r.get(e, zero) for e in units] for r in rows]
    assert all(c.is_constant() for row in differential for c in row)
    const_key = (0,) * ring.nvars()
    jac = [[c.to_dict().get(const_key, 0) for c in row] for row in differential]
    block = fmpq_mat(jac[:4])
    assert block.det() == fmpq(1219796896400901, 1250000)
    inverse = block.inv().tolist()
    unknowns = [[zero] * (ORDER + 1) for _ in range(4)]
    remaining = [[zero] * (ORDER + 1) for _ in rows[4:]]

    def coefficients(degree):
        @lru_cache(None)
        def product(powers, order):
            if not any(powers):
                return one if order == 0 else zero
            j = next(i for i, n in enumerate(powers) if n)
            lower = list(powers)
            lower[j] -= 1
            return sum((a * product(tuple(lower), order - i)
                        for i, a in enumerate(unknowns[j][:order + 1]) if a), zero)

        result = []
        for row in rows:
            value = zero
            for (hp, ep, *powers), c in row.items():
                rest = degree - hp - 2 * ep
                if rest >= 0:
                    value += c * lam ** ep * product(tuple(powers), rest)
            result.append(value)
        return result

    for d in range(2, ORDER + 1):
        raw = coefficients(d)
        correction = [-sum((c * v for c, v in zip(row, raw[:4])), zero) for row in inverse]
        for values, v in zip(unknowns, correction):
            values[d] = v
        for i, values in enumerate(remaining, start=4):
            values[d] = raw[i] + sum((c * v for c, v in zip(jac[i], correction)), zero)
    assert not unknowns[3][2]
    return unknowns[3], remaining


def divide_by_E(terms):
    """Recover coefficients of h^a E^b after dividing a vanishing jet by E."""
    table = defaultdict(dict)
    for degree, term in enumerate(terms):
        for powers, c in term.to_dict().items():
            b = int(powers[0])
            assert b >= 1 and degree >= 2 * b
            table[degree - 2*b, b-1][(0, *powers[1:])] = c
    return {key: ring.from_dict(v) for key, v in table.items()}


def composed_coefficient(table, E_of_h, degree):
    @lru_cache(None)
    def power(b, d):
        if b == 0:
            return one if d == 0 else zero
        return sum((c * power(b - 1, d - i) for i, c in enumerate(E_of_h[:d + 1]) if c), zero)

    return sum((c * power(b, degree - a) for (a, b), c in table.items() if a <= degree), zero)


def exceptional_quadratic(terms):
    """Specialize m=h03=P_chi=0, recover the quadratic in (E,S), then put S=lambda*E."""
    profile = [zero if g == m or g == H03 else g for g in ring.gens()]
    profile[ring.gens().index(h12)] = fmpq(41, 16) + A*k1

    def coefficient(a, b):
        # S=Eh and E=lambda*h^2 send E^a*S^b to lambda^(a+b)*h^(2a+3b).
        band = terms[2*a + 3*b]
        value = {(0, *e[1:]): c for e, c in band.to_dict().items() if e[0] == a+b}
        return ring.from_dict(value).compose(*profile)

    assert not coefficient(1, 0) and not coefficient(0, 1)
    return coefficient(2, 0) + lam * coefficient(1, 1) + lam**2 * coefficient(0, 2)


def verify():
    normal, residuals = lift_first_four([at_shape(r) for r in physical_constraints()])
    B = divide_by_E(normal)
    E_of_h = [zero] * ORDER
    B_of_h = [zero] * ORDER
    for j in range(ORDER - 1):
        B_of_h[j] = composed_coefficient(B, E_of_h, j)
        quadratic = sum((E_of_h[i] * B_of_h[k] * B_of_h[j-i-k]
                         for i in range(j + 1) for k in range(j - i + 1)), zero)
        # h*N*(2L-N)=-E^2 gives E=-h*B*(2L-E*B) with L=1.
        E_of_h[j + 1] = -2 * B_of_h[j] + quadratic
    profile_factor = 41 - 16*h12 + 16*A*k1 - 32*A*m
    assert not E_of_h[1] and E_of_h[2] == -fmpq(75, 2432) * profile_factor
    assert B.get((1, 0), zero) == fmpq(75, 4864) * profile_factor

    obstructions = [[composed_coefficient(divide_by_E(r), E_of_h, j) for j in range(5)]
                    for r in residuals]
    fifth = (fmpq(-121719915, 3141404672), fmpq(57862917, 45578416))
    quadratics = (fmpq_poly([1698936441519, -1383529522192, 279199666688]),
                  fmpq_poly([72947530530363, -58700380206544, 11697724852736]))
    sixth = (fmpq(-6075, 15279792324608), fmpq(3645, 14188378587136))
    s = h12 - A*k1
    at_m_zero = [zero if gen == m else gen for gen in ring.gens()]
    for row, c5, c6, quadratic in zip(obstructions, fifth, sixth, quadratics):
        assert not any(row[:3])
        assert row[3] == c5 * m * profile_factor ** 2
        expected = c6 * (41 - 16*s) * sum((c*s**j for j,c in enumerate(quadratic.coeffs())), zero)
        assert row[4].compose(*at_m_zero) == expected
    assert quadratics[0].gcd(quadratics[1]) == fmpq_poly([1])

    normal2 = exceptional_quadratic(normal)
    product = 1 + 2*lam*normal2
    for row, coeff in zip(residuals, (fmpq(-365159745, 2175488), fmpq(173588751, 31564))):
        obstruction = exceptional_quadratic(row)
        assert obstruction == coeff * lam**2
        assert product.resultant(obstruction, 0) == coeff**3

    # Translate back to the frozen scale and both sheets of the unprojected physical check.
    prime, sigma, scale = 1009, 469, 235
    value = fifth[0] * 41**2
    residue = (int(value.numerator) * pow(int(value.denominator), -1, prime)) % prime
    for first_normal, expected in ((739, 857), (270, 152)):
        leading_h = scale**2 * pow(2 * first_normal, -1, prime)
        assert residue * scale * pow(sigma, -1, prime) * leading_h**3 % prime == expected
    print("Regular contact checks passed: physical jets, coprime obstructions, both ramified sheets "
          "and the exceptional cubic resultant.")


if __name__ == "__main__":
    verify()
