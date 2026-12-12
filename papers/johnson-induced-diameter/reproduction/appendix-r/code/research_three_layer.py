#!/usr/bin/env python3
"""Exact finite diagnostics for three-antichain Johnson representations.

The checker builds the sets explicitly and compares every pair against the
order-ideal graph. It does not use the claimed distance formula for adjacency.
All computations use finite sets and integers. No external package is needed.
"""

from __future__ import annotations

import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path


def partial_injections(domain_size: int, range_size: int):
    for a in itertools.product(range(-1, range_size), repeat=domain_size):
        used = [x for x in a if x >= 0]
        if len(used) == len(set(used)):
            yield a


def acyclic(alpha, beta):
    nxt = {a: b for a, b in zip(alpha, beta) if a >= 0 and b >= 0}
    for start in nxt:
        seen = set()
        v = start
        while v in nxt:
            if v in seen:
                return False
            seen.add(v)
            v = nxt[v]
    return True


def model(r, s, t, alpha, beta):
    aa = [('a', i) for i in range(r)]
    ab = [('b', i) for i in range(r)]
    bx = [('x', i) for i in range(s)]
    by = [('y', i) for i in range(s)]
    cd = [ab[a] if a >= 0 else ('c', j) for j, a in enumerate(alpha)]
    ca = [aa[b] if b >= 0 else ('d', j) for j, b in enumerate(beta)]
    start = set(aa + bx + [cd[j] for j in range(t) if alpha[j] < 0])

    def swaps(base, dels, adds, mask):
        return frozenset((base - {d for j, d in enumerate(dels) if mask >> j & 1})
                         | {a for j, a in enumerate(adds) if mask >> j & 1})

    apart = [swaps(start, aa, ab, mask) for mask in range(1 << r)]
    bpart = [swaps(set(apart[-1]), bx, by, mask) for mask in range(1 << s)]
    cpart = [swaps(set(bpart[-1]), cd, ca, mask) for mask in range(1 << t)]
    ideals = list(range(1 << r))
    ideals += [((1 << r) - 1) | (mask << r) for mask in range(1, 1 << s)]
    ideals += [((1 << (r + s)) - 1) | (mask << (r + s))
               for mask in range(1, 1 << t)]
    images = apart + bpart[1:] + cpart[1:]
    universe = set(aa + ab + bx + by + cd + ca)
    return ideals, images, apart, bpart, cpart, len(universe), len(start)


def valid_embedding(ideals, images):
    if len(images) != len(set(images)):
        return False
    if len({len(x) for x in images}) != 1:
        return False
    for i in range(len(ideals)):
        for j in range(i):
            expected = (ideals[i] ^ ideals[j]).bit_count() == 1
            actual = len(images[i] - images[j]) == 1
            if expected != actual:
                return False
    return True


def cross_min_formula(a, b, s):
    if s == 1 and a == b and a > 0:
        return 2
    return s + abs(a - b)


def run_exhaustive(max_side=3):
    counts = {'models_checked': 0, 'valid_models': 0, 'invalid_models': 0,
              'classification_assertions': 0, 'resource_assertions': 0,
              'distance_formula_assertions': 0, 'minimum_formula_assertions': 0,
              'pair_minimum_assertions': 0, 'diameter_assertions': 0}
    cases = []
    for r, s, t in itertools.product(range(1, max_side + 1), (1, 2),
                                      range(1, max_side + 1)):
        injections = list(partial_injections(t, r))
        min_ground = 10**9
        minimum_rank_coranks = set()
        min_all_pairs = None
        min_cross = [[10**9 for _ in range(1 << t)] for _ in range(1 << r)]
        legal = 0
        for alpha in injections:
            for beta in injections:
                ideals, images, av, bv, cv, ground, rank = model(r, s, t, alpha, beta)
                valid = valid_embedding(ideals, images)
                assert valid == (s >= 2 or acyclic(alpha, beta)), (r,s,t,alpha,beta)
                counts['models_checked'] += 1
                counts['classification_assertions'] += 1
                assert rank == r+s+t-sum(a >= 0 for a in alpha)
                assert ground-rank == r+s+t-sum(b >= 0 for b in beta)
                counts['resource_assertions'] += 2
                if not valid:
                    counts['invalid_models'] += 1
                    continue
                counts['valid_models'] += 1
                legal += 1
                if ground < min_ground:
                    min_ground = ground
                    minimum_rank_coranks.clear()
                if ground == min_ground:
                    minimum_rank_coranks.add((rank, ground-rank))
                if min_all_pairs is None:
                    min_all_pairs = [[10**9]*len(ideals) for _ in ideals]
                for i in range(len(ideals)):
                    for j in range(i + 1):
                        dist = len(images[i]-images[j])
                        if dist < min_all_pairs[i][j]:
                            min_all_pairs[i][j] = dist
                for im, ai in enumerate(av):
                    missing = [i for i in range(r) if not (im >> i & 1)]
                    for jm, cj in enumerate(cv):
                        chosen = [j for j in range(t) if jm >> j & 1]
                        u = sum(alpha[j] in missing for j in chosen if alpha[j] >= 0)
                        v = sum(beta[j] in missing for j in chosen if beta[j] >= 0)
                        dist = len(ai - cj)
                        assert dist == s+len(missing)+len(chosen)-u-v
                        counts['distance_formula_assertions'] += 1
                        min_cross[im][jm] = min(min_cross[im][jm], dist)
        c = s+max(r,t)
        expected_ground = 2*c+(s == 1 and r == t)
        assert min_ground == expected_ground
        expected_ranks = {(c,c+1),(c+1,c)} if s == 1 and r == t else {(c,c)}
        assert minimum_rank_coranks == expected_ranks
        counts['minimum_formula_assertions'] += 2
        for im in range(1 << r):
            for jm in range(1 << t):
                a = r-im.bit_count()
                b = jm.bit_count()
                assert min_cross[im][jm] == cross_min_formula(a,b,s)
                counts['pair_minimum_assertions'] += 1
        actual_diameter = max(min_all_pairs[i][j]
                              for i in range(len(ideals)) for j in range(i+1))
        assert actual_diameter == c
        counts['diameter_assertions'] += 1
        cases.append({'r':r,'s':s,'t':t,'models':len(injections)**2,
                      'valid_models':legal,'ideal_vertices':len(ideals),
                      'minimum_ground':min_ground,
                      'minimum_rank_coranks':sorted(minimum_rank_coranks),
                      'jis_diameter':actual_diameter})
    return counts, cases


def triangle_witness(m):
    r, s, t = 2*m, 1, m
    witnesses = []
    for missing in (list(range(m)), list(range(m, 2*m))):
        alpha = tuple(missing)
        beta = tuple(missing[1:] + [-1])
        ideals, images, av, bv, cv, ground, rank = model(r,s,t,alpha,beta)
        assert valid_embedding(ideals,images)
        im = ((1 << r)-1) ^ sum(1 << i for i in missing)
        assert len(av[im]-cv[-1]) == 2
        witnesses.append({'missing_A_indices':missing,'alpha':alpha,'beta':beta,
                          'rank':rank,'ground':ground,'distance_to_C_top':2,
                          'A_image':sorted(av[im]),'C_top_image':sorted(cv[-1])})
    return {'m':m,'A_to_A_distance_all_embeddings':2*m,
            'individual_minimum_distances_to_C':[2,2],
            'triangle_ratio_numerator':m,'triangle_ratio_denominator':2,
            'attaining_embeddings_are_distinct':True,
            'attaining_witnesses':witnesses}


def distortion_bruteforce(m):
    """Compute pair minima first, then minimize distortion, for every normal form."""
    r,s,t = 2*m,1,m
    injections = list(partial_injections(t,r))
    models = []
    for alpha,beta in itertools.product(injections,repeat=2):
        ideals,images,*_ = model(r,s,t,alpha,beta)
        if valid_embedding(ideals,images):
            models.append(images)
    pairs = [(i,j) for i in range(len(models[0])) for j in range(i)]
    minima = [min(len(images[i]-images[j]) for images in models) for i,j in pairs]
    best = min(max(Fraction(len(images[i]-images[j]),den)
                   for (i,j),den in zip(pairs,minima)) for images in models)
    predicted = Fraction(1+(4*m+1)//3,2)
    assert best == predicted
    return {'m':m,'all_legal_normal_forms':len(models),'pair_count':len(pairs),
            'minimum_distortion':[best.numerator,best.denominator],
            'pair_minima_computed_from_actual_set_images':True}


def optimal_distortion_witness(m):
    r,s,t = 2*m,1,m
    alpha = tuple(range(m))
    beta = tuple(range(m,2*m))
    ideals,images,av,bv,cv,ground,rank = model(r,s,t,alpha,beta)
    assert valid_embedding(ideals,images)
    stretch = Fraction(1)
    maximizing_pair = None
    for i in range(len(images)):
        for j in range(i):
            if j < (1 << r) <= i:
                den = cross_min_formula(r-j.bit_count(),(i-(1 << r)).bit_count(),1)
            else:
                den = (ideals[i]^ideals[j]).bit_count()
            ratio = Fraction(len(images[i]-images[j]),den)
            if ratio > stretch:
                stretch = ratio
                maximizing_pair = [j,i]
    expected = Fraction(1+(4*m+1)//3,2)
    assert stretch == expected
    assert ground == 4*m+2 and rank == 2*m+1
    return {'m':m,'ground':ground,'rank':rank,'vertices':len(images),
            'distortion':[stretch.numerator,stretch.denominator],
            'maximizing_vertex_pair_indices':maximizing_pair,
            'alpha':alpha,'beta':beta}


def main():
    counts,cases = run_exhaustive()
    output = {'schema':'exact-three-layer-johnson-diagnostics-v1',
              'arithmetic':'finite sets and integers; no floating-point decisions',
              'scope':'all partial-injection normal forms for 1<=r,t<=3 and s in {1,2}',
              'counts':counts,'cases':cases,
              'unbounded_triangle_witnesses':[triangle_witness(m) for m in (3,4,5)],
              'exhaustive_distortion_minimization':[distortion_bruteforce(m) for m in (1,2)],
              'optimal_distortion_constructions':[optimal_distortion_witness(m) for m in range(1,6)],
              'limits':'finite diagnostics supplement the written all-parameter proof; no Lean compilation'}
    out = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent.parent/'results'/'research_three_layer.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(output,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'output':str(out),'counts':counts,'case_count':len(cases)},ensure_ascii=False))


if __name__ == '__main__':
    main()
