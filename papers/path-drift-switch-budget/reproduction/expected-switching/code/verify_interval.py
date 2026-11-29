#!/usr/bin/env python3
"""Exact rational diagnostics for the continuous interval algorithm.

The action law is NOT discretized: it has its exact endpoint atoms and its
piecewise constant density. These finite checks supplement the analytic proof.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse
import hashlib
import json


def val(poly, x):
    a, b, z = poly
    return a*x*x + b*x + z


def integral(poly, l, r):
    a, b, z = poly
    return a*(r**3-l**3)/3 + b*(r*r-l*l)/2 + z*(r-l)


def at(pieces, x):
    for l, r, p in pieces:
        if l <= x <= r:
            return val(p, x)
    raise AssertionError('point outside interval')


def add(pieces, f):
    return [(l, r, tuple(p[i]+f[i] for i in range(3))) for l, r, p in pieces]


def cap(pieces, c):
    """Exact inf_y [V(y)+c|x-y|] for a convex C1 piecewise quadratic."""
    knots = {F(0), F(1)}
    for l, r, p in pieces:
        knots.update((l, r))
        a, b, _ = p
        if a:
            for s in (-c, c):
                x = (s-b)/(2*a)
                if l < x < r:
                    knots.add(x)
    knots = sorted(knots)
    # Minimizers of V(y)+c*y and V(y)-c*y occur at endpoints or slope roots.
    y_left = min(knots, key=lambda y: at(pieces, y)+c*y)
    y_right = min(knots, key=lambda y: at(pieces, y)-c*y)
    left = (F(0), -c, at(pieces, y_left)+c*y_left)
    right = (F(0), c, at(pieces, y_right)-c*y_right)
    out = []
    for l, r in zip(knots, knots[1:]):
        m = (l+r)/2
        p = next(p for a, b, p in pieces if a <= m <= b)
        slope = 2*p[0]*m+p[1]
        out.append((l, r, left if slope < -c else right if slope > c else p))
    # Continuity, convexity, and the exact clipped slope are checked.
    prev = None
    for l, r, p in out:
        assert p[0] >= 0
        assert -c <= 2*p[0]*l+p[1] <= 2*p[0]*r+p[1] <= c
        if prev is not None:
            assert val(prev, l) == val(p, l)
            assert 2*prev[0]*l+prev[1] <= 2*p[0]*l+p[1]
        prev = p
    return out


def law(pieces, c):
    """Law of argmin(V(x)-g*x), g uniform on [-c,c], x in [0,1]."""
    slope0 = pieces[0][2][1]
    last = pieces[-1][2]
    slope1 = 2*last[0]+last[1]
    atom0 = min(F(1), max(F(0), (slope0+c)/(2*c)))
    atom1 = min(F(1), max(F(0), (c-slope1)/(2*c)))
    dens = []
    for l, r, p in pieces:
        a, b, _ = p
        if a:
            lo, hi = max(l, (-c-b)/(2*a)), min(r, (c-b)/(2*a))
            if lo < hi:
                dens.append((lo, hi, a/c))
    assert atom0+atom1+sum((r-l)*d for l,r,d in dens) == 1
    return atom0, atom1, dens


def density(mu, x):
    return sum(d for l, r, d in mu[2] if l < x < r)


def tv(mu, nu):
    knots = sorted({F(0), F(1)} | {x for m in (mu,nu) for l,r,d in m[2] for x in (l,r)})
    total = abs(mu[0]-nu[0])+abs(mu[1]-nu[1])
    total += sum((r-l)*abs(density(mu,(l+r)/2)-density(nu,(l+r)/2))
                 for l,r in zip(knots,knots[1:]))
    return total/2


def expected(mu, f):
    return mu[0]*val(f,F(0))+mu[1]*val(f,F(1))+sum(d*integral(f,l,r) for l,r,d in mu[2])


def ratio_string(x):
    return str(x.numerator) + '/' + str(x.denominator)


def run(horizon):
    family = [
        ('up',(F(0),F(1),F(0))),
        ('down',(F(0),F(-1),F(1))),
        ('left_quadratic',(F(1,2),F(0),F(0))),
        ('right_quadratic',(F(1,2),F(-1),F(1,2))),
        ('central_quadratic',(F(1,2),F(-1,2),F(1,8))),
    ]
    radii = [F(1,2),F(1),F(2),F(5)]
    grid = [F(0),F(1,2),F(1)]
    comparators = [(u,sum(abs(u[i]-u[i-1]) for i in range(1,horizon)))
                   for u in product(grid, repeat=horizon)]
    checked = transitions = comparator_checks = 0
    sharp_one_step = []
    for c in radii:
        delta = min(F(1),1/c)
        for ids in product(range(len(family)), repeat=horizon):
            pieces = [(F(0),F(1),(F(0),F(0),F(0)))]
            losses = [family[i][1] for i in ids]
            cost = switches = F(0)
            for t, f in enumerate(losses):
                mu = law(pieces,c)
                cost += expected(mu,f)
                added = add(pieces,f)
                uncapped_law = law(added,c)
                updated = cap(added,c)
                nu = law(updated,c)
                assert tv(uncapped_law,nu) == 0, 'cap changed law'
                variation = tv(mu,nu)
                assert variation <= delta, 'TV stability violation'
                if t < horizon-1:
                    switches += variation
                if variation == delta:
                    sharp_one_step.append({'radius':ratio_string(c),'prefix':list(ids[:t+1])})
                pieces = updated
                transitions += 1
            assert switches <= (horizon-1)*delta
            for u, path in comparators:
                comparator_loss = sum(val(f,x) for f,x in zip(losses,u))
                # w_[0,1] = E max(0,g) for g uniform [-1,1] = 1/4.
                assert cost-comparator_loss <= c*(path+F(1,4))+horizon*delta
                comparator_checks += 1
            checked += 1
    return {
        'status':'PASS', 'arithmetic':'fractions.Fraction; no floating point',
        'domain':'continuous [0,1], not a finite-action discretization',
        'losses':[name for name,_ in family], 'all_losses_C2_convex_normalized':True,
        'horizon':horizon, 'radii':[ratio_string(c) for c in radii],
        'sequence_radius_cases':checked, 'one_step_transitions':transitions,
        'comparator_grid':[ratio_string(x) for x in grid],
        'comparator_path_checks':comparator_checks,
        'checks':['exact law normalization','cap law invariance','one-step TV bound',
                  'causal maximal-coupling switch sum','path regret upper expression'],
        'sharp_step_witnesses':sharp_one_step[:10],
        'limitations':'Finite one-dimensional rational diagnostics only; no numerical proof of the general-dimensional theorem and no Lean verification.'
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--horizon',type=int,default=4)
    parser.add_argument('--output',type=Path,default=Path('results/interval_exact.json'))
    args=parser.parse_args()
    result=run(args.horizon)
    result['source_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
