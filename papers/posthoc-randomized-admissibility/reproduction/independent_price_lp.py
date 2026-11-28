"""Independent finite-price attack: full menu represented by baseline knots.

This checker was written by the independent pre-reviewer without importing the
author's checker. The optimization is a linear program in sample-space envelope
values and cap auxiliaries; the reference is an exact Fraction quantile integral.
The LP is floating point and is diagnostic, not a replacement for proof.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib
import json
import numpy as np
from scipy.optimize import linprog


def repeated(p, q, e, n):
    pp, qq, ee = [], [], []
    for w in product(range(len(p)), repeat=n):
        def mul(v):
            ans = F(1)
            for i in w:
                ans *= v[i]
            return ans
        pp.append(mul(p)); qq.append(mul(q)); ee.append(mul(e))
    return pp, qq, ee


def exact_price(p, q, e):
    left = sorted(zip(e, q))
    right = sorted(zip((qi/pi for pi, qi in zip(p, q)), q))
    i = j = 0
    le, lr = left[0][1], right[0][1]
    ans = F(0)
    while i < len(left) and j < len(right):
        mass = min(le, lr)
        ans += mass * left[i][0] / right[j][0]
        le -= mass; lr -= mass
        if not le:
            i += 1
            if i < len(left): le = left[i][1]
        if not lr:
            j += 1
            if j < len(right): lr = right[j][1]
    return ans


def lp_price(p, q, e):
    # For each baseline knot t, z_jt <= F_j and z_jt <= t;
    # sum q_j z_jt >= sum q_j min(e_j,t). These constraints
    # are equivalent to the full-cap inequalities at the knots.
    # Concavity interpolates between knots and monotonicity handles t>max e.
    knots = sorted(set(e))
    ns, nk = len(p), len(knots)
    total = ns * (1 + nk)
    objective = np.zeros(total)
    objective[:ns] = list(map(float, p))
    rows, rhs = [], []
    for it, t in enumerate(knots):
        row = np.zeros(total)
        for j in range(ns):
            z = ns + it * ns + j
            row[z] = -float(q[j])
            linking = np.zeros(total)
            linking[z] = 1; linking[j] = -1
            rows.append(linking); rhs.append(0.0)
            capping = np.zeros(total)
            capping[z] = 1
            rows.append(capping); rhs.append(float(t))
        rows.append(row)
        rhs.append(-float(sum(qj * min(ej, t) for qj, ej in zip(q, e))))
    out = linprog(objective, A_ub=np.asarray(rows), b_ub=np.asarray(rhs),
                  bounds=(0, None), method='highs')
    assert out.success, out.message
    # Verify every potentially new kink, not just constraints passed to HiGHS.
    xx = out.x[:ns]
    all_knots = sorted(set(map(float, knots)) | set(xx))
    gap = min(sum(float(qj)*(min(xj,t)-min(float(ej),t))
                  for qj,xj,ej in zip(q,xx,e)) for t in all_knots)
    assert gap > -1e-8, (gap, out.message)
    return out.fun, gap


cases = []
p3 = [F(1,3)]*3
q3 = [F(1,6),F(1,3),F(1,2)]
r3 = [q/p for p,q in zip(p3,q3)]
for name, p, q, e in [
    ('ordered_binary_power', [F(1,2)]*2, [F(1,3),F(2,3)], [F(4,5),F(6,5)]),
    ('reversed_binary', [F(1,2)]*2, [F(1,3),F(2,3)], [F(6,5),F(4,5)]),
    ('same_lr_different_envelope', p3, [F(1,4),F(1,4),F(1,2)], [F(1,2),F(1),F(3,2)]),
    ('sharp_nonpower', p3, q3, [F(1,10),F(7,5),F(3,2)]),
    ('constant_zero_power', p3, q3, [F(1)]*3),
    ('likelihood_ratio', p3, q3, r3),
    ('square_power', p3, q3, [r*r/sum(p*z*z for p,z in zip(p3,r3)) for r in r3]),
    ('null_equals_alternative_excluded', p3, p3, [F(1,2),F(1),F(3,2)]),
]:
    assert sum(pi*ei for pi,ei in zip(p,e)) == 1
    for n in [1,2,3]:
        pn, qn, en = repeated(p,q,e,n)
        exact = exact_price(pn, qn, en)
        opt, min_gap = lp_price(pn,qn,en)
        error = abs(opt-float(exact))
        assert error < 1e-8, (name,n,exact,opt)
        if name in {'ordered_binary_power','constant_zero_power','likelihood_ratio','square_power','null_equals_alternative_excluded'}:
            assert exact == 1
        cases.append({'case':name,'n':n,'atoms':len(pn),'price_exact':str(exact),
                      'lp_price':opt,'absolute_error':error,'minimum_cap_gap':min_gap})

result = {'method':'independent all-baseline-knot linear program; floating point',
          'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          'cases':cases,'case_count':len(cases),'passed':True}
dest=Path(__file__).with_name('independent_price_lp.json')
dest.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'passed':True,'case_count':len(cases),
                  'max_error':max(c['absolute_error'] for c in cases),
                  'output':str(dest)}))
