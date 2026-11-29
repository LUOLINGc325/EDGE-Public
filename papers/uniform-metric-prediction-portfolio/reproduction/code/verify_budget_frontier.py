#!/usr/bin/env python3
"""Exact finite lower-family certificates; not a proof of the minimax theorem."""
from collections import defaultdict
from fractions import Fraction
from itertools import permutations, product
from math import floor, log, log2
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]

def cost(array):
    word = [x for x in array if x is not None]
    return sum(a != b for a, b in zip(word, word[1:]))

def neighbors(array, i):
    left = next((array[p] for p in range(i-1, -1, -1) if array[p] is not None), None)
    right = next((array[p] for p in range(i+1, len(array)) if array[p] is not None), None)
    return {x for x in (left, right) if x is not None}

def friendly(array, c):
    return sum(x is None and c in neighbors(array, i) for i, x in enumerate(array))

def check_friendly():
    arrays = insertions = 0
    for n in range(1, 8):
        for state in product((None, 0, 1, 2), repeat=n):
            if all(x is None for x in state) or all(x is not None for x in state):
                continue
            arrays += 1
            empty = sum(x is None for x in state)
            capacities = [friendly(state, c) for c in range(3)]
            assert sum(capacities) <= 2*empty
            for pos, x in enumerate(state):
                if x is not None:
                    continue
                for c in range(3):
                    newer = list(state); newer[pos] = c
                    delta = cost(newer)-cost(state)
                    assert delta in (0, 1, 2)
                    assert (delta == 0) == (c in neighbors(state, pos))
                    if delta == 0:
                        assert friendly(newer, c) == capacities[c]-1
                    insertions += 1
    return arrays, insertions

def word_and_budget_advice(n, phase_word):
    """Both arrays returned in chronological order; advice reads no future color."""
    m = len(phase_word); remain = 4**m; p = n-remain
    assert p >= 3
    word = [0]*(p-2)+[1, 2]
    advice = list(range(1, p-1))+[0, n-1]
    low, high = p-1, n-2
    endpoints = [0, 2]
    for i, c in enumerate(phase_word):
        length = 3*4**(m-i-1)
        assert high-low+1 == remain and length < remain
        if c == endpoints[1]:
            advice += list(range(high, high-length, -1))
            high -= length
        else:
            advice += list(range(low, low+length))
            low += length
            endpoints[0] = c
        word += [c]*length
        assert endpoints[0] != endpoints[1]
        remain //= 4
    assert low == high
    word.append(0); advice.append(low)
    assert len(word) == n and sorted(advice) == list(range(n))
    return word, advice

def final_array(word, advice):
    out = [None]*len(word)
    for c, a in zip(word, advice):
        assert out[a] is None
        out[a] = c
    assert None not in out
    return out

def check_budget_families():
    cases = prefix_equivalences = 0
    # Exact input/advice causality test: every shared word prefix has same advice prefix.
    for m in range(6):
        n = 4**m+3
        signatures = {}
        max_cost = 0
        for phase_word in product(range(3), repeat=m):
            word, advice = word_and_budget_advice(n, phase_word)
            arr = final_array(word, advice)
            c = cost(arr); max_cost=max(max_cost, c)
            assert c <= (2 if m == 0 else m+3)
            prefix_key = ()
            for t, (x, a) in enumerate(zip(word, advice), 1):
                prefix_key += (x,)
                # Hashing complete prefixes is only a finite test optimization.
                key = (t, hashlib.sha256(bytes(prefix_key)).digest())
                if key in signatures:
                    assert signatures[key] == a
                    prefix_equivalences += 1
                else:
                    signatures[key] = a
            cases += 1
        assert max_cost >= 2
    return cases, prefix_equivalences

def grouped_permutation(word):
    counts = [word.count(c) for c in range(3)]
    next_pos = [0, counts[0], counts[0]+counts[1]]
    result = []
    for c in word:
        result.append(next_pos[c]); next_pos[c] += 1
    return result

def support_predictor(actual, target):
    fixed = grouped_permutation(target)
    used = set(); mismatched = False; out=[]
    for t, x in enumerate(actual):
        mismatched = mismatched or x != target[t]
        a = min(set(range(len(actual)))-used) if mismatched else fixed[t]
        assert a not in used
        used.add(a); out.append(a)
    return out

def check_perfect_portfolios():
    pairs = matched = causal_prefixes = 0
    for m in range(4):
        n=4**m+3
        words=[word_and_budget_advice(n, s)[0] for s in product(range(3),repeat=m)]
        for target in words:
            prefix_outputs={}
            for actual in words:
                advice=support_predictor(actual,target)
                assert sorted(advice)==list(range(n))
                if actual==target:
                    assert cost(final_array(actual,advice))==2
                    matched+=1
                for t in range(1,n+1):
                    key=tuple(actual[:t])
                    if key in prefix_outputs:
                        assert prefix_outputs[key]==advice[t-1]
                        causal_prefixes+=1
                    else: prefix_outputs[key]=advice[t-1]
                pairs+=1
    return pairs, matched, causal_prefixes

def integer_floor_log(n, base):
    k=0
    while base**(k+1)<=n: k+=1
    return k

def check_uniform_constants():
    parameters=0
    sizes=list(range(7,250))+[4**a+offset for a in range(2,17) for offset in (2,3,4,7)]
    for n in sorted(set(sizes)):
        N=integer_floor_log(n-3,4)
        for h in [1,2,3,4,8,9,10,27,28,100,1000,10**12]:
            q=min(integer_floor_log(h,3),N)
            H,L=log(h+1),log(n+1)
            lower_h=2+q/3
            assert lower_h+1e-10>=min(H,L)/6
            for B in [Fraction(2),Fraction(299,100),Fraction(3),Fraction(399,100),Fraction(4),Fraction(599,100),Fraction(6),Fraction(10),Fraction(33),Fraction(1000)]:
                m=max(0,min(floor(B)-3,N))
                assert m==0 or m+3<=B
                lower_b=2+m/3
                assert lower_b+1e-10>=min(float(B),L)/6
                assert max(lower_b,lower_h)+1e-10>=min(float(B)+H,L)/12
                parameters+=1
    return parameters

def main():
    arrays, insertions=check_friendly()
    cases, causality=check_budget_families()
    pairs, matched, perfect_causality=check_perfect_portfolios()
    params=check_uniform_constants()
    report={
        'status':'passed_finite_exact_certificates_and_scalar_diagnostics',
        'scope':'Friendly-capacity local identities; complete lower-family permutation, budget and causal-prefix certificates; parameter floor checks',
        'does_not_replace_quantified_proof':True,
        'independent_external_review':False,
        'partial_arrays':arrays,
        'local_insertions':insertions,
        'budget_support_words':cases,
        'shared_prefix_checks_budget':causality,
        'perfect_actual_target_pairs':pairs,
        'matched_perfect_cost_certificates':matched,
        'shared_prefix_checks_perfect':perfect_causality,
        'floor_parameter_triples':params,
        'floor_checks_use_floating_logs':'Only scalar logarithmic constant diagnostics; permutation/budget/causality checks use exact integers',
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    (ROOT/'results/budget_frontier_checks.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__=='__main__': main()
