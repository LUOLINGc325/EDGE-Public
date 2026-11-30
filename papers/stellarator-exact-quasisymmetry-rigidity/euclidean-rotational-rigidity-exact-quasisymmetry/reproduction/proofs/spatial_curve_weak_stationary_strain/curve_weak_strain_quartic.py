"""Exclude every 0 < v < 1/2 finite-shear zero using the complete fourth physical row."""
import argparse
import gzip
import os
import sys
from math import prod
from pathlib import Path
from tempfile import TemporaryDirectory

import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx
import spatial_curve_polar_faces as faces

strict = Path(faces.__file__).resolve().parent / 'spatial_curve_strict_slow_fourth'
sys.path.insert(0, str(strict))
from lower_normal import ns

R = fmpq_mpoly_ctx.get(tuple([ns[0], 'r', 's', *ns[3:]]))
gens = R.gens()
y, r, s = gens[:3]
ell1 = gens[4]
zero = R.constant(0)


def split_substitute(polynomial, image, cut):
    coefficients = {}
    for exponents, coefficient in polynomial.to_dict().items():
        exponents = list(map(int, exponents))
        degree = exponents[4]
        exponents[4] = 0
        coefficients.setdefault(degree, {})[tuple(exponents)] = coefficient
    result = zero
    for degree in reversed(range(max(coefficients, default=0) + 1)):
        result = cut(result * image + R.from_dict(coefficients.get(degree, {})))
    return result


def complete_quartic(path):
    terms = {}
    count = 0
    with gzip.open(path, 'rt') as source:
        for line in source:
            row = line.split()
            powers = list(map(int, row[:-1]))
            degree = sum(powers[12:21])
            radial = powers[1] - powers[2]
            assert radial % 2 == 0
            eta = radial // 2
            # Multiply the weak row by s^4 and set eta=r*s^2, m_j=d_j/s.
            powers[0] += degree - 6
            powers[1:3] = [eta, 4 + 2 * eta - degree]
            assert min(powers) >= 0
            key = tuple(powers)
            terms[key] = terms.get(key, 0) + fmpq(row[-1])
            count += 1
    assert count == 11749
    return R.from_dict(terms)


def weak_lower(row, multiply_s):
    terms = {}
    for exponents, value in row.to_dict().items():
        y_power, eta, *tail = map(int, exponents)
        degree = sum(tail[4:8])
        s_power = multiply_s + 2 * eta - degree
        assert s_power >= 0
        key = (y_power, eta, s_power, *tail[:4], 0, 0, 0, 0, 0,
               *tail[4:8], 0, 0, 0, 0, 0, *tail[8:], 0, 0, 0, 0, 0, 0)
        terms[key] = value
    return R.from_dict(terms)


def analytic_corner(Q, D):
    # The implicit solution at r=0 is exact for every s.
    q0, d0 = Q % r, D % r
    assert d0.derivative(4) == -1
    assert not split_substitute(q0, d0 + ell1, lambda p: p)
    # All powers of r are retained for the crucial two s coefficients.
    q01, d01 = Q % s**2, D % s**2
    assert d01.derivative(4) == -1
    assert not split_substitute(q01, d01 + ell1, lambda p: p % s**2)
    # Compute the unique surviving coefficient after division by r*s^2.
    def cut(p):
        return (p % r**2) % s**3
    D, Q = cut(D), cut(Q)
    image = split_substitute(D + ell1, d0 + ell1, cut)
    assert not split_substitute(D, image, cut)
    reduced = split_substitute(Q, image, cut)
    assert reduced and {(e[1], e[2]) for e in reduced.to_dict()} == {(1, 2)}
    return reduced / (r * s**2)


def evaluate(poly, values):
    return sum(sp.Rational(str(coefficient)) * prod(value**int(power)
               for value, power in zip(values, exponents) if power)
               for exponents, coefficient in poly.to_dict().items())


def physical_conditions(path):
    b, U, v = sp.symbols('b U v', nonzero=True)
    profile = list(sp.symbols(' '.join(ns[21:])))
    _, _, _, _, _, _, h, _, h40, h22, _, h04 = profile[:12]
    profile[0] = -b**2
    profile[7] = profile[10] = 0
    profile0 = profile.copy()
    profile[5] = b**2 * (h - 1 - U / 2)
    H = (-72*b**4*h04 + 48*b**2*h**2 - 24*b**2*h*U - 48*b**2*h
         - 24*b**2*h22 + 3*b**2*U**2 + 20*b**2*U + 12*b**2 + 24*h40)
    E = (2*v**2 - 2*v - 4)*U**2 + (v + 6)*U - 2
    G = (8*U**3*v**3 - 40*U**3*v**2 + 16*U**3*v + 48*U**3
         + 34*U**2*v**2 - 22*U**2*v - 116*U**2 + 7*U*v + 90*U - 22)
    M_j = [(-2*U*v)**j for j in range(9)]
    center = [1/b, 0, 0, 1-U, 0, 0, 0, 0, 0, 0, 0, 0, *M_j]
    weak_rows = faces.rows('weak')
    D = weak_lower(weak_rows[0], 0)
    F = weak_lower(weak_rows[1], 1)
    Dval = sp.factor(evaluate(D, center + profile0))
    assert sp.factor(Dval + 3*(U - 2*h + 2 + 2*profile0[5]/b**2)) == 0
    Fval = sp.factor(evaluate(F, center + profile))
    assert sp.expand(Fval - 2*E) == 0
    print('Raw D and F give', Dval, Fval, flush=True)
    # Third residual expanded in a=sqrt(z) and n_j=a X^j M; all terms a^9+ are negligible.
    V = faces.residue('finite', faces.rows('finite'), lambda p: p % faces.y**9, 8)
    terms = V.to_dict()
    assert all(e[0] >= 4 and e[0] + sum(e[6:10]) >= 8 for e in terms)
    part = faces.ring.from_dict({e: c for e, c in terms.items()
                                 if e[0] == 4 and sum(e[6:10]) == 4})
    values = [1, b, b*(1-U), 0, 0, 0, *[(-2*b*U*v)**j for j in range(4)], *profile[:12]]
    assert sp.expand(evaluate(part, values) - 32768*H) == 0
    print('Third residue gives 32768 H; all lower-support inequalities hold.', flush=True)
    Q = complete_quartic(path)
    edge = analytic_corner(Q, D)
    edge_result = evaluate(edge, center + profile)
    expected = 2**38*(U-1)**2*(b**2*G + 4*(2*U-1)*H)/(3*b**6)
    assert sp.factor(edge_result - expected) == 0
    resultant = sp.factor(sp.resultant(G, E, U))
    assert resultant == 128*v**4*(2*v-1)**2
    print('Full Q modulo r and modulo s^2 vanishes on D. The (1,2) coefficient is exact.', flush=True)
    print('Resultant', resultant, flush=True)


def build_and_verify():
    import raw_fourth
    import exact_reduce
    previous = Path.cwd()
    with TemporaryDirectory() as temporary:
        try:
            os.chdir(temporary)
            rows = raw_fourth.build()
            assert not rows[0]
            for order, (j, k) in [(2, (1, 0)), (4, (0, 3))]:
                with gzip.open(f'fourthFull_{order}_{j}_{k}.txt.gz', 'wt') as stream:
                    stream.write(str(rows[order-1][j, k]))
            del rows
            exact_reduce.get()
            physical_conditions(Path('strict_normal.dat.gz'))
        finally:
            os.chdir(previous)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--reduced-row', type=Path,
                        help='Reuse the exact_reduce.get() output in a developer check')
    args = parser.parse_args()
    if args.reduced_row is None:
        build_and_verify()
    else:
        physical_conditions(args.reduced_row)
