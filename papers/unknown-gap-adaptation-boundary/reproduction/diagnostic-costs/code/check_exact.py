#!/usr/bin/env python3
"""Exact rational diagnostics for the continuation; not a theorem prover.

All certificates below supplement, and do not replace, the all-integer and
all-policy arguments in the manuscript. Run from any working directory.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
counts = {}

def check(group, condition, detail):
    counts[group] = counts.get(group, 0) + 1
    if not condition:
        raise AssertionError(f"{group}: {detail}")

def power2(w):
    return F(2) ** (-w)

def v_ctrl(w):
    if w >= 1:
        return power2(w)
    k = -w
    return F(1169, 1200) + F(7, 15)*k + F(1, 200)*F(-2, 3)**k

def v_a(w):
    if w >= 0:
        return power2(w)
    k = -w
    return 1 + F(7, 15)*k - F(1, 75)*(1-F(-2, 3)**k)

def v_b(w):
    return power2(w) if w >= 0 else 1+F(-w, 2)

MODES = {
    'A': {'p': (F(4,7), F(3,7)), 'q': (F(1,7), F(6,7)),
          'z': (2, -1), 'y': (F(-2), F(1,3)), 'cost': F(1)},
    'B': {'p': (F(2,3), F(1,3)), 'q': (F(1,3), F(2,3)),
          'z': (1, -1), 'y': (F(-1), F(1,2)), 'cost': F(1,2)}
}

def action_slack(v, name, w):
    m = MODES[name]
    return m['cost']/3 + sum(p*v(w+z) for p,z in zip(m['p'],m['z']))-v(w)

def overshoot(k):
    return F(2,5)*(1-F(-2,3)**k)

def excursion_cost(k):
    return F(7,5)*(k+overshoot(k))

def phi(r, x):
    m = x.numerator // x.denominator
    t = x-m
    return r**m*(1-(1-r)*t)

def main():
    for name,m in MODES.items():
        check('reward_model',sum(m['p'])==sum(m['q'])==1,name)
        check('reward_model',sum(p*y for p,y in zip(m['p'],m['y']))==-m['cost'],name)
        check('reward_model',sum(q*y for q,y in zip(m['q'],m['y']))==0,name)
        for p,q,z in zip(m['p'],m['q'],m['z']):
            check('reward_model',q==p*power2(z),(name,z))
    check('reward_model',F(5,7)>F(2,3),'KL-rate ordering after dividing log(2)')

    for k in range(1, 161):
        a = overshoot(k)
        e = excursion_cost(k)
        check('excursion_recursion',0<=a<=1,k)
        check('excursion_recursion',a==F(4,7)*overshoot(k-2)+F(3,7)*overshoot(k+1),k)
        check('excursion_recursion',e==1+F(4,7)*excursion_cost(k-2)+F(3,7)*excursion_cost(k+1),k)
    check('excursion_boundary',overshoot(-1)==1 and overshoot(0)==0,'boundary')
    check('excursion_boundary',excursion_cost(-1)==excursion_cost(0)==0,'boundary')
    check('excursion_boundary',overshoot(1)==F(2,3) and excursion_cost(1)==F(7,3),'first excursion')

    for w in range(-240, 41):
        for label,v in [('ctrl',v_ctrl),('A',v_a),('B',v_b)]:
            check('potential_bounds',0<=v(w)<=power2(w),(label,w))
        sa=action_slack(v_ctrl,'A',w)
        sb=action_slack(v_ctrl,'B',w)
        check('controlled_certificate',sa>=0 and sb>=0,w)
        if w<=-1:
            check('controlled_certificate',sa==0,w)
            check('controlled_certificate',sb==(1-F(-2,3)**(-w))/90,w)
        elif w==0:
            check('controlled_certificate',sa==F(19,168) and sb==0,w)
        elif w==1:
            check('controlled_certificate',sa==F(109,336) and sb==F(23,144),w)
        else:
            check('controlled_certificate',sa==F(1,3) and sb==F(1,6),w)
        check('fixed_mode_certificate',action_slack(v_a,'A',w)>=0,w)
        check('fixed_mode_certificate',action_slack(v_b,'B',w)>=0,w)

    C=F(23,16)
    check('exact_optima',C==F(1,2)+F(1,3)*(F(7,3)+C/3),'adaptive renewal')
    check('exact_optima',v_ctrl(0)-C/3==F(1,2),'global controlled lower')
    check('exact_optima',1-C/3==F(25,48),'fixed lower')
    check('exact_optima',F(23,24)*F(3,2)==C,'fixed mixture cost')
    check('exact_optima',F(23,24)*F(1,2)+F(1,24)==F(25,48),'fixed mixture error')
    check('exact_optima',2*F(25,48)-2*F(1,2)==F(1,24),'bandit gap')

    # Finite instances of the all-budget exact lattice identities and convexity.
    ps=sorted({F(a,b) for b in range(3,17) for a in range(1,b) if 2*a>b})
    for p in ps:
        r=(1-p)/p
        d=2*p-1
        check('lattice_model',p*r+(1-p)/r==1,p)
        for C in [F(k,11) for k in range(0,133)]:
            m=C.numerator//C.denominator
            t=C-m
            q=phi(r,C)
            check('lattice_frontier',q==(1-t)*r**m+t*r**(m+1),(p,C))
            # Cost of adjacent hitting-level mixture when diagnostic g=d.
            check('lattice_frontier',d*((1-t)*m/d+t*(m+1)/d)==C,(p,C))
        for k in range(-12,13):
            check('lattice_convexity',r**(k-1)-2*r**k+r**(k+1)>0,(p,k))

    result={
        'kind':'finite_exact_rational_diagnostics',
        'formal_proof':False,'counts':counts,'total_assertions':sum(counts.values()),
        'failures':0,'integer_range_checked':[-240,40],
        'excursion_distances_checked':[1,160],
        'rational_p_values_checked':len(ps),
        'budget_values_per_p':133,
        'exact_comparison':{
            'budget':str(F(23,16)),
            'controlled_error':'1/2','fixed_mode_error':'25/48',
            'controlled_bandit_coefficient_over_variance':'1',
            'fixed_mode_coefficient_over_variance':'25/24',
            'difference_over_variance':'1/24'},
        'scope_limit':'Finite checks support transcription and algebra only; full-domain, infinite-horizon and all-policy conclusions rely on manuscript proofs.',
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    }
    (ROOT/'results').mkdir(exist_ok=True)
    (ROOT/'results'/'exact_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':
    main()
