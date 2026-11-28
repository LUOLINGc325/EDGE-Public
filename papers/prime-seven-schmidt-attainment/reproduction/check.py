"""Exact integer phase strata and off-diagonal cube support checks."""
from collections import Counter
from itertools import combinations, product
import json
from math import gcd

from sympy import Matrix, ZZ, zeros
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form


def phase_rows(p, support):
    indices = {i: j for j, i in enumerate(support)}
    rows = set()
    for a, b in product(range(p), repeat=2):
        active = []
        for j in support:
            sites = [(j + shift) % p for shift in (0, a, b, a+b)]
            if all(site in indices for site in sites):
                row = [0] * len(support)
                for site, sign in zip(sites, (1, -1, -1, 1)):
                    row[indices[site]] += sign
                active.append(row)
        for vector in active[1:]:
            row = tuple(x-y for x, y in zip(vector, active[0]))
            if any(row):
                rows.add(row)
    return Matrix(sorted(rows)) if rows else zeros(0, len(support))


def minor_factors(matrix):
    basis = hermite_normal_form(matrix.T).T
    count = basis.rows
    last_divisor = 1
    factors = []
    for size in range(1, count+1):
        divisor = 0
        for rows in combinations(range(count), size):
            for columns in combinations(range(basis.cols), size):
                determinant = int(basis.extract(rows, columns).det())
                divisor = gcd(divisor, determinant)
                if divisor == last_divisor:
                    break
            if divisor == last_divisor:
                break
        assert divisor > 0 and divisor % last_divisor == 0
        factors.append(divisor // last_divisor)
        last_divisor = divisor
    return tuple(factors)


def affine_orbit(p, support):
    return {tuple(sorted((a*j+b) % p for j in support))
            for a, b in product(range(1, p), range(p))}


def strata():
    p = 7
    rows = []
    four_types = affine_orbit(p, (0, 1, 2, 3)), affine_orbit(p, (0, 1, 2, 4))
    assert len(four_types[0]) == 21 and len(four_types[1]) == 14
    assert not four_types[0].intersection(four_types[1])
    for rank in range(1, p+1):
        counts = Counter()
        for support in combinations(range(p), rank):
            relations = phase_rows(p, support)
            form = smith_normal_form(relations, domain=ZZ)
            factors = tuple(abs(int(form[i, i])) for i in range(min(form.shape)) if form[i, i])
            assert factors == minor_factors(relations), (support, factors)
            shape = rank-len(factors), tuple(x for x in factors if x > 1)
            if rank == 4:
                assert (shape == (3, ())) == (support in four_types[0])
                assert (shape == (4, ())) == (support in four_types[1])
            counts[shape] += 1
        for (dimension, torsion), multiplicity in sorted(counts.items()):
            rows.append(dict(support_size=rank, support_count=multiplicity,
                             torus_dimension=dimension, torsion=list(torsion)))
    return rows


def cube_counts():
    checked = 0
    corners = tuple(product((0, 1), repeat=3))
    for p in range(2, 11):
        for base, a, b, c in product(range(p), repeat=4):
            off_diagonal = sum((base+a*x+b*y+c*z) % p != 0 for x, y, z in corners)
            assert off_diagonal == 0 or off_diagonal >= 4
            checked += 1
    return checked


if __name__ == "__main__":
    classifications = strata()
    assert sum(row["support_count"] for row in classifications) == 127
    print(json.dumps({"phase_strata": classifications,
                      "integer_cube_difference_tests": cube_counts()}, indent=2))
