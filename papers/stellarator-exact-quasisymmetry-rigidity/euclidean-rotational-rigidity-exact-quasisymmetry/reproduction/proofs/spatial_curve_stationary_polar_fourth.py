"""Evaluate the fourth Euclidean curl condition at a stationary strong torsion pole."""
from collections import defaultdict
from math import comb
from pathlib import Path
from tempfile import TemporaryDirectory
import gzip
import os
import sys

from flint import fmpq
import sympy as sp

product = Path(__file__).resolve().parent
sys.path.insert(0, str(product / 'spatial_curve_strict_slow_fourth'))
import raw_fourth
import exact_reduce
import strong_recenter

profile = raw_fourth.names[21:]
b, chi, n, R = sp.symbols('b chi n R')
parameters = sp.symbols(' '.join(profile))
A,m,k,k2,P2,h30,H,h03,h40,h22,h13,h04,*fifth = parameters


def strong_face(path):
    """At t=0, y=1/b, use l0=1-chi and Nj=n*(-chi)**j."""
    coefficients = defaultdict(fmpq)
    count = 0
    with gzip.open(path, 'rt') as stream:
        for line in stream:
            *indices, value = line.split()
            e = list(map(int, indices))
            assert len(e) == 21 + len(profile) and e[2] == 0 and e[3] >= 2
            count += 1
            if e[1] or e[28] or e[31] or any(e[4:12]):
                continue
            radial_power = sum(j * e[12+j] for j in range(9))
            n_power = sum(e[12:21])
            coefficient = fmpq(value) * (-1)**(e[21] + radial_power)
            for j in range(e[3] - 1):
                key = (2*e[21]-e[0], radial_power+j, n_power, *e[22:])
                coefficients[key] += coefficient * comb(e[3]-2,j) * (-1)**j
    assert count == 12019
    vals = (b, chi, n, *parameters[1:])
    return sp.factor(sum(sp.Rational(str(co))*sp.prod(x**j for x,j in zip(vals,key) if j)
                         for key,co in coefficients.items() if co))


def classify(path):
    norm = 2**41*n**4/(3*b**8)
    row = sp.cancel(strong_face(path)/norm)
    assert row.is_polynomial(b, chi, n, *parameters)
    row = sp.rem(row, n*n - R, n)
    first_height = b*b*(2*H-2-chi-4*(4*chi-1)*R)/2
    row = sp.expand(row.subs(h30, first_height))
    # These are the original third constraints in spatial_curve_zero_finite_polar.py
    first = (-72*b**4*h04 + 48*b*b*H**2-288*b*b*H*R-72*b*b*H-24*b*b*h22
             +560*b*b*R**2+280*b*b*R+35*b*b+24*h40)
    second = (-96*b**4*h04+64*b*b*H**2+576*b*b*H*chi**2-432*b*b*H*chi
              -32*b*b*h22+1296*b*b*chi**4-1944*b*b*chi**3+897*b*b*chi**2
              -208*b*b*chi+64*b*b+32*h40)
    assert sp.expand(row.subs(chi,1) - 128*R*first) == 0
    remainder = sp.factor(row.subs(R,(4-9*chi)/8) + 12*(2*chi-1)*(9*chi-4)*second)
    assert remainder == 48*b**2*(chi-1)**2*(3*chi-2)*(9*chi-4)*(16*chi-7)
    print('Second-branch fourth constraint:', remainder, flush=True)
    for value, residue in [(sp.Rational(2,3),sp.Rational(-1,4)),
                           (sp.Rational(7,16),sp.Rational(1,128))]:
        assert (4-9*value)/8 == residue
        print('chi, residue =', value, residue, flush=True)


def rebuild(followup=None):
    original = Path.cwd()
    with TemporaryDirectory(prefix='stationary-polar-') as directory:
        os.chdir(directory)
        try:
            rows = raw_fourth.build()
            assert not rows[0]
            for j,key in [(2,(1,0)),(4,(0,3))]:
                with gzip.open(f'fourthFull_{j}_{key[0]}_{key[1]}.txt.gz','wt') as stream:
                    stream.write(str(rows[j-1][key]))
            del rows
            exact_reduce.get()
            strong_recenter.run()
            classify('strict_strong.dat.gz')
            if followup is not None:
                followup('strict_strong.dat.gz')
        finally:
            os.chdir(original)


if __name__ == '__main__':
    if len(sys.argv) == 1:
        rebuild()
    else:
        classify(sys.argv[1])
