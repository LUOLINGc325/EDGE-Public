"""Diagnostics for the new multivariate parity transition.

The large-order calculations below concern the EXACT 21-point ground-plus-
first-excitation model, with a separately controlled Poisson-series tail.
They are NOT advertised as a numerical convolution of the infinite Gaussian.
The accompanying manuscript proves transfer to the full Gaussian at the
critical scale. All graph counts, orbit reductions, and matrix identities
are exact; logarithmic arithmetic and reported curvature values are floating
point diagnostics, not interval-certified proofs.
"""
from __future__ import annotations

import itertools
import json
import math
from collections import defaultdict
from pathlib import Path

import sympy as sp


def matrix_checks():
    B = sp.eye(5)
    B[:, 4] = sp.Matrix([1, 1, 1, 1, 2])
    G = (sp.eye(5) + sp.ones(5)) / 2
    Q = B.inv().T * G * B.inv()
    vertices = [sp.zeros(5, 1)] + [B[:, i] for i in range(5)]
    centre = sum(vertices, sp.zeros(5, 1)) / 6
    covariance = sum(((v-centre)*(v-centre).T for v in vertices), sp.zeros(5)) / 6
    assert covariance == Q.inv() / 12
    u = sp.Matrix([1, 0, 0, 0, 1])
    assert (u.T*Q*u)[0] == sp.Rational(3,4)
    assert (u.T*covariance.inv()*u)[0] == 9
    first = []
    for neg in itertools.combinations(range(6), 2):
        lam = [sp.Rational(-1,2) if i in neg else sp.Rational(1,2) for i in range(6)]
        x = sp.Matrix([lam[i]+lam[5] for i in range(1,5)] + [2*lam[5]])
        assert all(z.q == 1 for z in x)
        assert int(x[4]) % 2 == 1
        assert ((x-centre).T*Q*(x-centre))[0] - sp.Rational(5,12) == sp.Rational(1,4)
        first.append(x)
    assert len(first) == 15
    signed_mean = sum(first, sp.zeros(5,1))/15
    assert signed_mean == centre
    first_cov = sum(((v-centre)*(v-centre).T for v in first), sp.zeros(5))/15
    assert first_cov == sp.Rational(2,15)*Q.inv()
    return {
        'ground_points': 6, 'first_excited_points': 15,
        'ground_covariance': 'Q^{-1}/12',
        'first_excited_covariance': '2 Q^{-1}/15',
        'mean_of_both_shells': [str(z) for z in centre],
        'shortest_odd_direction': list(map(int, u)),
        'directional_inverse_covariance': 9,
    }


def correction(a: int, shift: int) -> float:
    """log(a!/(a+shift)!)+shift*log(a), without cancellation."""
    if a + shift < 0:
        return -math.inf
    if shift >= 0:
        return -sum(math.log1p(j/a) for j in range(1,shift+1))
    return sum(math.log1p(-j/a) for j in range(-shift))


SPLITS = tuple(itertools.combinations(range(6),3))
PAIRS = tuple(itertools.combinations(range(6),2))


def weight(n: int, m: int, delta: float, degrees: tuple[int,...]) -> float:
    a = n//6
    if delta == 0:
        shifts = [d-m//2 for d in degrees]
        return math.exp(sum(correction(a,r) for r in shifts))
    pos_base = int(delta-m/2)
    neg_base = int(-delta-m/2)
    pos = [correction(a,d+pos_base) for d in degrees]
    neg = [correction(a,d+neg_base) for d in degrees]
    # Assign the three high target coordinates a+delta to a uniformly
    # random 3-subset. Duplicated degree values are intentionally retained.
    out = []
    for sel in SPLITS:
        ss = set(sel)
        out.append(math.exp(sum(pos[i] if i in ss else neg[i] for i in range(6))))
    return sum(out)/20


def coefficient_profiles(ns=(60,600,6000,60000), cutoff=40):
    profiles = {n: {'zero': [], 'middle': [], 'end': []} for n in ns}
    states = {(0,)*6: 1}
    state_counts = []
    for m in range(cutoff+1):
        assert sum(states.values()) == 15**m
        state_counts.append(len(states))
        denom = 15**m
        for n in ns:
            for key,delta in [('zero',0),('middle',.5),('end',1)]:
                if (m%2) != (1 if delta==.5 else 0) or m>n:
                    profiles[n][key].append(0.0)
                    continue
                value = math.fsum((count/denom)*weight(n,m,delta,d) for d,count in states.items())
                # Each exact factorial ratio in the correction is <= 1.
                assert -1e-14 <= value <= 1+1e-13
                profiles[n][key].append(value)
        if m<cutoff:
            nxt=defaultdict(int)
            for d,count in states.items():
                for i,j in PAIRS:
                    e=list(d);e[i]+=1;e[j]+=1;e.sort()
                    nxt[tuple(e)]+=count
            states=dict(nxt)
    return profiles,state_counts


def evaluate(profiles, cutoff, offsets=(-1.0,0.0,1.0,2.0)):
    rows=[]
    for n,pr in profiles.items():
        for s in offsets:
            lam=(math.log(n)+s)/2
            t=(math.log(n)+s)/(5*n)
            beta=-4*math.log(t)
            weights=[math.exp(-lam)]
            for m in range(1,cutoff+2):
                weights.append(weights[-1]*lam/m)
            tail_bound=weights[cutoff+1]/(1-lam/(cutoff+2))
            masses={key: math.fsum(p*w for p,w in zip(seq,weights)) for key,seq in pr.items()}
            curv=2*math.log(masses['middle'])-math.log(masses['zero'])-math.log(masses['end'])
            log_error_bound=4*tail_bound/min(masses.values())
            rows.append({
                'n':n,'offset_s':s,'beta':beta,'t':t,
                'scaled_curvature_nC_21point': n*curv,
                'asymptotic_9_minus_4exp_minus_s':9-4*math.exp(-s),
                'absolute_scaled_discrepancy':abs(n*curv-(9-4*math.exp(-s))),
                'poisson_series_tail_probability_bound_numeric':tail_bound,
                'scaled_log_ratio_tail_bound_numeric':n*log_error_bound,
                'full_gaussian_transfer_order_n2_t4':n*n*t**4,
            })
    return rows


def main():
    matrix=matrix_checks()
    cutoff=40
    profiles,counts=coefficient_profiles(cutoff=cutoff)
    rows=evaluate(profiles,cutoff)
    result={
        'scope':'Exact combinatorial 21-point-model coefficients; floating evaluation. Full Gaussian transfer is proved analytically, not numerically asserted.',
        'matrix_checks':matrix,
        'graph_count_exact_checks': {'orders':cutoff+1,'identity':'sum counts = 15^m','max_orbit_states':max(counts)},
        'series_tail_justification':'Every normalized factorial correction is <=1; omitted Poisson mass bounds each normalized coefficient.',
        'transition_rows':rows,
    }
    out=Path(__file__).with_name('parity_transition_checks.json')
    out.write_text(json.dumps(result,indent=2)+'\n')
    for r in rows:
        print(f"n={r['n']:6d}, s={r['offset_s']:+.1f}, nC={r['scaled_curvature_nC_21point']:.9f}, limit={r['asymptotic_9_minus_4exp_minus_s']:.9f}, scaled_tail<={r['scaled_log_ratio_tail_bound_numeric']:.3e}")


if __name__=='__main__':
    main()
